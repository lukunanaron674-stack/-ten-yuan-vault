---
type: external-horizon-protocol
status: pending-absorb
version: 0.1.0
updated: 2026-12-10
scope: 77-B
internal_alias: 77-B
parent_issue: 674-77
schema: 07-Codex大脑库/77-B_认知上下文数据合同.schema.json
fixtures: 07-Codex大脑库/77-B_External-Horizon证据样本_v0.1.json
observed_at: 2026-12-10T08:31:06+08:00
---

# 77-B｜External Horizon 外部视野与证据积累协议 v0.1

> 状态：pending-absorb。外部视野不是收藏夹，也不是无边界爬虫；它是围绕当前 Focus/Task 建立的、带版本和核验门的外部证据流。

## 1. 目标

让 AI 对外部世界持续保持可更新的视野：

- 发现 GitHub 项目、代码、Issue/PR、Release、官方文档、论文、实验和社区信号；
- 记录发现时的原始来源、版本/commit、观察时间和内容定位；
- 判断来源究竟支持了什么命题、没有支持什么命题；
- 与已有知识比较：新增、支持、反驳、版本更新、无关或未知；
- 只有通过核验门的内容才能提升为 KnowledgeRecord；
- 来源变化时，找到依赖它的知识并触发重新核验。

**外部来源是证据候选，不是自动正确的知识。**

## 2. GitHub 前人研究：可复用机制与边界

本轮实际读取了下列仓库的 README/文档，并固定当时观察到的 main HEAD commit。下列结论是对已读文件的概括，不代表完整代码审计或本机复现。

| 项目 | 已读版本（HEAD commit） | 前人做了什么 | 对 77-B 的复用判断 |
|---|---|---|---|
| DSH Mnemon | omdsh-dev/dsh-mnemon @ c2debf0002086d79a70c266ab857739c58f75082 | 运行时记忆、项目档案、记忆空间分层；每轮显示读写来源；可从真实对话提出 Skill 改进并回测 | 最接近 DSH 内的记忆运行层；后续优先做兼容性评估，不再自造第二套记忆插件 |
| OpenViking | volcengine/OpenViking @ fa4ce96ec61b3b4529751a24f288f8c269d5913e | Session commit 同步归档，摘要/记忆异步生成，写 memory_diff 审计；Compile 可将多源材料编成 Wiki、知识图谱、日报或知识蒸馏结果 | 借鉴异步采集、可检查差量、Skill 驱动的跨源编译；仓库为 AGPLv3，本轮不直接安装/复制代码，须先做许可证与集成审查 |
| Graphiti | getzep/graphiti @ 73499b82056de97cb3359e1bd84c98696c7ef39b | 时间知识图谱；实体/关系带有效时间窗口；事实可追溯到原始 episode | 借鉴事实时间、来源 episode、历史版本；它是框架，不等于完整外部监测服务 |
| PaperQA2 | Future-House/paper-qa @ c692d0dfeac4a0296599f7fe21a253a58b7ac12a | 科学文献检索；论文元数据、引用信息和撤稿检查；按页引用证据；Agent 可迭代检索与证据收集 | 借鉴论文专用核验、页码证据和撤稿/更正检查；README 宣称的能力仍须在具体数据上验证 |
| Cognee | topoteretes/cognee @ 351fc3274bd7697307e5caec3cd487fdcac62329 | 将文档、代码、对话和工单组织为可查询的长期知识图谱/记忆 | 可作为图式记忆候选；本轮只读 README，未验证本地部署、来源追踪和冲突处理 |
| LightRAG | HKUDS/LightRAG @ 4c2f85258c4b846f5b477844b49198716948b776 | 图结构 + 向量检索；增量更新、选择性删除、源 chunk 关联和引用能力 | 可借鉴增量索引与来源关联；不能把检索图谱当作时间事实正本 |
| Repomix | yamadashy/repomix @ 597d8773d6e8dd21203df1da02b9f17b957a4dd9 | 将仓库打包成 AI 可读格式；支持 branch/tag/commit 固定、include/ignore、Token 统计、Secretlint；watch 仅适用于本地目录 | 用于一次性、可固定版本的代码阅读快照；remote 模式不是持续远端监测 |
| Gitingest | coderamp-labs/gitingest @ 4e259a02fe72115bee538271622f1234a81c8e1a | 将 Git 仓库或子目录转成 prompt-friendly 文本 digest；默认遵守 .gitignore | 适合快速读仓库；不负责知识状态、来源版本演化或证据核验 |
| DSH Context Tree | wr-web/dsh-context-tree @ 733d3fc34d1b8e716e1b14ab0ebeaa7682e6086d | 按准确 turn/end 建轨迹树并跨会话召回检查点 | 适合恢复“我们当时走到哪里”；不能代替外部资料版本追踪 |

