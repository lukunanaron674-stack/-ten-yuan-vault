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


## 674-27｜GitHub 仓库专项 R1–R6｜2026-12-12

基准 7bdfd8888e6a7facb139d55d2d8dfda63eb7c23c；tree df43e87a68c8fc2eba1478c23a9a1f2c2521f20a；8927节点 / 1026目录 / 7901文件；未截断；最大L8。
与前机器索引 6daab1175d7a72b7a6cc28c675b816040c5f3dda 对照：新增路径 76，消失路径 0；仅路径差，不推断移动或语义删除。全仓逻辑文件字节 231890585（非本地占用）。

- R1：同源机器索引原位刷新，11/11 结构断言通过。
- R2：新增独立展示产物 [GitHub仓库交互目录.html](./GitHub仓库交互目录.html)，从同一固定快照衍生，四层折叠/上钻/同层/搜索/固定版本跳转。DOM 实屏未验证，不报交互验收通过。
- R3：用途仅对已知路由作提示，未知保持待核；文件数量/逻辑字节为聚合量，不等于理论W或磁盘占用。
- R4：148组同blob、527个路径、379个冗余路径候选，重复逻辑字节31966100；真实引用、权力、独有证据与历史角色未审，删除0、移动0。
- R5：相似名09两库、青山相关库及根层重复图片先只读审计：引用解析→现行身份→替代→差量预览→授权→回读；目录命名不能直接证明废弃。没有完整反向链接覆盖时禁止删除。
- R6：小奶沿27/276现有入口维护：每次以main SHA取完整树；未变化不重写；截断失败关闭；忽略自身派生输出的内容变化触发循环，但保留其真实路径；同源生成索引、目录与证据；非强制CAS更新；提交后逐字回读，失败不标DONE。本机同步、调度、Canvas挂接待现有宿主验收，不新建调度器。

前人：Git Trees https://docs.github.com/en/rest/git/trees；Markmap https://github.com/markmap/markmap（折叠交互参考，未安装）；jdupes https://github.com/gspu/jdupes（内容重复分组，Git已有blob身份，不另扫本地）。


## 674-27｜R7–R12 治理增量｜2026-12-12

基准 main 2574ee3393a04afb059a70339a0de12f749e50ac；现有148组相同blob复核未漂移。R7 全组分类：Canvas 64/146路径/82额外；JSON 28组；MD 27组；PNG 11组；TXT 10组；其他8组。风险分层：{"REFERENCED":11,"UNREVIEWED":109,"HISTORY_CANDIDATE":27,"RUN_RECORD":1}。历史/运行记录仅为路径形态候选，不是删除判断。

R8 目录身份实读：09_单份历史镜像早由[原决议](../../../09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/QS_F_路径去重决议_20261114.md)保留，09-为主库；01_青山是原始关系设定源；青山库_十元版是独立衍生插件/API/运行器；02_跑团战役是运行数据。保留职责分离，不合并。

R9 真实引用：实读 `10-创作/二手书店的时间信封/信封发散树.canvas`（blob e7770656b19893f26547d5df557f6ea8d99ee17c，119节点51边），11组22个图片路径均被引用，合计23个文件节点。直接删除任一路径会破坏已知引用。HTML重复组已加入每组blob、实际引用计数及筛选。全仓其他入边未核验，不得把未见引用当零引用。

R10 现有`check_links.js`仅MD basename→单路径，覆盖不了Canvas file、歧义同名、相对路径或运行时引用；复用Obsidian官方 `MetadataCache.getFirstLinkpathDest(linkpath,sourcePath)` / resolvedLinks 方向，实际解析须在本机Obsidian和完整固定快照做，不能借GitHub搜索无命中判无引用。源：https://github.com/obsidianmd/obsidian-api/blob/master/obsidian.d.ts 。

