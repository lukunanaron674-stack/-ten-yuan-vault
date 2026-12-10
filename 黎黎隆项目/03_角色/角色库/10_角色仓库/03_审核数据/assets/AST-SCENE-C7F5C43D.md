---
title: "AST-SCENE-C7F5C43D"
tags:
  - "asset"
  - "auto-archive"
  - "scene"
asset_id: "AST-SCENE-C7F5C43D"
version: "v1"
sha256: "c7f5c43d9848101c7885955d0086e93f55484f72cafacae7785a0a13950a4625"
root_id: "SCENE_REF"
relative_path: "674-276/276-N8N-20261202-001/A04_QJ_maintenance_corridor_00001_.png"
media_type: "IMAGE"
asset_purpose: "FAILED_RENDER"
style_family_id: "UNKNOWN"
style_status: "EXPERIMENT"
review_state: "UNREVIEWED"
review_scope: "WHOLE_IMAGE"
source_issue: "674-276"
task_id: "674-276-QJ-A04-001"
run_id: "276-N8N-20261202-001"
entity_id: "LLL-TY-EVENT-PILOT-001"
scene_id: "SC-CAND-H06-001/A04"
parent_asset_id: null
lineage_state: "UNRESOLVED_REFERENCE_SHA"
md_path: "黎黎隆项目/03_角色/角色库/10_角色仓库/03_审核数据/assets/AST-SCENE-C7F5C43D.md"
---

# AST-SCENE-C7F5C43D · v1

- Locator: `SCENE_REF/674-276/276-N8N-20261202-001/A04_QJ_maintenance_corridor_00001_.png`
- SHA-256: `c7f5c43d9848101c7885955d0086e93f55484f72cafacae7785a0a13950a4625`
- Bytes: 641242
- Dimensions: 1024×576
- Purpose: `FAILED_RENDER`
- Review: `UNREVIEWED` / `WHOLE_IMAGE`

## Provenance

```json
{
  "reference_version": "candidate-20261201",
  "reference_sha256": "b4cdd5fdc2874e4dde3019b0f9422c459fd943238706c68c5913d2919685db73",
  "source_event": "276-N8N-20261202-001",
  "source_issue": "674-276",
  "failure_reason": "First render omitted the requested maintenance props",
  "disposition": "RETAINED_UNSUBMITTED"
}
```

## Description and production parameters

```json
{
  "description": {
    "positive": "Environment-only wide 16:9 painterly 2D animation background of a quiet side maintenance corridor inside Qingjing Sanctuary. Preserve the exact cold-grey carved stone and matte dark-teal inset panel materials from the supplied reference. Add subtle maintenance seams, a few sparse teal-green interface lights, soft pale blue-grey reflected daylight, broad readable color masses and restrained inked edges. Include a low practical repair bench, a few neatly arranged hand tools, recessed storage and an orderly cared-for atmosphere. Keep the established sanctuary architecture and material language. This is a new WHAT_IF scene candidate, not an approved map or canon location. Composition: wide establishing view, clear foreground/midground/background separation, corridor path leading into the middle distance, open circulation space, readable maintenance props, no characters.",
    "sha256": "7611e01cf28df8b3b41aec95c293c2c52a80cf24a445da0ebd295d0bbeb85021",
    "version": "A04-n8n-sdxl-2026-12-02-1",
    "source_ref": "worktree:674-276-n8n-prod-loop/outputs/276-N8N-20261202-001.manifest.json",
    "negative": "people, figures, silhouettes, faces, clergy, disarray, heavy machinery, neon, gears, symbols, religious iconography, text, watermark, logo, clutter, perspective distortion, changed architecture, new world mechanism, photorealistic, 3D render, over-detail, oversaturated colors, blurry, low resolution"
  },
  "generation_params": {
    "parameters": {
      "cfg": 5.2,
      "scheduler": "normal",
      "sampler": "euler",
      "steps": 24
    },
    "source_ref": "worktree:674-276-n8n-prod-loop/workflows/674-276-qj-a04-api-20261202.json",
    "seed": 20261202,
    "job_id": "15c0f12e-e531-4610-a635-33adc3f12872",
    "workflow_hash": "b6e774c0c60dc754e80fbc976c3e4bc48cfda632b3e38d6bb0c800d4da2ffb2c",
    "n8n_workflow_id": "72UBOPXahhA42lE6",
    "workflow_id": "SCIMG02-seedA01-wide-adapted-qj-a04",
    "model": "novaAnimeXL_ilV190.safetensors + lililong_scene_focus_v04_96.safetensors"
  },
  "ai_technical_review": {
    "scope": "requested maintenance props",
    "notes": "Repair bench/tools/cot/garments were incomplete; retained as failed render history.",
    "status": "FAILED_RENDER"
  }
}
```