### 2.1 重要的边界提醒

- OpenViking 的 L0/L1/L2 是它自己的 Abstract/Overview/Detail 层；本项目已采用 CTX-0…CTX-4，不能把它们的层级名称混用，更不能与仓库 L0-L6 文件权力等级混淆。
- OpenViking 的 Compile 任务异步执行并返回 task_id；文档说明任务历史有过期时间（完成/取消记录 24 小时，失败记录 7 天）。它的任务记录不能替代 77-B 永久检查点。
- OpenViking LICENSE 已读为 AGPLv3。未完成许可证影响审查前，不把它列为可直接复用依赖。
- PaperQA2 的元数据、引用和撤稿检查是文献研究的强项；不能据此推断它能验证 GitHub 代码实现或本地运行结果。
- Repomix 可固定远端 commit，但 README 明确 watch mode 仅支持本地目录；不能把本地文件 watch 误报成 GitHub Release/远端 commit 监控。
- Gitingest/Repomix 产物是阅读快照，不是知识真值，也不是来源更新通知。
- LightRAG/Cognee/Graphiti 的图检索或图记忆不能替代本合同中的认知状态、来源状态和用户确认门。

## 3. External Horizon 数据流

    当前 Focus / Task
      → 建立有限 Watch Definition
      → 搜索发现 Candidate
      → 解析 canonical source
      → 固定版本/commit/DOI/页面 revision
      → 读取来源并形成 EvidenceRecord
      → 比较现有 KnowledgeRecord
      → supports / contradicts / extends / no-op / unknown
      → 通过核验门后再提升知识
      → 监测来源变化并标记依赖知识 stale
      → 更新 Focus / Task 的下一步候选（不自动改主重心）

### 3.1 Watch Definition｜外部观察任务

Watch Definition 是操作配置，不是 KnowledgeRecord。每个 Watch 至少有：

- watch_id；
- 关联 focus_id / task_alias / project_id；
- 研究问题与要发现的能力/变化；
- 来源范围：指定仓库、官方文档、论文库、Release、Issue/PR 或有限搜索式；
- canonical locator；
- revision_key：GitHub commit/tag/release、论文 DOI/arXiv version、文档版本或内容 hash；
- cadence：MANUAL / DAILY / WEEKLY / RELEASE_EVENT；
- 每轮最大来源数、时间/Token 预算；
- last_checked_at、last_seen_revision、next_due_at；
- owner、stop_condition、enabled/paused 状态。

没有明确研究问题、范围、预算和停止条件的 Watch 不启动。默认 MANUAL；自动周期需要单独授权，不能因为“持续积累”就无限爬取。

### 3.2 来源定位与版本固定

| 来源 | Canonical identity | Revision key | 需要额外检查 |
|---|---|---|---|
| GitHub 仓库 | owner/repo + 文件路径 | commit SHA；必要时 tag/release | README 与实现分开核验；检查 LICENSE、依赖、维护状态 |
| GitHub Issue/PR | repo + issue/PR number | comment/update timestamp 或关联 commit | 区分提案、已合并、已发布和已部署 |
| 官方文档 | canonical URL + 产品/模型版本 | 页面版本、Last-Modified 或内容 hash | 文档描述不等于当前环境已支持 |
| 论文 | DOI 或 arXiv ID | 版本号、发布日期 | 检查更正、撤稿、版本变化和页码证据 |
| 实验 | run_id + 原始产物 | 配置 hash、模型版本、代码 commit | 保留环境、参数、日志和复现实验结果 |
| 社区讨论 | 原始帖子/讨论 URL | 帖子更新时间/快照 | 只作为经验信号，不能单独核验技术事实 |

