# 674-293 AUTO-ARCHIVE adapter v1.0

This package is the local 293 writer for the existing Obsidian catalog. It updates `asset_index.jsonl`, `asset_manifest.jsonl`, per-asset Markdown pages consumed by `角色素材索引.base`, and an append-only receipt log. It does not write the 276 n8n workflow, the 173 review manifest, or a second asset database.

## Installed paths

- Adapter and tests: `黎黎隆项目/03_角色/角色库/10_角色仓库/03_审核数据/auto_archive/`
- Asset Markdown pages: `黎黎隆项目/03_角色/角色库/10_角色仓库/03_审核数据/assets/`
- Existing Base: `黎黎隆项目/03_角色/角色库/10_角色仓库/base/角色素材索引.base`
- Local-only root mapping: `黎黎隆项目/.local_asset_roots.json` (Git-excluded)
- Real binary source files: existing ComfyUI output paths under configured `SCENE_REF`; files are indexed in place, not copied.

## CLI

```powershell
& 'C:\ComfyUI_portable\ComfyUI_windows_portable\python_embeded\python.exe' `
  'C:\work\ten-yuan-vault\黎黎隆项目\03_角色\角色库\10_角色仓库\03_审核数据\auto_archive\archive_adapter.py' `
  --packet '<packet.json>' `
  --data-dir 'C:\work\ten-yuan-vault\黎黎隆项目\03_角色\角色库\10_角色仓库\03_审核数据' `
  --roots 'C:\work\ten-yuan-vault\黎黎隆项目\.local_asset_roots.json'
```

Output is one JSON receipt. Use exit code 0 only for an archive/read-back receipt; validation or path errors return exit code 2 and a `STAGING_FAILED` result. A completed event replay returns `NO_OP`; an interrupted partial write resumes. 276 can call this CLI with the saved packet; no change to the existing 276 workflow is required.

## Recovery and rollback

The adapter serializes writers with `.archive.lock` and backs up both existing JSONL projections before each commit. To roll back this batch, stop adapter calls, select the timestamped pre-write copies under `auto_archive/backups/pre-write-*`, and atomically restore only the files listed in the batch receipt. Remove only the three new asset Markdown pages by their recorded asset IDs if the rollback is intentional; leave all source PNGs in their original locations. Do not restore an older whole-vault snapshot or rewrite unrelated files.

## Verification scope

Twelve isolated tests cover duplicate events, same bytes at a second path, distinct versions and conflicting version labels, interruption/recovery, SHA and path rejection, concurrent calls, root selection, failure-record path redaction, and conservative parent lineage. The three production PNGs are separately validated by real SHA-256 and Pillow decode, then read back from both existing JSONL projections and their Markdown pages. Base configuration readback is verified; Obsidian UI rendering was unavailable during this run.

Parent lineage accepts only an explicit `derived_from_asset_id`/`parent_asset_id` (including explicit `null`) or a unique catalog match for `reference_sha256`. Shared entity/scene labels do not prove lineage; missing or ambiguous hashes leave the parent null and retain the reference hash in provenance.

Schema: `schemas/archive-packet.schema.json`. Agent workflow: `20_Agent系统/01_Agent库/素材自动归档/SKILL.md`.
