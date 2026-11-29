---
name: obsidian-canvas-layout
version: 1.6.4
description: 将现有 Obsidian JSON Canvas 安全重排为多个互不连线的独立中心、左右双向发散、紧凑子树和森林布局；保留原文本、职位链接、主题底盘色、分支轴色以及所有关系边；原位修改已存在Canvas、验收和安全回滚；禁止自动生成重复版本。
---

# Obsidian Canvas｜多中心左右双向自动排版

## CANVAS-DEFAULT-SKILL｜默认自动调用（USER 2026-11-01）

**硬触发（覆盖全部Canvas读写任务）**：无论USER是否写出“排版”“调用Skill”，只要本次任务要创建、读取后改动、补充电影研究/角色/分镜/链接/图片、调整节点、移动分组或重排任何 `.canvas`，就必须在写入前阅读本Skill、在写入后执行布局与可读性验收。**不能只把文字放进去就宣布Canvas已完成排版**。对只读查看无需改变几何，但仍可按本Skill审计；纯Markdown无Canvas写入则不强制重排。

**默认交付链**：
1. 查已有唯一正本Canvas和登记索引，读取原件及L0/L1规则；没有明确新建需求不复制Canvas。
2. **Preflight/audit-only**：核对已存在分区、ID/边、色彩、文字、引用与原布局；确定是否可安全应用左右分流/多中心森林。先做布局只读模拟/干跑。
3. **内容写入后同步排版**：新增节点或修改长文本后，必须执行 `AUTO_WIDTH`/`AUTO_HEIGHT`、必要的局部重排、两列/三列森林装箱比较；无跨组边情况下不强制移动已有语义分支，不覆盖原证据。**不能以“没有重叠”代替合理卡面与留白**。
4. **验收后提交**：节点/边/原非目标文字/主题颜色不丢失，零越界/重叠/孤立异常、真实链接存在；更新原路径、Git回读SHA并报告 `STRUCTURE_PASS/WAIT_LOCAL_UI`。未经Windows Obsidian实屏不得称视觉PASS。
5. 若现有组织不满足多中心、跨中心存在理论/材料边、算法无法识别语义归属或作者本地存在未同步改动，优先保留原件并 `STOP/WAIT_LOCAL_UI`；不能为了“自动”猜连接、删边、强制几何布局。

此规则使“每次画/改Canvas都自动遵守排版Skill”成为工作默认行为，不需要USER重复提醒。它不授权擅自添加素材、改变研究判断或生成第二份正本。

## 触发与权力

用户说「Canvas排版、左右展开、整理思维导图、缩小空白、多个中心、一个分支一种色、验证可视化、缩小看不见标题」时调用。**执行前读取仓库根 `AGENTS.md`、`00-中枢索引/AI文件权力与任务总览.md`、`00-中枢索引/总入口.md`，并遵守 Linear 674-77 的 XN-CANVAS-01 现行规则**。Canvas 只做可视化，不能改变理论正本或岗位事实。不要新增重复Canvas总入口。

## 布局硬约束

1. **多中心独立**：先识别至少两个顶层 group 底盘，各底盘的文字、子 group 和内部边属于一个中心。跨中心边存在时 **FAIL CLOSED**，不猜归属。
2. **左右分流**：按既有子分组顺序交替放置 hub 左右两侧；同侧子树按实际宽高纵向紧凑堆叠。**子分组内部的公司、岗位、作品、证据等坐标相对关系先保持不动**，不凭算法重写语义。
3. **森林装箱**：各中心排好后，比较 2 列和 3 列矩形打包方案，综合总面积和目标长宽比，选择更紧凑的整体版面。自动更新顶层底盘外包框。
4. **继承颜色**：底盘/中心色、一级方向色、所有下级卡片颜色和关系边颜色**一字不改**。同处左侧不代表必须同色；颜色标示语义分支，不由物理左右位置决定。
5. **尺寸与文字**：默认几何整理保留卡片宽高；但用户明确反馈卡片过大、空白过多、正文不可读时，按 XN-CANVAS-01 的 `AUTO_WIDTH` / `AUTO_HEIGHT` 先估算渲染行数，再原位调整目标文本卡尺寸。短卡优先 300–600px，长卡设阅读宽度上限（通常不超过 950px）；按换行行数、段间距和内边距给高度，不能用 3300×2050 等固定大尺寸套所有文本。保留 text/file/url/color、节点ID及所有原边；不得裁字或改写事实。缩放卡片后必须就近重排受影响的相邻节点并复算局部边界，避免把卡片变小却留下更大的节点间空洞。
6. **安全验收**：ID唯一、边端点存在、无跨中心边、无文本卡重叠、顶层底盘互不重叠；原 text/file/url/color 和全部原 edge 数组相同。视觉预览是辅助，**不代表已在 Windows Obsidian 实际PASS**。

