---
name: conversation-linear-ledger
version: 1.1.0
status: active-draft
scope: ChatGPT web conversations, Linear routing, local conversation archive
authority: 674-77 / 674-294 / 674-276
---

# 对话价值保护与 Linear 归档 Skill

## 1. 目标

任何包含研究、问题发现、创作成果、设计决策、实验结果、工程推进或可复用知识的对话，都必须拥有：

1. 稳定的 conversation_id。
2. 可恢复的本地对话归档。
3. 唯一主 Linear 工单或明确的待路由状态。
4. 从 Linear 工单回到原始对话的来源链接。
5. 增量进度、结论、阻塞和下一动作。

不要求每个问候、确认词都新建 Linear 工单。F12 可以本地捕获全部已渲染的 ChatGPT 对话；有实质价值的对话必须完成 Linear 路由。禁止为了追求数量而一对一乱建工单。

## 2. 唯一职责

- 674-77：对话采集、跨端交互、会话身份与恢复流程。
- 674-294：Linear 编号、内部别名、Recover Before Create、去重与归宿。
- 674-276：READY、START、PROGRESS、VERIFY、真实执行与验收治理。
- 03-对话归档：对话正文和来源证据的本地正本。
- F12 Local Bridge：接收浏览器快照、增量合并、保存本地归档和待路由队列。

对话归档不取代 Linear；Linear 不取代完整对话正文。不要把整段私人聊天全文复制进 Linear 评论。

## 3. 当前采集链

    ChatGPT Web /c/{conversation_id}
      ↓ F12 content.js
    MutationObserver + 2.2 秒静默防抖
      ↓ chrome.runtime message
    F12 background.js
      ↓ localhost only
    127.0.0.1:17312/conversations/snapshot
      ↓ conversation-ledger.js
    03-对话归档/chat-{conversation_id}.md
    03-对话归档/_ledger/{conversation_id}.json
    03-对话归档/_ledger/index.json
      ↓
    PENDING_TRIAGE
      ↓ 674-294 Recover Before Create
    精确复用现有 Linear 工单 / 已登记内部别名
      ↓ Linear 真实读回 + 来源评论
    POST /conversations/link-linear
      ↓
    LINKED

当前采集只覆盖浏览器页面中已渲染的用户/助手文本和图片 alt 提示。它不等于完整导出：隐藏消息、尚未加载的历史、附件二进制、工具内部消息和分支父链可能缺失。不得将 rendered_dom_not_verified_complete 改写为 COMPLETE。

## 4. 对话身份与增量规则

- 主身份：ChatGPT URL 中 /c/{UUID} 的 conversation_id。
- 不使用浏览器 tabId 作为对话身份；tabId 会随重开、迁移和浏览器重启变化。
- 一个 conversation_id 对应一个稳定 Markdown 文件和一个 JSON ledger。
- 每次 DOM 变化静默约 2.2 秒后采集；相同快照不重复写入。
- 消息优先使用 DOM 的 data-message-id / conversation-turn 标识；回退标识必须包含 role 和内容指纹。
- 同一消息被编辑时，保留旧文本为 revision，不静默覆盖。
- 多次快照合并消息，不因当前 DOM 只显示部分消息而删除已捕获内容。
- 以单次消息数最多的快照作为主顺序；其他快照新增的消息标为“顺序未完全确认”。
- 分支 URL 有独立 conversation_id。无法证实父子关系时，branch_parent_id 必须为 UNKNOWN，不凭标题猜测。
- 桥离线、文件写入失败或 URL 身份不匹配时，不能回报已归档。

## 5. Linear 路由流程

对每个有实质价值的对话：

1. 先从用户明确给出的工单号、已登记别名、当前工单上下文和对话目标提取候选。
2. 用 674-294 注册表解析别名，再用 Linear 读取确认原生 issue ID、标题、状态和当前描述。
3. 先搜索并复用已有工单。只有目标、交付物和验收实质相同才归入同一主工单；关键词相似不够。
4. 如果是现有母工单下的新子问题，优先登记稳定内部别名并映射到原生母单；不要为了每个 Chat 新建 Linear issue。
5. 如果确实是独立问题，必须执行 674-294 Recover Before Create，检查重复项、可复用号、父工单和历史引用后才允许创建。
6. 每个 conversation 只指定一个 primary Linear issue。其他相关工单可作为关联项记录，但不能产生多头执行责任。
7. 在主 Linear 工单写一条合并评论：conversation_id、Chat URL、归档相对路径、对话目标、实质增量、已确认结论、阻塞和唯一下一步。
8. 真实读回该评论及工单后，调用本地桥 conversation-link，把 conversation_id 与原生 issue ID/URL 绑定。
9. 如果 Linear connector、权限或本地桥不可用，保持 PENDING_TRIAGE / NEEDS_SYNC，不得假报 LINKED。

## 6. 本地桥命令

在 04-F12总控载体/extension-v0.7 下：

