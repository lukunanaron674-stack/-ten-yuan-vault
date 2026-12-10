from __future__ import annotations

import argparse
import contextlib
import datetime as dt
import hashlib
import json
import os
import pathlib
import shutil
import struct
import tempfile
import time
import uuid
from typing import Any


SCHEMA_VERSION = "1.2"
MEDIA_SUFFIXES = {
    "IMAGE": {".png", ".jpg", ".jpeg", ".webp", ".gif", ".bmp", ".tif", ".tiff"},
    "VIDEO": {".mp4", ".mov", ".mkv", ".webm", ".avi", ".m4v"},
    "AUDIO": {".wav", ".mp3", ".flac", ".m4a", ".ogg", ".aac"},
    "OTHER": {".txt", ".md", ".json", ".yaml", ".yml", ".csv"},
}


def utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def canonical_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def media_details(path: pathlib.Path, media_type: str) -> dict[str, Any]:
    suffix = path.suffix.lower()
    if suffix not in MEDIA_SUFFIXES[media_type]:
        raise ValueError(f"extension {suffix!r} is not allowed for media_type={media_type}")
    details: dict[str, Any] = {"width": None, "height": None, "duration_sec": None}
    if media_type == "IMAGE":
        try:
            from PIL import Image
        except Exception as e:
            raise RuntimeError("Pillow is required to decode and validate images") from e
        with Image.open(path) as im:
            fmt = im.format
            im.verify()
        with Image.open(path) as im:
            details.update(width=im.width, height=im.height, image_format=fmt)
    elif media_type in {"VIDEO", "AUDIO"}:
        ffprobe = shutil.which("ffprobe")
        if ffprobe:
            import subprocess

            proc = subprocess.run(
                [ffprobe, "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height", "-of", "json", str(path)],
                capture_output=True,
                text=True,
                timeout=30,
            )
            if proc.returncode:
                raise ValueError(f"ffprobe rejected media: {proc.stderr.strip()[:400]}")
            probe = json.loads(proc.stdout or "{}")
            streams = probe.get("streams", [])
            if not streams:
                raise ValueError("media contains no decodable streams")
            fmt = probe.get("format", {})
            try:
                details["duration_sec"] = float(fmt["duration"])
            except (KeyError, TypeError, ValueError):
                pass
            for stream in streams:
                if stream.get("width") and stream.get("height"):
                    details.update(width=stream["width"], height=stream["height"])
                    break
        else:
            raise RuntimeError("ffprobe is required to decode and validate video/audio")
    else:
        if suffix == ".json":
            json.loads(path.read_text(encoding="utf-8"))
        elif suffix in {".txt", ".md", ".csv", ".yaml", ".yml"}:
            path.read_text(encoding="utf-8")
    return details


def load_roots(path: pathlib.Path) -> dict[str, pathlib.Path]:
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    roots = data.get("roots", [])
    result: dict[str, pathlib.Path] = {}
    for item in roots:
        root_id = str(item["root_id"])
        root_path = pathlib.Path(item["absolute_path"]).resolve(strict=True)
        if not root_path.is_dir():
            raise ValueError(f"root is not a directory: {root_id}")
        result[root_id] = root_path
    if not result:
        raise ValueError("no authorized roots configured")
    return result


def locate_source(packet: dict[str, Any], roots: dict[str, pathlib.Path]) -> tuple[pathlib.Path, str, str]:
    source = packet.get("source") or {}
    raw_path = source.get("path")
    if not raw_path:
        raise ValueError("source.path is required")
    supplied = pathlib.Path(raw_path)
    if supplied.is_symlink():
        raise ValueError("symlink source paths are not accepted")
    path = supplied.resolve(strict=True)
    if not path.is_file():
        raise ValueError("source.path must be a regular file")
    media_kind = str(packet.get("asset_type", packet.get("media_type", ""))).upper()
    preferred = source.get("root_id") or packet.get("root_id") or ("CHAR_REF" if media_kind in {"CHAR", "CHARACTER", "AVATAR", "CHAR_REF"} else "SCENE_REF")
    if source.get("root_id") and preferred not in roots:
        raise PermissionError(f"requested root_id is not configured: {preferred}")
    ordered_roots = ([preferred] if preferred in roots else []) + [key for key in roots if key != preferred]
    for root_id in ordered_roots:
        root = roots[root_id]
        try:
            rel = path.relative_to(root)
            if any(part in {"..", ""} for part in rel.parts):
                continue
            return path, root_id, rel.as_posix()
        except ValueError:
            continue
    raise PermissionError("source.path is outside the configured archive roots")