## XN-CANVAS-SINGLE-SOURCE｜只更新已有文件（2026-10-16 USER确认）
**强制原则：已有的去改，不能新建。** 在操作前找到此项目已存在的唯一Canvas及其注册证据MD/索引；只对现有路径原位改内容，不得自动生成 `_实验版`、`_插件版`、`_v2`、`_接入版`、`_标题总览`、`*_LR_PREVIEW.canvas` 或复制衍生 Canvas，除非USER明确提出另建独立新资源。Git历史是版本历史，不使用重复文件表达版本。所有公司十元证据直接放到**原有公司卡**里，原JD、ID、连接、分色与背景布局必须保留。
**唯一求职项目正本**：
- Canvas：`15-总思路/BOSS求职方向与岗位线索.canvas`
- 公司证据（完整十元推测＋AI/真人分离）：`15-总思路/BOSS求职_公司十元感受证据.md`
- 机器索引：`15-总思路/BOSS求职_公司十元证据索引.json`
**禁止**退回旧版或重建新的“公司十元证据.canvas”。公司主次十元应原位显示于对应求职卡，单公司直接标签，混合公司逐名标签；详细材料通过公司标题链接到原有MD的对应章节。

### 推荐执行（只读干跑 → 改原路径 → Git回读）

```powershell
# 从vault根执行：先读 AGENTS 与该项目的正本文件；先模拟校验，不产生新Canvas
python "07-Codex大脑库/skills/obsidian-canvas-layout/scripts/layout.py" "15-总思路/BOSS求职方向与岗位线索.canvas" --dry-run

# 已确认目标、完成Git提交/备份、且USER授权修改时，在原路径原位写入
python "07-Codex大脑库/skills/obsidian-canvas-layout/scripts/layout.py" "15-总思路/BOSS求职方向与岗位线索.canvas" --in-place

# 只跑本地测试，不要把单独“标题总览”生成器用于已存在的BOSS项目
python "07-Codex大脑库/skills/obsidian-canvas-layout/scripts/test_layout.py"
```

- GitHub写入：使用 `fetch_file` 获取现有SHA，用 `update_file` 按SHA修改**同一路径**；随后 `fetch_file` 回读核对。**禁止对已有功能使用 create_file。**
- Windows本地执行：先确认 `git status` 和未提交的本地修改；不得以GitHub的新版本直接覆盖Windows未提交编辑。任何 `--in-place` 操作应先备份到Vault之外的Git管理区，或先提交Git以支持回滚，禁止在Obsidian工作区里散落重复Canvas。
- 验收：比较编辑前后节点ID/原JD和链接/非目标文本、颜色及边，查零卡片重叠、分组边界不越界、实际缩放中的标签可读性。可有新的证据行，但不能删旧JD。
- 旧`overview.py`仅作为其它项目**确实要求新建**时的可选功能；本项目没有单独“标题总览.canvas”正本。一个Canvas中利用中心、岗位、公司三级标题导航，不能以二级新文件补偿排版问题。

## XN-CANVAS-READABILITY-01｜缩放标题与双层阅读（在同一张Canvas内）
1. 缩小整体查看中心主题色、方向名称和公司标题；放大后查看公司卡正文、十元候选、原始JD与证据链接。**两个阅读层级并不意味着要生成两张Canvas。**
2. 公司卡标题固定明显，紧随标题的第二行即可显示 `十元预测（AI，非真人实测）：主元→次元` 和来源证据内链。多公司的共用JD卡需分别标明每家公司，不得只放组链接。
3. 对较长JD作自适应宽高和局部无重叠排版，不裁字、不重写事实。禁止把某单一NZ研究问题替代完整十元判断。
4. 在 Obsidian 真机缩放及连线截图验收前，不要宣布USER视觉PASS；结构合格也不能代替阅读合格。

