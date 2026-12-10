---
name: auto-archive
description: Archive AI-generated images, video, descriptions, and production parameters into the existing 674-293 Obsidian asset catalog. Use after an authorized local generation or file import has a real output path and source receipt.
---

# AUTO-ARCHIVE adapter v1.0

## Purpose

Use the existing 674-293 asset records, Markdown pages, and `角色素材索引.base`. The adapter validates a real file, assigns the established content-derived asset ID, updates the existing catalog projections atomically, and returns a read-back receipt. It does not create another catalog.

## Call

Call the Python function `archive_asset(packet, data_dir=..., roots_file=...)` or invoke the CLI:

```powershell
& '<python-with-Pillow>' '<vault>/黎黎隆项目/03_角色/角色库/10_角色仓库/03_审核数据/auto_archive/archive_adapter.py' `
  --packet '<packet.json>' `
  --data-dir '<vault>/黎黎隆项目/03_角色/角色库/10_角色仓库/03_审核数据' `
  --roots '<vault>/黎黎隆项目/.local_asset_roots.json'
```

The packet schema is `schemas/archive-packet.schema.json`. `source.path` must be a regular file under a configured local root. Use `source.root_id` to disambiguate `CHAR_REF` and `SCENE_REF` when roots overlap; otherwise the adapter prefers the root indicated by `asset_type`. Supply the expected SHA when available. Images must decode with Pillow; video/audio require `ffprobe`; text and JSON sidecars must decode as UTF-8. The source file is never moved or overwritten.

## Required facts

Supply `task_id`, `run_id`, `output_index`, `media_type`, `source.path`, `asset_type`, `version`, `entity_id`, `scene_id`, `asset_purpose`, and `review_scope`. Add the positive/negative description and prompt hash/version plus workflow ID/hash, model, seed, dimensions, job ID, reference IDs and `derived_from_asset_id` when actually known. Unknown facts remain `UNKNOWN`; do not infer them from filenames. Parent lineage is resolved only from an explicit `derived_from_asset_id`/`parent_asset_id` (including explicit `null`) or a catalogued `reference_sha256` match. Shared entity/scene labels never establish parentage. An unmatched or ambiguous reference SHA leaves `parent_asset_id: null` and records an unresolved lineage state while preserving provenance.

## State rules

- SHA-256 identifies exact bytes. New IDs use `AST-{TYPE}-{SHA8}` with a full-SHA collision check; an existing full-SHA match reuses its ID and adds source/location references.
- `task_id + run_id + output_index` is the default idempotency key. A completed event replay validates the source and projections, then returns `NO_OP` without rewriting them. An interrupted partial commit resumes the missing projection without adding another asset.
- A changed file gets a new content asset ID and version. A reused version label for different bytes in the same entity/scene is a conflict; stop that one event and preserve evidence.
- `review_state` is independent of storage state. A new item defaults to `UNREVIEWED`; the adapter never writes `USER PASS`, changes Canon, or sets H3 readiness.
- Failed renders remain indexed with `asset_purpose: FAILED_RENDER` and are hidden from ordinary candidate views. They remain in the history view.
- Classification/AI pre-screen failure is stored as `UNKNOWN`/`UNCLASSIFIED`; it does not block unrelated assets.

## Storage and recovery

The single-writer lock serializes updates to the existing `asset_index.jsonl`, `asset_manifest.jsonl`, and per-asset Markdown projection. Each write has a timestamped pre-write backup. Files are written by atomic replace. If interrupted after one projection, rerun the same packet: the asset ID/SHA/event key reconcile the remaining projections without rerendering or duplicating the asset. A failed source path, invalid bytes, permission violation, or version conflict returns `STAGING_FAILED` and leaves catalog projections unchanged.

## Read-back

Accept `ARCHIVED` only when the source can be re-opened, its SHA still matches, the asset appears once in both JSONL projections, the Markdown page is readable, and the receipt reports all readbacks true. Receipts live in `auto_archive/archive_receipts.jsonl`. The 173 Base view is a read-only queue; author review is separate and is never an archive prerequisite.