R11：真实远端HTML脚本在受控模拟DOM执行，15/15断言通过（根、聚焦、上钻、同层、全仓搜索、分页、148全组、真实引用筛选、23节点、返回、层级预算、分类分账、稳定分支色、用途范围）。不等于真实浏览器/Windows视觉验收。初次测试一层误把全部子项当可见数，已修正断言考虑180项分页预算，并检查真实显示深度。R12：更新原HTML与本记录，不改业务Canvas、不删/移/合并任何路径，不接C盘或新建调度。真实全库反向引用/本机浏览器仍待执行；没有可安全删除的已验收路径。


## 674-27｜R17–R19 全仓真实静态审计与可重复投影｜2026-12-12

真实CI [48915440582](https://github.com/lukunanaron674-stack/-ten-yuan-vault/actions/runs/48915440582) 成功；实际下载ZIP并解析 JSON（artifact 16590876432，sha256 1dec548749ad41b8c6a661a451d2c64ebfcfb3f135dbde0df92d4e34597d6bd1）。审计基准 ca7a11d1c5ee1da460239f0abb0ce62d38efde93，7904跟踪文件、7521独立blob实读、7814文本路径、86非UTF8/二进制、4派生排除、Canvas解析错误0。148组527路径：68精确Canvas引用（214条记录）、406可能文本提及、53无静态命中不安全；按组51有精确引用、80只有可能提及、17无静态命中。现有HTML已原位更新组分类，保留上一轮22路径真实节点；全量逐路径原始证据见CI报告。新投影器从同一固定Git树和报告输出完整机器索引与逐路径引用HTML，工作树外写入，CI只读；本轮新投影尚待实际运行。当前main较审计基准多1个业务文件修改，不能将旧证据冒充新快照。所有路径 delete_allowed=false。未删除、迁移、写业务Canvas或改其他任务。


## 674-27｜R20–R23 真实投影与浏览器验收｜2026-12-12

当前远端审计快照 96568567c5786deec5c734f5dce1f585abb66718 / tree 053dd7ff756c60681aeaa3a2d3a4d89441b853e1，8,930节点、1,026目录、7,904文件、最大L8。真实 [CI run 48917392776](https://github.com/lukunanaron674-stack/-ten-yuan-vault/actions/runs/48917392776) 完成成功，artifact 16592225533 下载校验 SHA256 d8c44131bbcb8445a6270908dd24c90b12ee09cfc6a55b60a38918cb4aee12de。三件产物 audit.json、directory.html、index.json 基准和计数一致。独立blob实读7521、文本7814、二进制/非UTF8 86、派生排除4、Canvas解析错误0；重复组148、路径527、额外379；214条精确Canvas节点引用，68路径精确、406可能提及、53无静态命中。组级51精确/80可能/17无静态。真实Chromium内存载入CI生成HTML、执行13/13交互断言PASS（统计、根目录、搜索、聚焦、上钻、同层、层数约束、分页、重复分类及展开、JS无异常）；不是Windows Obsidian宿主验收。HTML artifact SHA256 4e593a6c0327f63d1cd6d8947d78720c35bc315e725fd6b439c57abd407b5f63，JSON index f03171fcce92f6f01d08df3aeed96bdb5bdd5f74265f96608d4482380b196d89。无静态命中17组含12组素材元数据、3组Canvas历史备份、1组发型SVG、1组Excalidraw，共43路径/26额外/163302逻辑字节；不能据此认定可删。全部148组均有明确审计状态，保持delete_allowed=false，保护业务引用及历史证据。

现有机器索引及总目录表原位刷新到上述固定快照；仓库内HTML组级证据与CI逐路径产物明确区分，完整逐路径证据保留在CI artifact（14天，可手动重新生成）；现有只读workflow支持显式触发，非每小时任务。用户明确不创建每小时任务，本轮无新增调度。云端结构、索引、静态审计、三件产物生成、真实浏览器验收已完成。本机Windows/Obsidian的真实反向引用、同步与小奶接入不可从此端验证；物理合并/删除需明确范围授权，不宣称母单完成。无删除/移动/业务Canvas修改。
