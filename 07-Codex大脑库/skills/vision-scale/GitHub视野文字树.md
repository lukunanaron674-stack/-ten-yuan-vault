# GitHub视野文字树｜148应用

快照仓库：lukunanaron674-stack/-ten-yuan-vault；基准提交 [6daab1175d7a72b7a6cc28c675b816040c5f3dda](https://github.com/lukunanaron674-stack/-ten-yuan-vault/commit/6daab1175d7a72b7a6cc28c675b816040c5f3dda)。真实 Git Trees recursive=1，truncated=false；tree SHA `5d48d96f0e84365507308d6f14b24120427c3163`。8,851个跟踪节点（1,023目录、7,828文件、0子模块），最深L8。索引按此完整提交快照固定；不含未跟踪本地文件、其他分支、子模块内部。索引为派生结构，不改仓库原始目录/语义/文件权力。

## 内部视野

每个 repo@commit:path 都可作为V0。L是实际路径深度，V+1是直接母目录/仓库，V−1是直接子目录/文件，同父同层是横向；不同项目或文件权力等级不由路径推断。外部依赖、Markdown链接、工单关联另记，不伪造父子。查询时优先刷新目标提交，离线索引保留固定快照。根目录全量目录列表（根层文件仍在机器索引）：

```text
lukunanaron674-stack/-ten-yuan-vault [L0]
├─ _附件池 [L1]
├─ _收件箱 [L1]
├─ _bridge [L1]
├─ .agents [L1]
├─ .claudian [L1]
├─ .github [L1]
├─ .obsidian [L1]
├─ .trae [L1]
├─ .trash [L1]
├─ .workbuddy [L1]
├─ 00-中枢索引 [L1]
├─ 01_青山 [L1]
├─ 01-十元系统 [L1]
├─ 013_AI用素材库 [L1]
├─ 02_给我用的知识凝结库 [L1]
├─ 02_跑团战役 [L1]
├─ 02-五大主题 [L1]
├─ 03-对话归档 [L1]
├─ 04-F12总控载体 [L1]
├─ 05-银矿库 [L1]
├─ 06-可视化库 [L1]
├─ 07-Codex大脑库 [L1]
├─ 08-生克补动态链研究 [L1]
├─ 08-微信收集 [L1]
├─ 09_给674（我）用的库 [L1]
├─ 09-给674（我）用的库 [L1]
├─ 10-创作 [L1]
├─ 11-十元组合规律研究 [L1]
├─ 12_归档包 [L1]
├─ 12-十元趋势规律研究 [L1]
├─ 14-角色库 [L1]
├─ 15-总思路 [L1]
├─ 16 素材 [L1]
├─ 二手书店的时间信封 [L1]
├─ 方 [L1]
├─ 黎黎隆项目 [L1]
├─ 青山库_十元版 [L1]
├─ 游戏项目 [L1]
├─ AI_KNOWLEDGE [L1]
├─ AI多机器人聊天 [L1]
├─ AI问题解决Canvas [L1]
├─ Clippings [L1]
├─ docs [L1]
├─ Excalidraw [L1]
├─ H3_外部成熟流程复现 [L1]
├─ scripts [L1]
├─ site [L1]
├─ tests [L1]
└─ tools [L1]
```

## 实际样例：148技能目录

V0=07-Codex大脑库/skills/vision-scale；V+1=07-Codex大脑库/skills；V−1=7项；V0横向同父=17项。实际文字树：
```text
vision-scale [L3 · 目录]
├─ GitHub视野文字树.md [L4 · blob]
├─ GitHub视野索引.json [L4 · blob]
├─ 工单总文字树.md [L4 · blob]
├─ 工单视野索引.json [L4 · blob]
├─ 通用视野系统.canvas [L4 · blob]
├─ 验证记录.md [L4 · blob]
├─ SKILL.md [L4 · blob]
├─ github-vision.mjs [L4 · blob]
├─ issue-vision.mjs [L4 · blob]
├─ vision-focus.mjs [L4 · blob]
└─ vision-scale.mjs [L4 · blob]
```

## 外部GitHub探索主次样例（目标：本轮GitHub结构视野）

V-1按机制分组；I分数为相对于当前目标的试行AI估值，不是源码质量/客观排名。公开来源已读取，未安装或移植代码。
- 主｜git-tree｜I=95｜Git Trees可读递归结构并标识truncated；必须锁定提交和检查截断。｜https://docs.github.com/en/rest/git/trees
- 次｜g6-render｜I=35｜G6注册了节点/组合展开折叠及缩放行为；不等于认知排序。｜https://github.com/antvis/G6/blob/v5/packages/g6/src/registry/build-in.ts
- 待核｜unknown-candidate｜I=0–100｜未核实

GitHub外部研究：V0同类仓库，V+1较广方法/生态候选，V−1具体源码模块、实现机制和验证；同一个V可主次并列。不能以stars、目录数量、项目名字或license替代有效性。必须读取实际README/源码/测试、license及与目标的差距；外部源不足标待核。不同frame不可混排。主次由既有I分级，不修改原生优先级。主项≥60（80+核心），次项20–59，外围0–19；未知给范围，跨阈值或缺来源为待核。用户明确指定焦点优先研究但不伪造I。

## 验收
本轮16/16真实JS断言：完整树未截断且路径唯一；真实路径逐条匹配；父目录/深度正确；V0原点；V+1实际母目录；V-1真实直接目录项；V0同级不是父子；根的V+1不伪造；叶节点无虚构子层；预算限制；主次外围分离；无来源保持待核；不混V层；部分证据给区间；排序不修改输入；未知原点拒绝。机器索引包含完整快照，每个节点可直接查询，静态文字树按需展开；CLI和通用主次函数源码已交付，本地Windows宿主未加载验收。快照固定于基准提交，后续新增交付文件不计入基准节点数。回读验证见148工单。



## STORAGE-VISION-01｜674-27 接入状态

本机 Storage Vision 以 SQLite 建立只读物理/逻辑存储视野；GitHub 视野按 `repo@ref:path` 浏览固定远端 tree，并与本机占用分开。远端快照固定于 `main@6daab1175d7a72b7a6cc28c675b816040c5f3dda`（tree `5d48d96f0e84365507308d6f14b24120427c3163`，8,851条，未截断）。R01已完成C:只读盘点并记录已知缺口；R02/R06/R08已有验收回执，R03/R04/R05/R07/R09仍有未关闭边界。本机克隆路径、索引计数和缺口路径不放入共享索引；4080/3070同步由674-315/674-309管理。


## 黎黎隆生产恢复｜V0/V±1多对象样本（Linear当轮回读｜2026-12-03）

Frame: `production:lililong:recovery`。V0=黎黎隆生产恢复交付结果；V+1=自动化生产系统/跨项目复用；V−1为五条并列生产流。箭头是生产流或协作，不等于Linear父子/blocks关系。

```text
V+1 自动化生产系统 / 跨项目复用 [观察框]
└─ V0 黎黎隆生产恢复 [结果，不是工单]
   ├─ V−1 知识代理：674-3 Backlog ⇄ 674-298 In Progress
   ├─ V−1 静态视觉：674-282 In Progress → 674-124 In Progress → 674-293 In Progress
   ├─ V−1 A/B/C调度：674-116 In Progress → 674-296 Todo；674-29 Duplicate→116
   ├─ V−1 导演与H3：674-355 Backlog ⇄ 674-341 In Progress ⇄ 674-216 In Progress
   └─ V−1 视频事实：674-289 In Progress ⇄ 674-76 In Progress
```

关系语义：生产箭头来自各工单当前职责正文；真实Linear parent/relatedTo/duplicateOf需按工单原件读取，不能由该树推算。样本当轮逐单读取状态、正文和relations；本地宿主/目标Canvas仍WAIT。3为旧代理收口来源，29已Duplicate至116，均不恢复为活动工单。静态素材闭环需保留293来源/SHA/review_scope与173最终用户审核；技术出片不等于USER PASS。H3渲染按341/216实际run复用并交289记录，76保留作品结果主责。

R1旧资料核对→R2单角色闭环→R3有限增量循环→R4扩量：298只做H06/N14/H02最小样本并逐个回读293事实；当前无新USER PASS可升级Canon；116按真实增量处理且每轮有限；341 runtime/adapter、READY输入与视频归档未满足时不扩GPU。主次为本轮职责路由；I v0.1四维分值未齐，故不伪造数值或Linear priority。

差异矩阵与来源链接见总轮次本机回执 `outputs/148-lili-production-recovery-view-20261203.md`（SHA-256 `134E4151D707FF0E519DF634C3293784F576779A4B54F69E602799F61EAFAA71`）。本样本不更改Linear父级、不生成资产、不声称Canvas/宿主或生产闭环通过。
