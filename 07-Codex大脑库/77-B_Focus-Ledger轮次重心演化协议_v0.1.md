---
type: focus-ledger-protocol
status: pending-absorb
version: 0.1.0
updated: 2026-12-10
scope: 77-B
internal_alias: 77-B
parent_issue: 674-77
schema: 07-Codex大脑库/77-B_认知上下文数据合同.schema.json
fixtures: 07-Codex大脑库/77-B_Focus-Ledger回放样本_v0.1.json
---

# 77-B｜Focus Ledger 轮次重心演化协议 v0.1

> 状态：pending-absorb。它定义如何从对话增量识别研究重心变化，不是自动读取所有 Chat 的已部署程序。实际跨 Chat 连续性仍依赖 77-A 的原始来源与稳定身份。

## 1. 定义：什么才叫重心

**重心不是当前出现频率最高的话题，而是当前 scope 下，决定下一步工作和验收结果的主要问题/目标。**

一个 Focus 至少能回答：

- 当前要解决的目标是什么？
- 为什么它是当前主重心？
- 它的范围和验收边界是什么？
- 当前下一步是什么？
- 它从哪个前序重心来，是否有支线或暂停分支？
- 依据哪些用户指令、轮次和任务证据？

话题提及、举例、补充证据、临时联想，不自动成为主重心。

### 1.1 话题提及 vs 重心变化

| 对话变化 | 处理 | 是否改变主重心 |
|---|---|---|
| 只提到一个相关项目/工具/概念 | 保留为证据或关联知识 | 否 |
| 同一目标下补充新证据 | 更新 Knowledge/Evidence delta | 否 |
| 同一目标下缩小或扩大验收范围 | NARROW / EXPAND | 通常否，focus_id 保持 |
| 用户明确要求先做另一目标 | SWITCH | 是 |
| 用户明确回到之前暂停的目标 | RETURN | 是 |
| 当前目标分出独立可验收支线 | SPLIT | 默认否 |
| 多条支线被用户明确合并为一个目标 | MERGE | 视主重心是否改变 |
| 暂时不做某支线 | PAUSE | 只改变该支线状态；若暂停主线则需指定新主线或无主线 |
| 目标完成或被用户取消 | CLOSE | 若关闭主线，必须更新当前主重心 |

判断标准不是关键词，而是目标、交付物、验收条件、当前下一步是否发生了实质改变。

## 2. Focus 身份与作用范围

### 2.1 Focus ID

- focus_id 标识一个持续的问题/目标身份，不是某一句话或某个标题。
- 同一个 Focus 改名、补证据或调整措辞，不换 focus_id。
- 一个新目标只有在其目标或验收实质独立时才获得新 focus_id。
- 不能仅因两个目标使用相似词汇就合并。
- 关闭、暂停、折叠不删除历史身份。

### 2.2 Scope Key

Focus 只在明确 scope 内竞争主重心。按最具体的可核验身份定位：

1. conversation_id：当前 Chat 内的局部对话重心；
2. task_alias / Linear 原生 issue ID：具体任务的持续重心；
3. project_id：项目级重心；
4. workspace_id：工作区级背景重心。

更具体的 scope 优先。更宽 scope 可以提供背景，但不能静默覆盖当前 Chat 或当前任务的主重心。

### 2.3 跨 Chat 承接

- 同一个 conversation_id 的重开与分支，先按 77-A 原始身份和已验证父链恢复。
- 不同 conversation_id 不得因为标题相似、主题相似或同一个用户就自动合并。
- 不同 Chat 若明确指向同一个已登记 task_alias / Linear 原生 issue ID，可读取该任务的最新 Task Checkpoint；但仍须保留各自 conversation_id 的来源。
- 如果没有稳定任务/项目身份或无法读回来源，只能标记 CROSS_CHAT_LINK_UNKNOWN，不推断连续性。
- 新 Chat 可继承已核验的 CTX-0 规则与明确绑定的 CTX-1 任务检查点；不得继承未确认的模型推断重心。

## 3. 每轮识别规则

每个有实质内容的轮次只做一次增量判断：