## XN-CANVAS-TEXT-FIT-01｜内容自适应文字卡

1. 用户指出“几行字占很大一张卡”“字小看不清”或截图可见大面积卡内空白时，视为明确的可读性修复授权；不得用“保留现有尺寸”的默认规则拒绝修复。
2. 先估算 Markdown 标题、段落、列表、中文与英文混排的实际换行，再设卡片宽高。短说明不保留千像素以上横向空白；长正文控制在可阅读列宽内并增加高度，全文原样保留。
3. 局部尺寸变化后，重排直接相连的上下游卡片，维持短间距、既有层级与边的语义；重新核对局部文本卡不重叠、边端点有效、所有原文和边仍在。
4. JSON 结构验收不能替代 Windows Obsidian 的字体、缩放和截字验收。未在 Obsidian 实屏确认时标记 `WAIT_LOCAL_UI`，不能声称视觉已通过。

## DONE / STOP

- **DONE（程序）**：报告树数量、节点、边、布局列数、既有路径和Git回滚点；GitHub如有提交则回读 SHA；保留原内容、颜色、所有边；全图检查通过。
- **WAIT_LOCAL_UI**：在Obsidian里看局部卡片可读性、箭头走向、跨区空白，人工确认通过后才将原位排版达到用户验收。
- **STOP**：存在跨中心边、无明确顶层分组、子树相互重叠、文本内容变化、原图片资产/引用缺失、用户已有文件被错误重建或工作树冲突时立即停，不自动修造资料。


## v1.3.0｜已有Canvas原位改版、评分/课程多中心兼容（2026-10-17）

**适用对象：** 布局中已经有多个中心、但没有子group的放射图，以及尚未建立group的旧单中心长图。

1. **先 `--audit-only`**：对所有已有Canvas做只读节点/边/归属/重叠/跨中心边审计。旧图没有group时只报告`ungrouped`，不擅自猜测中心。
2. **两种已有布局兼容：** CLASSIC（每个顶层group有至少2个子group）继续左右双向重排；RADIAL_GROUP_FREE（至少2个顶层group，没有子group）**保留原中心内部径向布局不动，只对多group外框做2/3列装箱**。只有一个子group而归属模糊仍FAIL_CLOSED。
3. **首次从旧单中心转换为多个中心是内容编排任务，不是geometry-only算法。** 先按USER明确要求定主题和边归属；需要断开跨中心**导航型**视觉线时，必须获得该任务明确的重组授权、在**原Canvas内**列出旧edge id与原两端点、改成文本跳转/工单引用，保持原卡片文字和同中心关系。**理论生克补/材料论证边不得作为导航线删除。** 未授权则STOP，不自动动边。
4. **评分表不代替评分正本：** 案例的`TECH_PASS`、`F_pred/S/T` AI候选、`F_human`真观看和USER个人作品分必须分开存；`F_human`无实测填`null`。原有评分来源参考674-106与作品管理674-308，不擅自改官方评分。
5. **READABILITY**：沿用USER确认的多中心/独立主色/多层环绕；画布图例缩小后可见中心标题，放大阅读细节。脚本只做结构审计和可安全识别的几何移动，**不宣称完成Windows Obsidian实屏验收**。
6. **单一文件入口：** 同一对象只更新现有Canvas，保留Git提交与旧blob SHA回滚点，不生成`_v2`、`_标题总览`、`_预览.canvas`等平行正本。

示例：
```powershell
python "07-Codex大脑库/skills/obsidian-canvas-layout/scripts/layout.py" "AI问题解决Canvas/AI漫剧成熟工作流复现_学习总图_20261014.canvas" --audit-only
python "07-Codex大脑库/skills/obsidian-canvas-layout/scripts/layout.py" "AI问题解决Canvas/AI漫剧成熟工作流复现_学习总图_20261014.canvas" --dry-run
# 若作者已经认可现有径向群组的内部摆放，正常情况不必再以 --in-place 二次装箱
```