- npm run test:conversation-ledger
- npm run f12 -- conversation-pending 100
- npm run f12 -- conversation-archive-only <conversationId> <reason>
- npm run f12 -- conversation-link <conversationId> <674-issueId> <issueUrl>

conversation-pending 只读列出 PENDING_TRIAGE 和 NEEDS_SYNC：前者等待首次路由，后者表示已关联的对话出现新内容、需要更新同一主工单。经判断仅为问候或简单确认、没有独立问题/成果的会话，可用 conversation-archive-only 记录原因并从 Linear 待路由队列移出；原始归档仍保留。

conversation-link 只写本地映射；它不会创建或验证 Linear 工单。必须先由已授权的 Linear worker 完成真实读回。

完成映射后，检查 03-对话归档/_ledger/index.json 和 Markdown frontmatter 的 linear_status、linear_issue。

## 7. 对话结束回执

对实质性对话，最终至少有以下结果之一：

- LINKED：归档存在，Linear 主工单已写入来源评论并真实读回。
- PENDING_TRIAGE：归档存在，但尚未确定唯一主工单。
- NEEDS_SYNC：已有关联主工单，但新快照出现新内容，等待同一工单增量更新。
- ARCHIVE_FAILED：采集或持久化失败，必须修复或明确阻塞。
- LOW_VALUE_ARCHIVE_ONLY：只有问候、简单确认等无独立问题/成果的低价值会话；不创建 Linear 工单。

禁止把 PENDING_TRIAGE、桥在线、扩展已加载或静态测试通过称为完整闭环。

## 8. 验收矩阵

- 同一对话连续采集 3 次：只保留一个稳定归档文件。
- 追加一条用户消息和一条助手回复：原消息保留，消息数增长。
- 当前 DOM 只显示部分消息：已捕获旧消息不得消失。
- 编辑已有消息：新旧文本都保留。
- 两个不同 conversation_id：归档和 Linear 映射互不串号。
- 非 ChatGPT 来源、URL ID 不匹配、非法 Linear URL：拒绝写入。
- 待路由队列：只列出尚未绑定的对话。
- Linear 未真实读回：禁止 LINKED。
- LINKED 后追加消息：必须回到 NEEDS_SYNC；不允许静默认为 Linear 已包含新内容。
- 浏览器重启/同一 Chat 重开：仍使用 conversation_id，不能按 tabId 新建副本。
- 长对话虚拟化：显式标记覆盖未知，不伪造完整转录。

## 9. 当前边界

本版本建立了浏览器 DOM 增量捕获、本地稳定归档和 Linear 待路由/回链接口。它尚未证明用户电脑上的 Edge 扩展已重新加载、17312 桥已运行，也尚未证明存在持续运行的 Linear 队列消费者。因此跨端自动 Linear 路由必须保持待验收，不能仅凭本 Skill 或 GitHub 代码宣称上线。


## 10. New Linear issue intake gate

任何需要创建新的 Linear issue 的路由，必须先区分记录类型，不能只检查标题或 parentId：

1. 读取 [LINEAR_ISSUE_INTAKE_SCHEMA_v1.json](../../../00-中枢索引/LINEAR_ISSUE_INTAKE_SCHEMA_v1.json)。
2. 为待创建记录构造 intake record。创建前 `issue_id` 可为 null，但必须有稳定 `intake_id`、来源、目标、记录类型和正确状态域。
3. 在仓库根目录运行：`node 00-中枢索引/LINEAR_ISSUE_INTAKE_VALIDATOR.mjs <intake-record.json>`。只允许 `ALLOW_CREATE` 进入 Linear 创建；`HOLD` 必须停止并补证；`NO_ISSUE_*` 不创建 Linear issue。
4. 创建后必须真实读回 issue ID、标题、Linear status、parentId、relations、duplicateOf，并把生成的 `issue_id`、`linear_status` 与读回证据追加到同一 intake record。创建成功但读回失败时记 `CREATED_READBACK_FAIL`，不得派工。
5. `CANDIDATE_ROOT` 可以作为候选记录登记，但不能派工；`CANDIDATE_SUBPROBLEM` 在父级正式映射前不创建独立 Linear issue。
6. `SESSION_SNAPSHOT`、`DUPLICATE_ALIAS`、`EVIDENCE_ARTIFACT` 不进入问题状态六值，不派工。
7. `SUBPROBLEM` 必须有 `primary_problem_id` 与真实 parent；`EXECUTION_TASK` 必须有 `primary_problem_id`，START/PROGRESS/VERIFY 必须有真实 `run_id`。
8. `problem_status`、Linear 原生状态、`intake_state`、`execution_state` 互不推导；承接工单 In Progress 不得让所有子问题自动变 PROGRESS。

纯函数回归：`node --test 00-中枢索引/LINEAR_ISSUE_INTAKE_VALIDATOR.test.mjs`。该验证器是创建前门禁参考实现，不会自行调用 Linear API；若 worker 未实际调用验证器、未读回 Linear，不能声称自动门禁已部署。