1. 读取本轮用户输入、必要的助手结果和已完成工具回执。
2. 读取当前 scope 的活动主重心及最近检查点。
3. 判断本轮是提及、补证据、修正知识、改变范围、创建支线还是切换目标。
4. 若没有实质变化，输出 NO_OP，不生成 Focus Event。
5. 若存在可能变化，记录触发来源和判断理由。
6. 用户明确提出主重心变化时，按 USER_EXPLICIT 记录。
7. 模型推断出的变化只能形成待确认候选，不得直接改变活动主重心。
8. 更新后的主重心、支线状态和唯一下一步必须能回链到来源轮次。

### 3.1 强信号与弱信号

**强信号：用户明确表达目标或顺序变化。**

例如：
- “先暂停 A，优先做 B。”
- “回到之前的 C。”
- “这个目标完成，关闭它。”
- “把 A 拆成两个独立验收的分支。”

强信号可直接产生 USER_EXPLICIT 事件，但仍需写清前后状态和来源。

**弱信号：模型从对话内容推测方向变化。**

例如：
- 用户连续追问某个新概念；
- 出现一个可能更重要的阻塞；
- 新证据可能推翻当前方案；
- 话题从设计转到实现，但目标可能仍相同。

弱信号只能产生 MODEL_INFERRED 候选，approval_state 必须是 PENDING_USER_CONFIRMATION，changes_primary_focus 必须为 false。用户确认前，current_focus_id 保持原值。

重复提及、篇幅更长、模型更感兴趣、外部搜索结果更多，都不能单独构成主重心切换。

## 4. 转移类型与状态折叠

所有变化使用 R1 Schema 的 focus_event。事件追加写入，不覆盖旧事件。

| transition | 作用对象 | 状态规则 | 主重心规则 |
|---|---|---|---|
| CONTINUE | 当前 Focus | 更新证据/下一步；无实质增量则不写事件 | 保持 |
| NARROW | 当前 Focus | 缩小范围或验收边界 | 保持 focus_id |
| EXPAND | 当前 Focus | 扩大范围；须说明新增范围和风险 | 保持 focus_id，除非形成独立目标 |
| SWITCH | 新目标 Focus | 原主线转为暂停/支线，新目标成为主线 | 必须经用户明确或确认 |
| RETURN | 已暂停 Focus | 恢复该分支 | 必须经用户明确或确认 |
| SPLIT | 父 Focus | 建立多个关联支线，父节点保留 | 默认保持父 Focus 为主 |
| MERGE | 多个 Focus | 保留来源 ID，建立合并目标和谱系 | 若改变主线，必须经用户明确或确认 |
| PAUSE | 指定 Focus | 保留断点、暂停原因和恢复条件 | 暂停主线时必须指定新主线或 NO_ACTIVE_FOCUS |
| RESUME | 已暂停 Focus | 按原 focus_id 恢复 | 是否成为主线取决于用户是否确认 |
| CLOSE | 指定 Focus | 标记结束，保留历史与证据 | 关闭主线时必须指定下一主线或 NO_ACTIVE_FOCUS |

### 4.1 事件字段解释

沿用 R1 Schema：

- focus_id：本次事件主要作用于哪个 Focus 身份。
- previous_focus_ids：事件发生前受影响的 Focus 身份。
- current_focus_id：事件完成后当前活动主重心；无活动主线时使用保留值 NO_ACTIVE_FOCUS。
- related_focus_ids：关联支线、拆分结果、合并来源或相关 Focus。
- changes_primary_focus：本事件是否真的改变活动主重心。
- actor：USER_EXPLICIT / MODEL_INFERRED / SYSTEM_DERIVED。
- approval_state：USER_CONFIRMED / PENDING_USER_CONFIRMATION / NOT_REQUIRED。

对模型推断的切换建议，可以记录 transition=SWITCH，但必须 changes_primary_focus=false，current_focus_id 仍指向原主线，approval_state=PENDING_USER_CONFIRMATION。确认后再追加一条新的用户确认事件，不修改旧候选。

### 4.2 活动状态如何恢复

Focus 本身不靠一份不断覆盖的“最新摘要”维持，而是从事件流折叠得到：

- 最新一次获准的主重心变化决定 active primary。
- 最近一次 PAUSE 且之后没有 RESUME 的 Focus 为 PAUSED。
- SPLIT 建立的其他 Focus 可标为 SIDE_BRANCH；不抢主重心。
- MERGE 保留所有前序 focus_id，不能物理删除来源分支。
- CLOSE 后的 Focus 为 CLOSED；旧事件仍可回查。
- 用户确认前的模型推断事件进入 PENDING_SUGGESTION，不参与 active primary 折叠。

