---
type: repository-root-rules
status: canonical-current
version: v2.0
updated: 2026-07-30
authority_level: L0
scope: all
---

# AI Agent Rules for ten-yuan-vault

This workspace is an Obsidian vault, not a normal code repository.

L0 only governs startup, authority, safety, and write boundaries. It does not define 十元 endpoints, relations, dynamic-chain mechanisms, cases, ratings, or project conclusions.

## 1. Minimum Boot Sequence

Before reading or writing the vault:

1. Record the latest `main` commit SHA.
2. Read `00-中枢索引/AI文件权力与任务总览.md`.
3. Read `00-中枢索引/总入口.md`.
4. Classify the task scope, then follow the L1 gate or rolling hub registered for that scope.
5. Read the relevant L2 canon before making knowledge judgments.

Scope routes:

- 十元关系审计：`07-Codex大脑库/每次任务必读_十元关系防遗忘清单.md` → its declared execution gate and current card/canon chain.
- 生克补动态链：`08-生克补动态链研究/每次任务必读_生克补动态链滚动中枢.md` → its declared execution gate, index, template, and exact previous case.
- 十元语义空间：`01-十元系统/05-十元语义空间/README_十元语义空间研究总入口_v1.0.md` → the registered validation or compile route.
- 专项知识生产：only when the task explicitly enters that workflow, read `07-Codex大脑库/给 Codex 看的训练协议.md`.
- 原创故事/故事十元构成/故事修订/自媒体改编：先按 L0 完成任务分类并明确具体故事和真实稿件路径，再读 `10-创作/00_AI故事创作_读取路由与验收.md`。此文件为 L3 创作检索与验收路由，不覆盖 L1/L2；用户问「你写的故事十元构成」应优先回答当前作品，而不是十元百科。
- 静态文字横纵构图：当用户要求文字横纵构图、静态视觉线、多泳道关系、剧情横纵网、审核反馈/依赖回流时，必须读取 `07-Codex大脑库/skills/story-horizontal-vertical-text/SKILL.md` 及其所指向的 `黎黎隆项目/20_Agent系统/04_协议/STORY_TENYUAN_CROSS_VERTICAL_PROTOCOL.md`。**先出等宽纯文字主图**，横向同层多方与流向、纵向跨层因果、反馈回流都须清楚；禁止用散文、普通表格、独立角色时间线或 Obsidian 卡片排布冒充文字横纵构图。这是逻辑/文本图 Skill，与上一条 Canvas 几何排版 Skill 相互独立。
- ChatGPT 对话价值保护与 Linear 归档：任何包含研究、问题发现、创作成果、决策、实验或工程推进的 ChatGPT Web 对话，必须读取并遵守 `07-Codex大脑库/skills/conversation-linear-ledger/SKILL.md`。F12 使用 conversation_id 增量归档到现有 `03-对话归档`；有实质价值的对话必须路由到唯一主 Linear 工单，先复用并经 674-294 Recover Before Create，再由 674-77 维护来源关联、由 674-276 维护执行回执。未读回 Linear 或未验证本地桥时保持 PENDING_TRIAGE/UNKNOWN，不得宣称已完成；不得为每个 Chat 盲目新建工单。该规则不声称 DOM 捕获等于完整转录，也不将本地归档当成理论正本。
- Linear 工单执行与交付回执：执行任何 Linear 工单前，先读取该工单最新 CURRENT_SNAPSHOT、依赖与验收条件，并遵守 674-276 WORK-DELIVERY-GOVERNANCE v1.0（https://linear.app/674/issue/674-276/chatgptworker问题系统架构zzxnpath执行反馈总控重构）；派发走 674-77，编号/去重/承接核对 674-294，每小时健康巡检复用 674-116。先通过 READY 合同门（目标、交付物、验收、正本来源、执行主体/端、依赖、风险/回滚、下一动作、产物路径）；每轮留 START/PROGRESS/VERIFY 对应回执。Linear 状态、施工方案或模拟测试不能代替真实运行证据；DONE 必须有任务类型对应的可核验证据；BLOCKED 只限具体子任务并附错误证据和替代路径。此处只规定启动路由，具体任务事实仍以业务工单与 canonical 为准。
- Canvas 排版与 Obsidian 可视化（CANVAS-DEFAULT-SKILL，USER 2026-11-01 明确要求默认执行）：**任何新建、编辑、补节点、接入素材、更新链接、调整分组或几何的 `.canvas` 任务，均必须主动读取并应用** `07-Codex大脑库/skills/obsidian-canvas-layout/SKILL.md`（现行 v1.5.1）及相关 Linear 674-77/XN-CANVAS-01 规则，**不等用户提醒“使用排版 Skill”**。先检查已有唯一 Canvas、原始节点/边及证据资料；内容修改后自动按布局 Skill 做只读审计、必要时干跑与安全原位调整、文字自适应与多中心排布，最终校验节点ID、颜色、文字、引用、边、分组归属、零越界与零重叠，再 Git SHA 回读；无法安全自动重排则 FAIL CLOSED 并报告阻塞。不得复制第二份 Canvas、不得改变理论正本，不得将程序 PASS 冒充 Windows Obsidian 视觉 PASS（未实屏验收标 WAIT_LOCAL_UI）。独立静态横纵文字构图仍遵守其自身 Skill。