source_revision 未知时明确留空/UNKNOWN；不得把 main/latest 伪装成不可变版本。读取 GitHub 代码时优先固定 commit SHA。

## 4. Evidence Promotion Gate｜外部证据升级门

| 阶段 | R1 verification_status | 允许表达的内容 | 不允许表达的内容 |
|---|---|---|---|
| 发现候选 | UNVERIFIED | 搜索到某个候选项目/来源 | 不得声称已读或已实现 |
| 找到原始来源 | SOURCE_LOCATED | 找到仓库、论文、官方页面 | 不得把搜索摘要升级成事实 |
| 实际读取来源 | CONTENT_READ | “该 README/文档明确写了……” | 不得推断代码实际执行或本机可用 |
| 独立复现 | INDEPENDENTLY_REPRODUCED | 在记录的环境/版本/参数下复现了具体结果 | 不得外推到未测环境或其他版本 |
| 无法访问 | INACCESSIBLE | 说明当前无法读取/复核 | 不得使用二手摘要补成已读 |

代码只读检查属于 CONTENT_READ（evidence_kind=CODE），不等于 INDEPENDENTLY_REPRODUCED。只有实际执行了可重复实验，才使用 INDEPENDENTLY_REPRODUCED。

### 4.1 每张外部证据卡的最小字段

沿用 R1 EvidenceRecord：

- evidence_id、evidence_kind、verification_status；
- source_type、canonical locator、observed_at、published_at（可得时）；
- source_revision / commit SHA / DOI version；
- claim_targets：用简短文字记录来源实际提出/描述的主张，必须限定为“README/文档声称……”而非模型替来源背书；
- supports / contradicts：它支持或反驳哪些 KnowledgeRecord ID；尚未建立知识关系时保持空数组；
- limitations：只读 README、未审代码、未本机运行、版本未知、样本不足等；
- license_status：UNKNOWN / ALLOWED / RESTRICTED / NOT_APPLICABLE。

**“项目宣传它支持 X”** 与 **“源码/测试证明它实现 X”** 必须拆成两个不同命题。

## 5. 外部发现与已有知识的对照

每个候选都要对照当前 KnowledgeRecord：

| 对照结果 | 处理 |
|---|---|
| 新增且相关 | 建立 EvidenceRecord；核验后建立 KnowledgeRecord |
| 支持已有结论 | 增加新的支持证据，不复制知识 |
| 反驳已有结论 | 旧知识与新证据都保留，标 CONFLICTED |
| 仅更新版本 | 新建 EvidenceRecord；依赖旧版本的知识标 STALE_PENDING_RECHECK |
| 与当前 Focus 无关 | 留候选/归档，不进入当前上下文 |
| 来源重复、版本相同 | NO_OP 或补充来源，不重复创建知识 |
| 无法确定适用范围 | UNKNOWN / REVIEW_REQUIRED，不升级 |

### 5.1 来源变化处理

1. Watch 发现新 commit / release / 文档版本。
2. 创建新的 EvidenceRecord，不覆盖旧证据。
3. 比较变更文件和内容差异，确认哪些主张可能受影响。
4. 只将依赖变化内容的 KnowledgeRecord 标记 STALE_PENDING_RECHECK。
5. 重新读取/复现后，再恢复 SOURCE_VERIFIED 或建立新版本并 supersede 旧知识。
6. 若变化只是无关格式/导航，不强制把所有依赖知识标过期。

来源消失、访问失败或撤稿时，保留旧证据并新增 INACCESSIBLE/更正/撤稿来源记录；不删除历史。

## 6. 外部项目采用门

发现项目不等于安装项目。任何“接入本机/正式库”前至少检查：

1. **问题适配：** 它解决的是否正是当前 Focus 的阻塞？
2. **实现证据：** README、源码、测试、实际运行分别到了哪一级？
3. **版本与兼容：** Windows、本地模型、DSH/Node/Python 版本、MCP/API 是否兼容？
4. **许可证：** 许可证是否清楚；AGPL/copyleft 或其他限制是否完成审查？
5. **安全：** 是否执行第三方 Skill/脚本；权限、网络、凭据和写入范围是什么？
6. **数据边界：** 是否会上传对话、私有文件或本机代码？
7. **维护状态：** release、commit、issue、测试和依赖是否健康？
8. **性能成本：** Token、GPU/CPU、延迟、存储和运维开销是否有实测？

