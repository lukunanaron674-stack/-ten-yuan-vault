# CHARACTER_RESULT_SCHEMA｜角色 Agent 结果协议 v1.2

## 用途
规范 AG-11 角色 Agent 的新建、更新、审核与视觉任务输出。

角色任务与镜头任务分轨。角色卡写回不等于镜头状态推进。

## 统一头
```yaml
project_id: LLL
job_id:
character_task_id:
base_state_version:
agent: character
result_type: CHARACTER_RESULT
status: PASS|NEEDS_REVIEW|BLOCKED|STALE_RESULT
submitted_at:
```

## payload
```yaml
mode: CHARACTER_BUILD|CHARACTER_UPDATE|CHARACTER_AUDIT|CHARACTER_VISUAL_BRIEF

character:
  id:
  name:
  aliases: []
  canon: STAGING|LOCKED
  region: cyan|red|pink|cross_region|unassigned
  # Legacy only: preserve inherited values; do not use as a new combined classification.
  narrative_level: NPC|RECURRING|KEY|PROTAGONIST
  character_position: PROTAGONIST|NPC|UNKNOWN
  narrative_leverage: KEY|NON_KEY|UNKNOWN
  recurrence_status: RECURRING|EPISODIC|ONE_SHOT|UNKNOWN
  # Legacy free-text display; new evidence belongs in story_function_events.
  story_function:
  story_function_events:
    - scope_id:
      goal:
      function:
      action:
      state_before:
      state_after:
      substitution_cost:
      evidence_refs: []
  world_bearing: [] # MECHANISM|LIFE|PROBLEM; independent from story_function
  identity_core:
  organization:
    value:
    status: CONFIRMED|CANDIDATE|NONE
  world_mechanism_refs: []
  world_seed_refs: []
  geography:
    location:
    status: CONFIRMED|CANDIDATE|UNKNOWN
    environment_pressures: []
    character_consequences: []
  world_position_status: CONFIRMED|CANDIDATE|UNKNOWN
  world_alignment: PASS|PARTIAL|CONFLICT|UNASSIGNED
  color_bucket: C01|C02|C03|C04|C05|UNASSIGNED
  color_bucket_status: VERIFIED|PROVISIONAL|NEEDS_ASSET_VERIFY
  color_sort_id:
  visual_readiness: READY_VISUAL|HEAD_ONLY_DESIGN_PENDING|ASSET_UNVERIFIED

tenyuan:
  main:
  secondary: []
  source_refs: []
  source_status: CANON|AUTHOR_INPUT|INFERRED|UNKNOWN
  verification_status: VERIFIED|NEEDS_TENYUAN_REVIEW|NOT_APPLICABLE
  behavior_evidence: []
  forbidden_inferences: []

body_structure:
  status: LOCKED|PARTIAL|EXPLORING|NEEDS_GRAYBODY_TEST
  source_priority:
    - AUTHOR_IMAGE
    - AUTHOR_NUMERIC
    - CHARACTER_CARD
    - TENYUAN_BODY_RESEARCH
    - STANDARD_ANATOMY
  numeric_profile: []
  observed_variables:
    head_body_ratio:
    shoulder_width:
    ribcage_length:
    pelvis_width:
    leg_torso_ratio:
    joint_mass:
    extremity_mass:
    center_of_gravity:
  unknown_regions: []
  candidate_body_types: []
  conflict_notes: []
  graybody_test_required: false

visual:
  identity_anchor: []
  style_anchors: []
  frozen_visuals: []
  variable_visuals: []
  negative_visuals: []
  silhouette_rule:
  proportion_rule:
  palette_rule:
  required_views:
    - medium_full
    - medium_full_alt
    - head_closeup
    - three_quarter_upper
  layout: "9:16 2x2"
  asset_status: EXISTING|MISSING|PENDING_STYLE_REVIEW|APPROVED

h3_readiness:
  packet_required: true
  packet_ref:
  cognition_visual_alignment: PASS|FAIL|AMBIGUOUS
  four_grid_alignment: PASS|FAIL|AMBIGUOUS|N_A
  production_gate: READY_FOR_H3|NEEDS_CHARACTER_REPLAN|NEEDS_ASSET_FIX|NEEDS_STYLE_REVIEW|BLOCKED

asset_gaps: []
conflicts: []
blocked_by: []

world_implications:
  - source: VISUAL_EVIDENCE|CHARACTER_NEED|REPEATED_PATTERN
    evidence:
    proposed_world_rule:
    scope: PERSONAL|GROUP|ORGANIZATION|GEOGRAPHY|CITY|REGION
    affected_population:
    status: NONE|CANDIDATE|WORLD_CHECK|WORLD_PROPOSAL

writeback:
  character_card_path:
  character_index_path: "黎黎隆项目/03_角色/角色库/00_角色总索引.md"
  card_action: CREATE|UPDATE|NONE
  index_action: UPDATE|NONE
  written: false

next_route: NONE|TENYUAN_REVIEW|WORLD_CHECK|ASSET_CHECK|LOCAL_CODEX_RENDER|IMAGE_GENERATE|STYLE_REVIEW|CHARACTER_WRITEBACK|DIRECTOR
```