- 软件界面操作默认结构优先（UI-STRUCTURE-FIRST，674-77 已结项能力；全局执行治理见 [674-276](https://linear.app/674/issue/674-276) 的 UI-STRUCTURE-DEFAULT）：Codex、WorkBuddy 及其他本地代理执行任何涉及软件界面识别/操作/验收的任务，必须先加载77已有Skill或适配器，核实当前已授权接口，按 API/内部数据/CLI → DOM/AX/Windows控件树 → 定向截图 的顺序选择；常规查状态、节点/边、坐标、按钮、点击/拖动、保存及回读优先结构数据和前后差量，禁止无理由先截图、重复全屏截图或将图像代替结构断言。仅实际像素/审美/样貌验收、结构不可读或无法确认安全目标时允许最小必要截图，记录原因；无法安全定位则暂停该操作，不猜坐标。每次任务回执记录实际工具、结构调用与截图次数（含0）、例外原因及读回结果；不可观测项如实标未知，不要求Token计量。保留人工停止、授权、预算与隔离边界，不重开77、不新增执行器；342为首个接入验收点，其他UI任务随现有执行路径接入。本条为启动门禁，不代表本机运行器已强制执行。

A task has not started until its registered L1 gate and relevant L2 canon have been read.

## 2. Authority and Conflict Order

```text
L0 root rules
→ L1 scope gate / rolling hub
→ L2 theory canon
→ L3 route / governance
→ L4 ledger / audit evidence
→ L5 case / project / material
→ L6 archive / legacy / superseded
```

- Process questions obey L0/L1.
- Knowledge judgments obey L2.
- File identity, routing, and coverage obey L3.
- L4/L5 provide evidence only.
- L6 preserves history only.
- Newer dates, longer files, or titles containing “总 / 正本 / 完成” do not raise authority by themselves.
- If same-level conflict remains unresolved, mark `待二审` or `未判定`; do not silently choose one file.

## 3. Repository Safety

1. Do not delete files unless the user explicitly authorizes deletion or cleanup.
2. Before deletion, verify the exact path, current role, references, replacement, and whether unique evidence would be lost.
3. Do not move large folders without a written migration plan and verified redirect/index updates.
4. Do not directly change L2 theory canon under `01-十元系统` unless the user asks or the task explicitly authorizes a high-confidence correction.
5. Do not change official ratings or review conclusions in `05-银矿库` unless asked.
6. Do not create new top-level folders.
7. Before creating a file, check for an existing file with the same function; prefer updating the existing file.
8. AI/F12 outputs remain `pending-absorb` until promoted through the registered review route.
9. Never invent a category, parent, is-a relation, canonical status, commit SHA, run result, or evidence.
10. A ledger entry, Canvas edge, co-occurrence, sequence, contrast, or visual similarity does not by itself prove a theory relation.
11. **Single-source updates**: if a Canvas, document, or data index for the requested function already exists, edit that exact file in place. Do not create suffixed variants such as `_实验版`, `_v2`, `_接入版`, `_标题总览` or copies merely to represent a revision unless the user explicitly authorizes a genuinely separate artifact. Use Git commits for version history; preserve content, IDs, and source evidence and validate all links before duplicate cleanup.

## 4. Write Discipline

1. Read the current blob and latest `main` before replacing an existing file.
2. Preserve unrelated user content and unique historical evidence.
3. Governance work may change routing, status, and authority labels, but must not silently rewrite theory.
4. Every write must be followed by a remote read-back of the changed path.
5. Automation success may be reported only when its own L1 gate and canonical ledger success conditions are satisfied.
6. Canvas visualizes structure; it never creates theory authority.

## Core Principle

入口只指路，门禁管执行，理论管判断，治理管身份，案例进二审，账本只证明运行，归档只保留历史。