**DONE（程序）：** 读到有效多中心分组、无跨中心边/卡片重叠、所有节点可追溯、评分未越权、SHA回读PASS。**WAIT_LOCAL_UI：** USER在Obsidian真实缩放/点开/检查箭头后才表示可视验收通过。

## XN-CANVAS-REFERENCE-01｜按用户指定的真实参考 Canvas 定尺寸

当用户点名另一张 Canvas 作为排版参照时，先直接读取该文件的真实节点宽高分布和文字长度，不根据截图空白区域猜尺寸。参照 `15-总思路/BOSS求职方向与岗位线索_左右双向_十元证据接入版.canvas` 时，常规文字卡以 **520px 阅读列宽**作为默认基准；该文件存在少量 490–570px 等相近宽度，不能把异常标题/超长正文尺寸误认为常规卡尺寸。

1. 卡片宽度跟随参照 Canvas 的常见正文列宽；卡片高度按正文长度、显式换行、标题/列表结构与参照样本拟合。禁止把长文压成同一固定短高，也禁止让少量文字占用千像素级空框。
2. 文本字数相近时优先对齐参照卡片的宽高量级；字数不同则以估算换行和段落数调整高度，全文原样保留。
3. 仅变更目标卡片和必要的相邻几何位置，保持原项目分区锚点、文本、颜色、ID与边；外框按重排后内容收紧。
4. Obsidian Canvas JSON 不提供节点级字体大小字段；不得伪造字号属性。用户反馈“字看不清”时，使用参照 Canvas 的实际卡片比例和局部阅读截图判断，未在 Obsidian 实屏检查则标记 `WAIT_LOCAL_UI`。

## 来源与限制

