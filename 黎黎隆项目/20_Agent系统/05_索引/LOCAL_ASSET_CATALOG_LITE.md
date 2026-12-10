# LOCAL_ASSET_CATALOG_LITE｜本地素材库轻量入口

status: PARTIAL_INDEXED
catalog_version: 293-AA-20261202-001
schema_version: "1.2"
generated_at: 2026-12-02T14:30:00Z
asset_count: 348
duplicate_count: null
coverage: incremental; historical 345 rows preserved, full-root rescan not performed

## 最近增量
- added: 3 verified A04 records (source reference, run001 failed history, run002 candidate)
- exact_sha_duplicates_in_batch: 0
- pending_review: 2 (UNREVIEWED)
- failed_render: 1 (preserved, excluded from normal candidate view)
- user_decision_written: 0
- current root mapping is local-only in `.local_asset_roots.json`

## 说明
- This is a partial incremental index. It does not certify the existence or integrity of every historical row.
- Full local catalog records remain in the existing `asset_manifest.jsonl` and query projection in `asset_index.jsonl` / `角色素材索引.base`.
- No source files were moved, copied, or overwritten. Review and archive status remain independent.