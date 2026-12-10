import json
import pathlib
import sys
import tempfile
import threading
import unittest

from PIL import Image

_here = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(_here.parent))
sys.path.insert(0, str(_here))
from archive_adapter import archive_asset, persist_failure, read_jsonl


class ArchiveAdapterTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self.tmp.name) / "allowed"
        self.root.mkdir()
        self.data = pathlib.Path(self.tmp.name) / "data"
        self.data.mkdir()
        self.roots_file = pathlib.Path(self.tmp.name) / "roots.json"
        self.roots_file.write_text(json.dumps({"roots": [{"root_id": "SCENE_REF", "absolute_path": str(self.root)}]}), encoding="utf-8")
        self.a = self.root / "a.png"
        self.b = self.root / "b.png"
        self.write_image(self.a, (20, 30, 40))
        self.write_image(self.b, (90, 80, 70))

    def tearDown(self):
        self.tmp.cleanup()

    @staticmethod
    def write_image(path, color):
        Image.new("RGB", (4, 3), color).save(path, format="PNG")

    def packet(self, path=None, run="run1", version="v1", sha=None):
        return {
            "task_id": "task1",
            "run_id": run,
            "output_index": 0,
            "asset_type": "SCENE",
            "media_type": "IMAGE",
            "source": {"path": str(path or self.a), "sha256": sha},
            "version": version,
            "entity_id": "entity1",
            "scene_id": "scene1",
            "asset_purpose": "PRODUCTION_ASSET",
            "review_state": "UNREVIEWED",
            "review_scope": "WHOLE_IMAGE",
            "description": {"version": "p1", "positive": "room", "sha256": "prompt-hash"},
            "generation_params": {"model": "fixture", "seed": 7},
        }

    def archive(self, packet, **kwargs):
        return archive_asset(packet, data_dir=self.data, roots_file=self.roots_file, **kwargs)

    def rows(self):
        return read_jsonl(self.data / "asset_index.jsonl")

    def test_duplicate_event_is_idempotent(self):
        first = self.archive(self.packet())
        index_before = (self.data / "asset_index.jsonl").read_bytes()
        manifest_before = (self.data / "asset_manifest.jsonl").read_bytes()
        backups_before = sorted((self.data / "auto_archive" / "backups").glob("*"))
        second = self.archive(self.packet())
        self.assertEqual(first["asset_id"], second["asset_id"])
        self.assertEqual("NO_OP", second["status"])
        self.assertTrue(second["event_replay"])
        self.assertEqual(1, len(self.rows()))
        self.assertEqual(1, len(read_jsonl(self.data / "auto_archive" / "archive_receipts.jsonl")))
        self.assertEqual(index_before, (self.data / "asset_index.jsonl").read_bytes())
        self.assertEqual(manifest_before, (self.data / "asset_manifest.jsonl").read_bytes())
        self.assertEqual(backups_before, sorted((self.data / "auto_archive" / "backups").glob("*")))

    def test_same_sha_different_path_adds_location_not_asset(self):
        self.b.write_bytes(self.a.read_bytes())
        self.archive(self.packet())
        receipt = self.archive(self.packet(path=self.b, run="run2"))
        self.assertEqual(1, len(self.rows()))
        self.assertEqual(2, len(receipt["locations"]))

    def test_new_content_requires_new_version(self):
        self.archive(self.packet())
        with self.assertRaisesRegex(ValueError, "version conflict"):
            self.archive(self.packet(path=self.b, run="run2", version="v1"))
        receipt = self.archive(self.packet(path=self.b, run="run2", version="v2"))
        self.assertNotEqual(self.rows()[0]["asset_id"], receipt["asset_id"])
        self.assertEqual(2, len(self.rows()))

    def test_interrupted_index_commit_recovers_without_duplicate(self):
        packet = self.packet()
        with self.assertRaisesRegex(RuntimeError, "injected interruption"):
            self.archive(packet, failpoint="after_index")
        receipt = self.archive(packet)
        self.assertEqual(1, len(self.rows()))
        self.assertTrue(receipt["index_readback"] and receipt["manifest_readback"] and receipt["md_readback"])

    def test_corrupt_hash_and_out_of_root_path_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "SHA mismatch"):
            self.archive(self.packet(sha="0" * 64))
        outside = pathlib.Path(self.tmp.name) / "outside.png"
        self.write_image(outside, (1, 2, 3))
        with self.assertRaisesRegex(PermissionError, "outside the configured"):
            self.archive(self.packet(path=outside, run="run2"))
        self.assertEqual(0, len(self.rows()))

    def test_failure_record_is_persisted_without_source_path(self):
        packet = self.packet()
        source_path = packet["source"]["path"]
        entry = persist_failure(self.data, packet, PermissionError(f"denied: {source_path}"))
        log = (self.data / "auto_archive" / "failure_records.jsonl").read_text(encoding="utf-8")
        self.assertEqual("STAGING_FAILED", entry["status"])
        self.assertIn("<source-path>", log)
        self.assertNotIn(source_path, log)
        self.assertEqual(0, len(self.rows()))

    def test_asset_type_selects_configured_root_without_guessing_path(self):
        self.roots_file.write_text(json.dumps({"roots": [
            {"root_id": "SCENE_REF", "absolute_path": str(self.root)},
            {"root_id": "CHAR_REF", "absolute_path": str(self.root)},
        ]}), encoding="utf-8")
        packet = self.packet()
        packet["asset_type"] = "CHARACTER"
        receipt = self.archive(packet)
        self.assertEqual("CHAR_REF", receipt["root_id"])

    def test_unknown_reference_sha_does_not_guess_parent_from_same_scene(self):
        parent = self.archive(self.packet(path=self.a, run="parent", version="v1"))
        child = self.packet(path=self.b, run="child", version="v2")
        child["provenance"] = {"reference_sha256": "b" * 64}
        receipt = self.archive(child)
        child_record = next(row for row in self.rows() if row["asset_id"] == receipt["asset_id"])
        self.assertNotEqual(parent["asset_id"], child_record["asset_id"])
        self.assertIsNone(child_record["parent_asset_id"])
        self.assertEqual("UNRESOLVED_REFERENCE_SHA", child_record["lineage_state"])
        self.assertEqual("b" * 64, child_record["provenance"]["reference_sha256"])

    def test_explicit_null_parent_is_supported(self):
        packet = self.packet()
        packet["parent_asset_id"] = None
        receipt = self.archive(packet)
        child_record = next(row for row in self.rows() if row["asset_id"] == receipt["asset_id"])
        self.assertIsNone(child_record["parent_asset_id"])
        self.assertEqual("EXPLICIT_NONE", child_record["lineage_state"])

    def test_reference_sha_resolves_parent_only_when_sha_is_catalogued(self):
        parent = self.archive(self.packet(path=self.a, run="parent", version="v1"))
        import hashlib

        child = self.packet(path=self.b, run="child", version="v2")
        child["provenance"] = {"reference_sha256": hashlib.sha256(self.a.read_bytes()).hexdigest()}
        receipt = self.archive(child)
        child_record = next(row for row in self.rows() if row["asset_id"] == receipt["asset_id"])
        self.assertEqual(parent["asset_id"], child_record["parent_asset_id"])
        self.assertEqual("REFERENCE_SHA_MATCHED", child_record["lineage_state"])

    def test_unknown_explicit_parent_is_rejected(self):
        packet = self.packet()
        packet["derived_from_asset_id"] = "AST-SCENE-NOT-IN-INDEX"
        with self.assertRaisesRegex(ValueError, "not present in the current index"):
            self.archive(packet)
        self.assertEqual(0, len(self.rows()))

    def test_concurrent_same_event_commits_one_record(self):
        results, errors = [], []

        def run():
            try:
                results.append(self.archive(self.packet()))
            except Exception as e:
                errors.append(e)

        threads = [threading.Thread(target=run) for _ in range(2)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        self.assertFalse(errors, errors)
        self.assertEqual(1, len(self.rows()))
        self.assertEqual(2, len(results))


if __name__ == "__main__":
    unittest.main(verbosity=2)