事件顺序优先使用来源消息的原始顺序；跨会话按来源时间和任务检查点。持久化实现应为追加日志提供单调 ledger_seq。若时间相同且无法从来源或 ledger_seq 确定顺序，标记 ORDER_UNKNOWN，不猜测状态。

## 5. 用户确认门与自动化边界

- 用户明确切换：直接记录并生效，不重复追问。
- 模型推断切换：保留当前主线，只提出一个简短确认候选。
- 用户未回答：保持旧主线；候选仍可查看，不自动过期删除。
- 用户明确拒绝：记录 DISMISSED/NO_OP 结果，不反复提出同一个候选，除非出现新证据。
- 用户明确要求“先别问，按当前目标继续”：继续当前主线，模型候选不生效。
- 自动化只负责捕获变化、保存来源、提醒待确认，不得擅自替用户重排高影响任务。

## 6. 文字 UI｜Focus Ledger 工作台

    77-B｜FOCUS LEDGER
    ├─ Scope
    │  ├─ Workspace / Project / Task / Conversation
    │  └─ 来源身份与最近读回时间
    │
    ├─ PRIMARY｜当前唯一主重心
    │  ├─ Focus ID / 目标 / 当前范围
    │  ├─ 为什么是主重心（用户指令 / 已核验证据）
    │  ├─ 当前验收条件
    │  └─ 唯一下一步
    │
    ├─ BRANCHES｜关联支线
    │  ├─ ACTIVE_SIDE
    │  ├─ PAUSED（显示暂停原因与恢复条件）
    │  ├─ PENDING_SUGGESTION（模型提议，未生效）
    │  └─ CLOSED（可回查，不删除）
    │
    ├─ TIMELINE｜轮次变化
    │  ├─ turn/source → transition → before/after
    │  ├─ 用户明确 / 模型推断 / 系统派生
    │  └─ 点击回到原始对话或证据
    │
    └─ REVIEW｜待确认
       ├─ 模型建议切换的理由
       ├─ 保持当前主线的影响
       └─ 用户确认前不改变 active primary

## 7. 回放验收

正例至少覆盖：

1. 用户明确 SWITCH：新 Focus 成为主重心，旧 Focus 暂停。
2. 用户明确 RETURN：暂停分支恢复为主重心。
3. SPLIT：新增支线但不自动抢主重心。
4. PAUSE / RESUME：同一 focus_id 可恢复，历史不丢。
5. NARROW / EXPAND：目标身份不变，只改变范围。
6. MERGE：来源 Focus 保留，合并目标有明确来源。
7. CLOSE：关闭主线后指定下一主线或 NO_ACTIVE_FOCUS。

负例至少覆盖：

1. 仅提到另一个项目：NO_EVENT，不切换。
2. 同一目标增加外部证据：只更新 Evidence/Knowledge，不切换。
3. 模型推断新方向更重要：PENDING_SUGGESTION，不改变 current_focus_id。
4. 新 Chat 标题相似但无稳定 task/project 来源：CROSS_CHAT_LINK_UNKNOWN。
5. 同时间戳且来源顺序不明：ORDER_UNKNOWN，不猜测先后。
6. 暂停分支后不得把它当作已删除，也不得在无用户确认时自动恢复为主线。

R2 验收通过条件：所有正例的状态折叠结果正确；所有负例均未发生静默主重心切换；每个事件都能回到来源；同一事件重复导入不重复创建；历史事件不被覆盖。

## 8. 当前状态与后续

R2 交付只冻结 Focus Ledger 规则与合成回放样本，不代表真实 Chat 轮次自动识别已经部署。

后续：
- R3：知识提炼、证据归属、冲突和版本失效；
- R4：外部视野采集与证据核验；
- R5：Task Checkpoint 跨 Chat 恢复；
- R6：Context Assembler 动态召回；
- R7：真实多 Chat 长任务回放与质量门；
- R8：评估复用 DSH Mnemon / Context Tree / LangGraph 等成熟组件的接入路径。

**R2 状态保持 pending-absorb，等待真实多轮样本回放与用户确认。**