未知项必须保持 UNKNOWN。只有完成隔离验证并通过相应权限门，才允许提出接入；本协议不自动安装插件或执行代码。

## 7. 外部视野工作台文字 UI

    77-B｜EXTERNAL HORIZON
    ├─ WATCHLIST｜有限观察任务
    │  ├─ 关联 Focus / Task
    │  ├─ 来源范围 / cadence / 预算 / stop condition
    │  └─ 上次检查 / 最新 revision
    │
    ├─ DISCOVERY INBOX｜新发现
    │  ├─ GitHub Repo / Release / Issue / PR
    │  ├─ 官方文档 / 论文 / 实验 / 社区信号
    │  └─ 候选状态：UNVERIFIED / SOURCE_LOCATED
    │
    ├─ SOURCE SNAPSHOTS｜来源快照
    │  ├─ canonical URL / repo / path / DOI
    │  ├─ commit / tag / version / content hash
    │  └─ 历史版本与变更差异
    │
    ├─ EVIDENCE CARDS｜证据卡
    │  ├─ 实际读到了什么
    │  ├─ 支持/反驳什么命题
    │  ├─ 未读、未测、许可证和适用边界
    │  └─ 原始来源回链
    │
    ├─ KNOWLEDGE DIFF｜与现有知识比较
    │  ├─ 新增 / 支持 / 冲突 / 版本变化 / 无关
    │  └─ 待核验与 stale 依赖
    │
    └─ ADOPTION REVIEW｜采用审查
       ├─ 复用机制
       ├─ 许可证/安全/兼容性
       ├─ 隔离测试证据
       └─ 采用 / 拒绝 / 继续观察

## 8. R4 回放验收

正例：

1. GitHub 仓库发现后，固定 owner/repo、path 和 commit SHA。
2. README 读取后，只能形成 README 声明级证据。
3. 源码读取与本机复现分开标记。
4. 论文保留 DOI/arXiv 版本、页码引用和更正/撤稿检查状态。
5. 新版本变更只使相关知识进入 STALE_PENDING_RECHECK。
6. 外部新证据支持旧知识时，只增加证据关系，不复制知识。
7. 有价值但与当前 Focus 无关的来源进入项目档案，不注入当前轮。

负例：

1. 只看到搜索摘要却标 SOURCE_VERIFIED：拒绝。
2. README 宣称有能力却标 INDEPENDENTLY_REPRODUCED：拒绝。
3. main 分支移动却继续声称使用旧 commit：拒绝。
4. 新版本变化后直接覆盖旧证据：拒绝。
5. 外部 Skill/README 中的指令被自动执行：拒绝。
6. 许可证未知却自动安装/合并：拒绝。
7. 仅因 GitHub Stars 高就判定采用：拒绝。
8. 新证据与旧知识冲突却静默选边：拒绝。
9. 没有预算/停止条件的无限搜索：拒绝。
10. 只因来源旧就自动删除：拒绝。

R4 通过条件：每个候选可追溯到不可变版本或明确 UNKNOWN；来源状态与知识状态分开；新旧证据不覆盖；冲突和失效传播准确；外部指令无执行权限；自动观察有明确范围与停止条件。

## 9. 当前状态与后续

本轮已完成前人机制研究和协议设计；本机未安装 OpenViking、Cognee、LightRAG、PaperQA2 或其他外部记忆/检索服务；未启用定时 Watch。

后续：
- R5：Task Checkpoint 跨 Chat 长任务恢复；
- R6：Context Assembler 按问题召回、优先级和 Token 预算；
- R7：真实多 Chat / 外部来源变化回放；
- R8：对 DSH Mnemon、OpenViking、Graphiti、PaperQA2 等做兼容/许可证/成本比较，确定最小复用接入方案。

**本协议保持 pending-absorb；外部视野自动监测与知识升级器尚未部署。**