@contextlib.contextmanager
def exclusive_lock(lock_path: pathlib.Path, timeout_sec: float = 15.0):
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    f = lock_path.open("a+b")
    started = time.monotonic()
    try:
        while True:
            try:
                if os.name == "nt":
                    import msvcrt

                    f.seek(0)
                    if f.tell() == 0:
                        f.write(b"\0")
                        f.flush()
                    f.seek(0)
                    msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1)
                else:
                    import fcntl

                    fcntl.flock(f.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except (OSError, BlockingIOError):
                if time.monotonic() - started > timeout_sec:
                    raise TimeoutError("archive single-writer lock timed out")
                time.sleep(0.05)
        yield
    finally:
        try:
            if os.name == "nt":
                import msvcrt

                f.seek(0)
                msvcrt.locking(f.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                import fcntl

                fcntl.flock(f.fileno(), fcntl.LOCK_UN)
        finally:
            f.close()


def read_jsonl(path: pathlib.Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    rows = []
    with path.open("r", encoding="utf-8-sig") as f:
        for n, line in enumerate(f, 1):
            if not line.strip():
                continue
            try:
                rows.append(json.loads(line))
            except Exception as e:
                raise ValueError(f"invalid JSONL at {path}:{n}: {e}") from e
    return rows


def atomic_jsonl(path: pathlib.Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, name = tempfile.mkstemp(prefix=path.name + ".", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            for row in rows:
                f.write(canonical_json(row) + "\n")
            f.flush()
            os.fsync(f.fileno())
        os.replace(name, path)
    finally:
        if os.path.exists(name):
            os.unlink(name)


def reserve_asset_id(sha: str, asset_type: str, rows: list[dict[str, Any]]) -> str:
    for row in rows:
        if row.get("sha256", row.get("file_hash_sha256")) == sha:
            return str(row["asset_id"])
    used = {str(r.get("asset_id")): r for r in rows}
    prefix = "AST-" + asset_type.upper().replace("_", "-") + "-"
    for n in range(8, 65, 2):
        candidate = prefix + sha[:n].upper()
        if candidate not in used:
            return candidate
        existing_sha = used[candidate].get("sha256", used[candidate].get("file_hash_sha256"))
        if existing_sha == sha:
            return candidate
    raise RuntimeError("unable to allocate collision-free asset ID")


def locator_in(locations: list[Any], root_id: str, relative_path: str) -> bool:
    return any(isinstance(x, dict) and x.get("root_id") == root_id and x.get("relative_path") == relative_path for x in locations)


def event_key(packet: dict[str, Any]) -> str:
    explicit = packet.get("idempotency_key")
    if explicit:
        return str(explicit)
    parts = [packet.get("task_id"), packet.get("run_id"), packet.get("output_index", 0)]
    if not all(x is not None for x in parts[:2]):
        raise ValueError("idempotency_key or both task_id and run_id are required")
    return hashlib.sha256("|".join(map(str, parts)).encode("utf-8")).hexdigest()


def resolve_parent_asset(packet: dict[str, Any], index: list[dict[str, Any]], asset_id: str) -> tuple[str | None, str]:
    # Explicit lineage wins, including an intentional null. Never infer from a
    # shared scene/entity label: those labels do not prove byte provenance.
    provenance = packet.get("provenance") or {}
    reference_sha = packet.get("reference_sha256") or provenance.get("reference_sha256")
    reference_matches: set[str] = set()
    if reference_sha:
        reference_sha = str(reference_sha).lower()
        reference_matches = {
            str(row.get("asset_id"))
            for row in index
            if row.get("asset_id") != asset_id
            and str(row.get("sha256", row.get("file_hash_sha256", ""))).lower() == reference_sha
        }

    explicit_key = next((key for key in ("derived_from_asset_id", "parent_asset_id") if key in packet), None)
    if explicit_key is not None:
        value = packet.get(explicit_key)
        if value in (None, ""):
            if reference_sha and not reference_matches:
                return None, "UNRESOLVED_REFERENCE_SHA"
            if reference_sha and len(reference_matches) > 1:
                return None, "AMBIGUOUS_REFERENCE_SHA"
            return None, "EXPLICIT_NONE"
        parent_id = str(value)
        if not any(row.get("asset_id") == parent_id for row in index):
            raise ValueError(f"explicit parent asset_id is not present in the current index: {parent_id}")
        if parent_id == asset_id:
            raise ValueError("an asset cannot be its own parent")
        return parent_id, "EXPLICIT_PARENT"

    if reference_sha:
        if len(reference_matches) == 1:
            return next(iter(reference_matches)), "REFERENCE_SHA_MATCHED"
        if len(reference_matches) > 1:
            return None, "AMBIGUOUS_REFERENCE_SHA"
        return None, "UNRESOLVED_REFERENCE_SHA"
    return None, "UNSPECIFIED"


def _md_text(record: dict[str, Any]) -> str:
    # Keep machine fields in frontmatter and long prompt/parameter payloads in a JSON code block.
    front = {
        "title": record["asset_id"],
        "tags": ["asset", "auto-archive", "scene"],
        "asset_id": record["asset_id"],
        "version": record["version"],
        "sha256": record["sha256"],
        "root_id": record["root_id"],
        "relative_path": record["relative_path"],
        "media_type": record["media_type"],
        "asset_purpose": record["asset_purpose"],
        "style_family_id": record.get("style_family_id", "UNKNOWN"),
        "style_status": record.get("style_status", "UNKNOWN"),
        "review_state": record["review_state"],
        "review_scope": record["review_scope"],
        "source_issue": record.get("source_issue", "UNKNOWN"),
        "task_id": record.get("task_id", "UNKNOWN"),
        "run_id": record.get("run_id", "UNKNOWN"),
        "entity_id": record.get("entity_id", "UNKNOWN"),
        "scene_id": record.get("scene_id", "UNKNOWN"),
        "parent_asset_id": record.get("parent_asset_id"),
        "lineage_state": record.get("lineage_state", "UNKNOWN"),
        "md_path": record["md_path"],
    }
    lines = ["---"]
    for k, v in front.items():
        if v is None:
            lines.append(f"{k}: null")
        elif isinstance(v, list):
            lines.append(f"{k}:")
            lines.extend(f"  - {json.dumps(x, ensure_ascii=False)}" for x in v)
        else:
            lines.append(f"{k}: {json.dumps(v, ensure_ascii=False)}")
    lines += ["---", "", f"# {record['asset_id']} · {record['version']}", "", f"- Locator: `{record['root_id']}/{record['relative_path']}`", f"- SHA-256: `{record['sha256']}`", f"- Bytes: {record['file_size_bytes']}", f"- Dimensions: {record.get('width')}×{record.get('height')}", f"- Purpose: `{record['asset_purpose']}`", f"- Review: `{record['review_state']}` / `{record['review_scope']}`", "", "## Provenance", "", "```json", json.dumps(record.get("provenance", {}), ensure_ascii=False, indent=2), "```", "", "## Description and production parameters", "", "```json", json.dumps({"description": record.get("description"), "generation_params": record.get("generation_params"), "ai_technical_review": record.get("ai_technical_review")}, ensure_ascii=False, indent=2), "```", ""]
    return "\n".join(lines)


def archive_asset(packet: dict[str, Any], *, data_dir: pathlib.Path, roots_file: pathlib.Path, failpoint: str | None = None) -> dict[str, Any]:
    roots = load_roots(roots_file)
    path, root_id, rel = locate_source(packet, roots)
    media_type = str(packet.get("media_type", "IMAGE")).upper()
    if media_type not in MEDIA_SUFFIXES:
        raise ValueError(f"unsupported media_type: {media_type}")
    details = media_details(path, media_type)
    actual_sha = sha256_file(path)
    expected_sha = (packet.get("source") or {}).get("sha256") or packet.get("sha256")
    if expected_sha and str(expected_sha).lower() != actual_sha:
        raise ValueError(f"source SHA mismatch: expected {expected_sha}, got {actual_sha}")
    size = path.stat().st_size
    if size <= 0:
        raise ValueError("zero-byte assets are rejected")
    event = event_key(packet)
    index_path = data_dir / "asset_index.jsonl"
    manifest_path = data_dir / "asset_manifest.jsonl"
    receipts_path = data_dir / "auto_archive" / "archive_receipts.jsonl"
    lock_path = data_dir / "auto_archive" / ".archive.lock"
    md_dir = data_dir / "assets"
    backups = data_dir / "auto_archive" / "backups"
    with exclusive_lock(lock_path):
        index = read_jsonl(index_path)
        manifest = read_jsonl(manifest_path)
        receipts = read_jsonl(receipts_path)
        previous_receipt = next((r for r in receipts if r.get("idempotency_key") == event), None)
        id_rows = index + manifest
        by_sha = next((r for r in index if r.get("sha256", r.get("file_hash_sha256")) == actual_sha), None)
        asset_type = str(packet.get("asset_type") or ("SCENE" if media_type == "IMAGE" else media_type)).upper()
        asset_id = str(by_sha["asset_id"]) if by_sha else reserve_asset_id(actual_sha, asset_type, id_rows)
        if previous_receipt and previous_receipt.get("asset_id") != asset_id:
            raise ValueError("idempotency key reused for a different asset; quarantined as conflict")

        # A completed replay is a true NO_OP after revalidating source bytes and both projections.
        if previous_receipt:
            old_i = next((r for r in index if r.get("asset_id") == asset_id and r.get("sha256") == actual_sha), None)
            old_m = next((r for r in manifest if r.get("asset_id") == asset_id and r.get("sha256") == actual_sha), None)
            old_md = data_dir / "assets" / f"{asset_id}.md"
            if old_i and old_m and old_md.exists() and f"sha256: {json.dumps(actual_sha)}" in old_md.read_text(encoding="utf-8"):
                i_events = [x for x in old_i.get("source_refs", []) if isinstance(x, dict) and x.get("idempotency_key") == event]
                m_events = [x for x in old_m.get("source_refs", []) if isinstance(x, dict) and x.get("idempotency_key") == event]
                if i_events and m_events and locator_in(old_i.get("asset_locations", []), root_id, rel) and locator_in(old_m.get("asset_locations", []), root_id, rel):
                    noop = dict(previous_receipt)
                    noop.update(status="NO_OP", event_replay=True, index_readback=True, manifest_readback=True, md_readback=True)
                    return noop

        version = str(packet.get("version") or "v1")
        scene_id = packet.get("scene_id", "UNKNOWN")
        entity_id = packet.get("entity_id", "UNKNOWN")
        group = (str(entity_id), str(scene_id))
        conflicting = [r for r in index if (str(r.get("entity_id", "UNKNOWN")), str(r.get("scene_id", "UNKNOWN"))) == group and r.get("version") == version and r.get("sha256") != actual_sha]
        if conflicting:
            raise ValueError(f"version conflict for entity/scene/version {group}/{version}; no writes performed")

        locator = {"root_id": root_id, "relative_path": rel}
        md_path = f"黎黎隆项目/03_角色/角色库/10_角色仓库/03_审核数据/assets/{asset_id}.md"
        existing = next((r for r in index if r.get("asset_id") == asset_id), None)
        created = utc_now()
        event_ref = {"idempotency_key": event, "task_id": packet.get("task_id", "UNKNOWN"), "run_id": packet.get("run_id", "UNKNOWN"), "output_index": packet.get("output_index", 0)}
        source_refs = list((existing or {}).get("source_refs", []))
        if not any(x.get("idempotency_key") == event for x in source_refs if isinstance(x, dict)):
            source_refs.append(event_ref)
        locations = list((existing or {}).get("asset_locations", []))
        if not any(x.get("root_id") == root_id and x.get("relative_path") == rel for x in locations if isinstance(x, dict)):
            locations.append(locator)
        parent_asset_id, lineage_state = resolve_parent_asset(packet, index, asset_id)
        record = {
            "asset_id": asset_id,
            "sha256": actual_sha,
            "file_hash_sha256": actual_sha,
            "root_id": root_id,
            "relative_path": rel,
            "file_name": path.name,
            "image_path": f"{root_id}/{rel}",
            "asset_locations": locations,
            "file_size_bytes": size,
            "media_type": media_type,
            "width": details.get("width"),
            "height": details.get("height"),
            "duration_sec": details.get("duration_sec"),
            "asset_type": asset_type.lower(),
            "character_id": packet.get("character_id", "UNKNOWN"),
            "candidate_id": packet.get("candidate_id", "UNKNOWN"),
            "entity_id": entity_id,
            "scene_id": scene_id,
            "asset_purpose": packet.get("asset_purpose", "UNCLASSIFIED"),
            "style_family_id": packet.get("style_family_id", "UNKNOWN"),
            "style_status": packet.get("style_status", "UNKNOWN"),
            "review_state": packet.get("review_state", "UNREVIEWED"),
            "user_decision": "UNKNOWN",
            "review_scope": packet.get("review_scope", "WHOLE_IMAGE"),
            "version": version,
            "parent_asset_id": parent_asset_id,
            "lineage_state": lineage_state,
            "source_issue": packet.get("source_issue", "674-276"),
            "source_run": packet.get("run_id", "UNKNOWN"),
            "task_id": packet.get("task_id", "UNKNOWN"),
            "run_id": packet.get("run_id", "UNKNOWN"),
            "job_id": packet.get("job_id", "UNKNOWN"),
            "prompt_version": packet.get("description", {}).get("version", "UNKNOWN"),
            "prompt_hash": packet.get("description", {}).get("sha256", "UNKNOWN"),
            "description": packet.get("description"),
            "generation_params": packet.get("generation_params", {}),
            "provenance": packet.get("provenance", {}),
            "ai_technical_review": packet.get("ai_technical_review", {"status": "NOT_RUN"}),
            "provenance_state": "LOCAL_PATH_SHA_AND_MEDIA_VERIFIED",
            "integrity_state": "COMPLETE",
            "user_evidence_state": "UNKNOWN",
            "history_state": packet.get("history_state", "CURRENT"),
            "source_refs": source_refs,
            "evidence_ids": [],
            "tags": list(packet.get("tags", [])),
            "md_path": md_path,
            "first_seen": (existing or {}).get("first_seen", created),
            "last_seen": created,
            "last_updated": created[:10],
        }

        receipt = {
            "status": "VERIFIED" if previous_receipt else "ARCHIVED",
            "asset_id": asset_id,
            "version": version,
            "sha256": actual_sha,
            "parent_asset_id": parent_asset_id,
            "lineage_state": lineage_state,
            "root_id": root_id,
            "relative_path": rel,
            "locations": locations,
            "catalog_version": packet.get("catalog_version", "293-AA-20261202-001"),
            "idempotency_key": event,
            "task_id": packet.get("task_id", "UNKNOWN"),
            "run_id": packet.get("run_id", "UNKNOWN"),
            "event_replay": previous_receipt is not None,
            "index_readback": False,
            "manifest_readback": False,
            "md_readback": False,
            "created_at": created,
        }

        # Back up the exact pre-write state once per transaction; never touch source media.
        backups.mkdir(parents=True, exist_ok=True)
        stamp = dt.datetime.now().strftime("%Y%m%dT%H%M%S%f")
        for p in (index_path, manifest_path):
            if p.exists():
                shutil.copy2(p, backups / f"{p.name}.{stamp}.bak")

        # Reconcile both existing projections by asset_id and SHA; event replay cannot append rows.
        def upsert(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
            found = False
            result = []
            for row in rows:
                if row.get("asset_id") == asset_id:
                    merged = dict(row)
                    merged.update(record)
                    result.append(merged)
                    found = True
                else:
                    result.append(row)
            if not found:
                result.append(record)
            return result

        next_index, next_manifest = upsert(index), upsert(manifest)
        atomic_jsonl(index_path, next_index)
        if failpoint == "after_index":
            raise RuntimeError("injected interruption after asset_index commit")
        atomic_jsonl(manifest_path, next_manifest)
        md_dir.mkdir(parents=True, exist_ok=True)
        md_file = md_dir / f"{asset_id}.md"
        md_tmp = md_file.with_name(md_file.name + ".tmp")
        md_tmp.write_text(_md_text(record), encoding="utf-8")
        os.replace(md_tmp, md_file)
        if failpoint == "after_md":
            raise RuntimeError("injected interruption after MD commit")

        # Reload the written sources before marking the operation verified.
        read_index = read_jsonl(index_path)
        read_manifest = read_jsonl(manifest_path)
        index_match = next((r for r in read_index if r.get("asset_id") == asset_id and r.get("sha256") == actual_sha), None)
        manifest_match = next((r for r in read_manifest if r.get("asset_id") == asset_id and r.get("sha256") == actual_sha), None)
        md_match = md_file.exists() and f"sha256: {json.dumps(actual_sha)}" in md_file.read_text(encoding="utf-8")
        if not (index_match and manifest_match and md_match):
            raise RuntimeError("index/manifest/MD readback failed")
        receipt.update(index_readback=True, manifest_readback=True, md_readback=True)
        if previous_receipt:
            receipts = [r for r in receipts if r.get("idempotency_key") != event]
        receipts.append(receipt)
        atomic_jsonl(receipts_path, receipts)
        return receipt


def persist_failure(data_dir: pathlib.Path, packet: dict[str, Any], error: Exception) -> dict[str, Any]:
    log_path = data_dir / "auto_archive" / "failure_records.jsonl"
    lock_path = data_dir / "auto_archive" / ".archive.lock"
    source_path = str((packet.get("source") or {}).get("path", ""))
    safe_error = str(error)
    if source_path:
        safe_error = safe_error.replace(source_path, "<source-path>")
    entry = {
        "failure_id": str(uuid.uuid4()),
        "status": "STAGING_FAILED",
        "idempotency_key": event_key(packet) if packet.get("task_id") and packet.get("run_id") else packet.get("idempotency_key", "UNKNOWN"),
        "issue_id": packet.get("issue_id", "UNKNOWN"),
        "task_id": packet.get("task_id", "UNKNOWN"),
        "run_id": packet.get("run_id", "UNKNOWN"),
        "expected_sha256": (packet.get("source") or {}).get("sha256", "UNKNOWN"),
        "error_type": type(error).__name__,
        "error": safe_error[:1000],
        "created_at": utc_now(),
    }
    with exclusive_lock(lock_path):
        rows = read_jsonl(log_path)
        rows.append(entry)
        atomic_jsonl(log_path, rows)
    return entry


def main() -> int:
    ap = argparse.ArgumentParser(description="674-293 single-writer local archive adapter")
    ap.add_argument("--packet", required=True, type=pathlib.Path)
    ap.add_argument("--data-dir", required=True, type=pathlib.Path)
    ap.add_argument("--roots", required=True, type=pathlib.Path)
    ap.add_argument("--failpoint", choices=["after_index", "after_md"])
    args = ap.parse_args()
    packet = json.loads(args.packet.read_text(encoding="utf-8-sig"))
    try:
        receipt = archive_asset(packet, data_dir=args.data_dir, roots_file=args.roots, failpoint=args.failpoint)
    except Exception as e:
        try:
            failure = persist_failure(args.data_dir, packet, e)
        except Exception as log_error:
            failure = {"status": "STAGING_FAILED", "error_type": type(e).__name__, "error": str(e), "failure_log_error": type(log_error).__name__}
        print(json.dumps(failure, ensure_ascii=False))
        return 2
    print(json.dumps(receipt, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