## v1.2｜角色叙事维度分轴与兼容迁移

`narrative_level` 是 v1.1 的混合枚举，只为读取历史结果保留；新结果不得用它同时表达 NPC、KEY、RECURRING 与 PROTAGONIST。

- `character_position`：角色相对主角的位置，PROTAGONIST / NPC / UNKNOWN。
- `narrative_leverage`：对主事件条件的杠杆，KEY / NON_KEY / UNKNOWN。KEY 必须有具体选择改变路径、资源、关系、信息条件或结果的证据。
- `recurrence_status`：再次登场必要性，RECURRING / EPISODIC / ONE_SHOT / UNKNOWN。重复出现不自动等于 KEY。
- `story_function_events`：事件级功能，必须绑定 scope_id、goal、function、action、state_before/state_after、substitution_cost 和 evidence_refs；可多项、可随场景变化。
- `world_bearing`：MECHANISM / LIFE / PROBLEM，可多选；说明角色承担的世界接口，不替代事件功能或叙事杠杆。
- 旧值迁移：旧 `NPC` 只映射 character_position；旧 `PROTAGONIST` 只映射 character_position；旧 `KEY` 只映射 narrative_leverage；旧 `RECURRING` 只映射 recurrence_status。其余维度保持 UNKNOWN，不做推断。旧值原样保留在 `narrative_level`，不删除历史。

硬门：
1. 不把 FUNCTIONAL 当作角色等级；功能必须按具体事件/目标记录。
2. 同一角色可同时是 NPC + KEY + RECURRING，并可在不同事件承担不同功能。
3. 缺少 event_id/目标/状态变化/证据时，story_function_events 不得写成已验证。
4. 没有反例与替代性检查时，不因“出场多、职业特殊、视觉完成度高”升级 KEY。

## 硬门
1. 新角色默认 `canon: STAGING`。
2. LOCKED 需要作者明确确认，不由角色 Agent 自行升级。
3. 新生/克/补关系无正本证据时必须 `NEEDS_TENYUAN_REVIEW`。
4. 需要新世界规则时转 WORLD_CHECK / WORLD_PROPOSAL，不在角色卡里偷偷造 Canon。
5. 视觉任务必须同时给 identity_anchor 与 style_anchors；二者职责不得混淆。
6. 新图经 AG-06 审核总分 <80 时，`visual.asset_status` 不得为 APPROVED。
7. 核心冻结项变化直接 REPLAN，不允许靠平均分蒙混过关。
8. 没有真实 asset_id / source_path / sha256 或仓库真实路径时，不得伪造资产已归档。
9. 角色卡写回后 `writeback.written=true`，但这不改变 SHOT / RENDER 状态。
10. 世界位置、十元、视觉、身体结构、资产状态必须独立记录，禁止互相推导为“都已确认”。
   十元还必须拆成 `source_status` 与 `verification_status`：作者输入可以明确存在，同时理论关系仍需复核。
11. 作者原稿/作者数字比例优先于十元体型研究；理论冲突只能记录，不得自动修正原稿。
12. 原稿未确认的身体区域必须进入 `unknown_regions`，AI首次补全不得直接升级为 LOCKED。
13. XN vs X 分界仍为研究态；需要时 `body_structure.status=NEEDS_GRAYBODY_TEST`。
14. 数字比例必须绑定身体落点、主辅权重、分布与证据状态，不得把单个数字当固定体型标签。
15. 角色视觉默认 `next_route=LOCAL_CODEX_RENDER`；只有用户明确指定其他生图链时才使用 IMAGE_GENERATE。
16. LOCAL_CODEX_RENDER 完成必须有真实 receipt + output sha256；仅写 prompt 不算生成完成。
17. 角色进入 H3 前必须生成 CHARACTER_H3_READY_PACKET；没有 READY_FOR_H3 不得被镜头/H3流程消费。
18. 四宫格逐格 identity/cognition/proportion/costume 任一核心 FAIL，production_gate 不得 READY_FOR_H3。

## 角色视觉回写
风格审核 PASS 后，角色 Agent只追加/更新：
- 已审核视觉资产 ID/路径；
- 审核分数与版本；
- 当前主参考；
- 仍待补视图。

失败图只允许记录在探索/失败记录，不得设为主参考。