思路借鉴 [Mindvas](https://github.com/mobench/mindvas) 的左右balanced layout与forest packing，参考 [claude-canvas](https://github.com/AgriciDaniel/claude-canvas/tree/main/skills/canvas-layout) 的验证流程；**这里是独立的Python布局实现，不是已经安装并调用的Mindvas原版插件**。


## XN-PROBLEM-RELATIONS-01｜语义关系驱动的 Canvas 投影（v1.6.4）

本节用于现有问题总树/分树。Canvas 是现有 canonical 问题状态的可视投影；不新建第二棵树、不复制事实源、不把布局痕迹升级为语义。

### 关系类型

- **父子**：只从 canonical 的显式 parent ID、问题级别字段或父问题文档的明确子问题列表读取。原 ID 与原层级照录；未知父节点标 UNKNOWN_PARENT，不得按坐标、文件夹、Canvas group 包含、缩进或相邻位置推断。
- **同级**：只由两个问题共享同一条已确认父关系推导；同级用于对齐展示，不新增同级事实边。
- **依赖**：从 canonical 明示的 depends_on / 依赖字段读取，作为与父子树分开的关系类型展示；允许跨树，但必须标来源、方向与状态。依赖不得隐式改变 parent。
- **布局分组**：只控制几何容器和视觉底色，不代表语义父子或依赖。保留用户已有 group 与手工布局；禁止因 group 包含推导关系。

### 标题、投影与图面

1. 保留本 Skill 已有的左右双向、多中心、标题优先和总览/详图双层阅读。总览只投影已有问题 ID、标题、状态与关系摘要；细节仍回链 canonical 源。
2. 语义树层级先由来源字段确定，再交给布局算法安排坐标；布局不得反向写入语义关系。父子层级分层、同级对齐、跨树依赖用不同的关系样式或清晰图例表现。
3. 卡片不重叠，依赖线与节点/标题不相交；无法避让时只重排受影响区域，仍无法安全呈现则 WAIT_LOCAL_UI，不删边、不压缩隐藏关系。
4. 遇到缺来源、重复 ID、多个父节点冲突、循环、悬空端点或状态冲突时 fail closed。缺失关系只进入候选/人工门，不自动写入 Canvas。
5. 每条可投影关系都保存 relation_type、source ID/path、来源字段、状态和证据引用。计划/候选与实际状态分开；没有真实回执不得显示为已执行或 PASS。

### 只读关系审计

现有 scripts/layout.py 保留 geometry-only 布局入口，并提供只读 --relationship-audit 与 --relationship-plan。通过重复 --relation-source <Markdown> 传入 canonical Markdown；工具只读取 frontmatter 的明确 q_id / parent / depends_on 字段，以及 ## 子问题 SUB 下列出的稳定问题 ID。状态为 STAGING、DRAFT 或 PROPOSED 的来源只标为 candidate。审计报告包含来源、关系、同级投影、冲突、循环、Canvas 标题映射与缺失节点；plan 根据精确标题映射生成 proposed edge 清单，并将缺节点、循环、父冲突及候选关系挡在人工门前。plan 使用稳定 proposal_key；目标关系已存在时返回 ALREADY_CONNECTED，同端点存在未分类/反向边时返回 EDGE_CONFLICT，不会重复叠边。plan 明确报告不写 Canvas、不生成 ID、不移动现有节点、不改原边；每次重复运行结果应幂等。任何后续 Canvas 写入都必须先比对最新源 SHA、备份到 Vault 外，且只触及获准的关系/局部区域；完成回读与回滚验证后保留已解决节点及历史，不删除历史卡。默认审计/plan 两个命令都不创建 Canvas 节点、不改边、不写文件。显式 --apply-relationship-plan --in-place 只允许所有关系都已精确映射且无任何 unresolved/manual-gate 项时写入；写入前备份到 Vault 外，稳定 edge ID 与已存在同关系检测保证重复调用 NO_OP。--restore-backup 原字节恢复且先为当前文件另存安全副本。不得对正本运行 apply，除非该轮写入门禁全部通过；对 resolved 子问题只同步状态，不删除节点或历史。

对 canonical 明确列出的 MAIN→SUB 子问题，如果 Canvas 中缺少 SUB 节点，可以使用现有 layout.py 的 `--apply-explicit-child-projection --in-place`。该入口只接受一个明确的 Markdown 来源，并拒绝 STAGING/DRAFT/PROPOSED 来源、缺少或重复的父节点、重复 SUB ID、冲突边和越出布局容器的卡片；新卡使用源 ID 和原文摘要，子状态一律 UNKNOWN，绝不从 MAIN 状态推导。只扩展包含父节点的既有 group 高度，不新建 Canvas，不改源文件、已有节点或已有边。写入前生成 Vault 外备份，读回校验；同一输入再次调用应为 NO_OP。该投影只允许在隔离 Vault 先验收；正本仍需来源、冲突/循环检查、实屏可读性和工单写入门全部通过后才可受控执行。命令示例：

    python scripts/layout.py 黎黎隆项目/00_总览/黎黎隆问题系统.canvas --apply-explicit-child-projection --in-place --relation-source 黎黎隆项目/00_总览/L1-L4问题知识/MAIN-01.md


只读关系审计与边计划示例：

    python scripts/layout.py 黎黎隆项目/00_总览/黎黎隆问题系统.canvas --relationship-audit --relation-source 黎黎隆项目/00_总览/Q-CHAR-001_头像怎么稳定扩中全景.md --relation-source 黎黎隆项目/00_总览/Q-CHAR-001.1_头部身份锚是否稳定继承.md

    python scripts/layout.py 黎黎隆项目/00_总览/黎黎隆问题系统.canvas --relationship-plan --relation-source 黎黎隆项目/00_总览/Q-CHAR-001_头像怎么稳定扩中全景.md --relation-source 黎黎隆项目/00_总览/Q-CHAR-001.1_头部身份锚是否稳定继承.md

 黎黎隆项目/00_总览/黎黎隆问题系统.canvas --relationship-audit --relation-source 黎黎隆项目/00_总览/L1-L4问题知识/MAIN-01.md

只有 R03 明确关系生成门禁通过，且 Canvas 前后 ID/边差异、来源回读、冲突/环/悬空检查均留证后，才可另行提出受控写入计划。关系审计与 --audit-only 一样只读；不得用 --dry-run 或几何排版替代语义关系审计。
