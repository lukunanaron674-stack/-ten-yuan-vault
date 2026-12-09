---
type: repository-governance-index
status: current
version: v3.3
updated: 2026-07-31
priority: governance
is_a: 总表
parent: 07-Codex大脑库/Codex大脑总入口.md
index-of: [仓库文件层级, is-a关系, 正本读取顺序, 覆盖关系]
archive_source:
  - 07-Codex大脑库/归档/仓库文件层级与is-a总表_v2.0_20260722_原件.md
---

# 仓库文件层级与 is-a 总表

> 只治理文件身份、读取顺序与覆盖，不改写理论。三元与十元并行；文件 parent/child 不代表理论派生。

## 当前高价值核验表

| 文件路径 | 文件类型 | is-a | 直接上位 | 直接下位 | 现行状态 | 优先级 | 被谁覆盖 | 覆盖谁 | 冲突状态 | 读取入口 | 最后核验 SHA |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `07-Codex大脑库/每次任务必读_十元关系防遗忘清单.md` | 总入口门控 | 强制任务预检与滚动推进中枢 | `AGENTS.md` | 总入口、核心表、关系词典、专项索引、理论运行账本 | canonical-current v8.14 | absolute-highest（仅任务启动门控） | 与核心表版本冲突时必须同步 | 任务启动顺序与理论断点 | 已与总入口建立显式反链；不覆盖理论正本 | AGENTS→强制清单↔总入口 | `8bed2b3faa810fcd221e7ed68152ff043aaef4ec` |
| `07-Codex大脑库/Codex大脑总入口.md` | 总入口 | 正本与索引路由入口 | 强制任务预检 | 核心正本、专项索引、审计索引、治理总表 | current | highest-entry | 无 | 已整合读取优先级协议 | 强制必读反链已闭环；第14层理论读取顺序保持不变 | 强制清单↔总入口 | `dcb4ce15d173a5a0a1fed2faa88e0a053f7081b2` |
| `07-Codex大脑库/正本读取优先级增补协议_v1.0_2026-07-16.md` | 解释性协议 | 读取顺序形成记录 | 总入口#当前语义优先级 | 无 | integrated-reference v1.1 | reference | 总入口 | 早期入口缺口 | 无 | 总入口→读取顺序 | `3879898a8abcfc1b21457a6fa098a02ccd62a89c` |
| `07-Codex大脑库/_纠正档案_20260716_zx与剧本人物锚.md` | 纠正档案 | 用户纠正记录 | 总入口 | 无 | locked-correction-reference | correction-reference | z、zx 现行卡与总入口 | 语音误识别及人物锚错误 | locked 仅限 scope-lock | 总入口→纠正档案 | `824d9cd7d0f446e0c705ecb30ac12b5dd1b1d726` |
| `07-Codex大脑库/待用户确认问题队列.md` | 自动运行交接 | 确认队列 | 总入口 | 活动 UQ-003、UQ-005；已解决 UQ-004 | active / updated 2026-07-24 | highest-for-confirmation-only | 正式专项可通过 `resolves` 关闭具体项目 | 历史提问证据 | UQ-005 与当前 `z 生 nz` 未锁定状态一致；不得因治理任务擅自关闭 | 总入口→确认队列 | `8f97eb77239948512ce6f24bc5b721f7114b6915` |
| `01-十元系统/十元生补克表.md` | 核心正本 | 十元关系几何位与现行状态总览 | 总入口第14层 | 专项正本索引、审计索引 | current v2.22 | canonical-direct | 无 | 关系摘要与状态来源 | 无 | 总入口→核心表 | `f7f0e6901210eb1e1173a9376891354ed04d0375` |
| `01-十元系统/十元关系词典.md` | 字典或总表 | 现行关系摘要 | 核心表与专项索引 | 关系短摘要 | current-summary v3.3 | summary-below-canonical | 核心表、专项正本 | 旧词典摘要 | 不得据缺项反推未锁定 | 核心表→专项索引→词典 | `2b8e37d63b631828b4bb9a28d02caf16101dbc0e` |
| `01-十元系统/关系专项/README_十元关系专项正本索引.md` | 字典或总表 | 专项正本与补丁生命周期路由 | 总入口第14层 | 专项正本、审计索引、补丁 | current v1.8 | canonical-relation-routing | 无 | 专项正本与补丁身份 | 两份长补丁旧 current 字段已被索引撤销；仍待文件自身无损降级 | 总入口→核心表→专项索引 | `62341e2bb72ba535d5cc1b34d8a895a42ccc3b9e` |
| `01-十元系统/关系专项/README_十元关系审计索引.md` | 字典或总表 | 未锁定审计、历史证据与纠正补丁路由 | 专项正本索引 | 未锁定审计、二次/三次审计、已覆盖旧审计、孤立旧审计 | current v0.8 | audit-routing | 专项正本索引 | 审计文件读取身份 | `xn克zn` 未被核心表 v2.22 登记，已按孤立历史候选收口 | 总入口→核心表→专项索引→审计索引 | 本轮提交后回读核验 |
| `01-十元系统/关系专项/zn生n_意义撤回推出资格并生成持续承载正式机制_20260723.md` | 专项正本 | 十元关系正式机制 | 核心表几何位 | 旧二次审计、UQ-20260718-004 | canonical-current v1.0 | canonical-relation | 无 | 旧 `zn生n` 审计与队列分歧 | `resolves: UQ-20260718-004`；旧二审只作 evidence | 核心表→专项索引→本文件 | `64c552622fdcc3ad65c6f8dc2b7166d8f38c79b5` |
| `01-十元系统/关系专项/zn生n_意义扩大承接边界机制二次审计_20260719.md` | 旧稿 | 已覆盖关系审计／证据保留 | 核心表几何位 | 无 | legacy-covered / evidence-retained | legacy-evidence-only | `zn生n` 正式专项 | 旧候选形成、反例与中介排除材料 | 正文“机制未锁定”已失效；不得覆盖正式专项 | 专项索引→审计索引→旧证据 | `52cedf0302e18f798f09dacb22d0f23a6e6ac000` |
| `01-十元系统/关系专项/xz生zx_危险造成决定空位并生成临时公开权能正式机制_20260723.md` | 专项正本 | 十元关系正式机制 | 核心表几何位 | 旧二次审计 | canonical-current | canonical-relation | 无 | 旧 `xz生zx` 审计 | `supersedes-as-mechanism` 已建立；旧二审只按 evidence-only | 核心表→专项索引→本文件 | `c2be448641f2bf82124472e5e07807d1bf7f7416` |
| `01-十元系统/关系专项/xz生zx_危险迫使潜在权能公开还是仅显影二次审计_20260720.md` | 旧稿 | 已覆盖关系审计／证据保留 | 核心表几何位 | 无 | legacy-covered / evidence-retained | legacy-evidence-only | `xz生zx` 正式专项 | 显影/生成区分、案例污染与测试材料 | 正文“机制未锁定”已失效；不得覆盖正式专项 | 专项索引→审计索引→旧证据 | `a7b73573b1c99280d20494fce9e43ec3851dc95e` |
| `01-十元系统/关系专项/xz克zn_自然危险能否改写意义无条件性三次审计_20260720.md` | 待二审 | 十元关系三次审计 | 初次、二次审计 | 无 | position-locked-mechanism-unresolved | audit-only | 核心表与专项索引路由 | 前两轮审计的自然危险纯化测试 | 必读 v8.14 仍列为未锁定；不得越级正式调用 | 专项索引→审计索引→三审 | `2f8b3a78b0ad775f67732f66175d5a33df169e52` |
| `n补x并z_核心摘要与总词典旧建筑比喻撤回同步补丁_20260721.md` | 旧稿 | 已并入正式机制同步补丁 | n补x并z 专项正本 | 无 | integrated-legacy v1.1 | archive-reference | 核心表、词典、强制必读 | 旧建筑比喻 | 无 | 专项索引→已并入补丁 | `55f587e90612e8abc68c2f41b16abeffc2060602` |
| `xz补nz_总词典旧题材口径撤回与正式机制同步补丁_20260720.md` | 旧稿待降级 | 同步补丁兼独有审计材料 | xz补nz 专项正本 | 无 | lifecycle-only / frontmatter-current | archive-pending | 核心表、词典、强制必读、正式专项、专项索引 v1.8 | 旧题材口径 | 文件内 current 字段已失效；不得恢复理论覆盖权 | 专项索引→生命周期待修 | `bf0b2ac31ab08031bf9422bf5f166c3594f20f28` |
| `x并z克nz_总词典旧太太团口径撤回与正式机制同步补丁_20260721.md` | 旧稿待降级 | 同步补丁兼审计材料 | x并z克nz 专项正本 | 无 | lifecycle-only / frontmatter-current | archive-pending | 正式专项、核心表、词典、强制必读、专项索引 v1.8 | 旧太太团题材口径 | 文件内 current 字段已失效；不得恢复理论覆盖权 | 专项索引→生命周期待修 | `d5699ca31e642697bac2a6c79c738ac0e839150b` |
| `01-十元系统/关系专项/xn克zn_结构压缩意义实践还是改写内核机制审计_20260720.md` | 旧稿 | 非现行几何位候选证据 | 无；核心表 v2.22 未登记此边 | 无 | legacy-evidence-only | L6 | 核心表、审计索引、分散补记消化摘要 | 结构压缩意义实践通道的历史候选 | 不得恢复 `xn克zn` 几何位或写成克制 zn 内核 | 专项索引→审计索引→旧证据 | 本轮提交后回读核验 |
| `07-Codex大脑库/十元理论每小时运行记录.md` | 自动运行记录 | 十元理论唯一活动账本 | 强制必读中枢 | Git 历史与 previous_active_blob | active v11.04 | highest-log | 无 | 当前理论运行状态 | 97 份旧分散补记已消化删除，不得重建并列账本 | 强制清单→理论账本 | 本轮起始 main 回读 |
| `07-Codex大脑库/归档/十元理论每小时分散补记消化摘要_20260717-20260722.md` | 归档 | 97 份分散补记的历史消化摘要 | 当前理论运行账本 | Git 历史原文 | archived-consolidated | L6 | 当前账本、核心表、专项正本、审计索引 | 旧补记形成史与覆盖计数 | 不恢复旧 current/complete 状态，不生成关系 | 当前理论账本→历史摘要→Git历史 | 本轮提交后回读核验 |
| `07-Codex大脑库/归档/十元理论每小时运行记录_v6.6_截至20260723-1829_原件.md` | 归档 | 理论运行账本历史原件 | 当前理论运行账本 | 无 | archived-source | archive | 当前理论运行账本 | v6.6 历史运行内容 | 归档内部 active 字样不代表现行状态 | 当前理论账本→Git历史/旧归档 | 由提交 `01bf771601c2896240bbcddf2d2cfd682bdfa6b6` 核验 |
| `07-Codex大脑库/仓库文件层级与is-a总表.md` | 字典或总表 | 仓库治理总表 | 总入口 | 治理运行记录 | current v3.2 | governance | 无 | 历史治理快照 | 无 | 总入口→治理总表 | 本轮提交后回读核验 |
| `07-Codex大脑库/仓库层级清理运行记录.md` | 自动运行记录 | 仓库治理唯一活动账本 | 治理总表 | 历史治理归档 | active v3.3 | log | 无 | 历史治理快照 | 无 | 治理总表→运行账本 | 本轮提交后回读核验 |
| `00-中枢索引/AI文件权力与任务总览.md` | 治理地图 | 文件权力与自动任务读写路由 | `AGENTS.md` | `总入口.md`、配套 Canvas | canonical-current v1.2 | L3 governance | 无 | 旧 Vault 总览与旧入口的现行权力 | 不覆盖 L2 理论正本 | AGENTS→权力地图→总入口 | 本轮提交后回读核验 |
| `00-中枢索引/总入口.md` | 总入口 | 全库唯一现行人类导航 | AI 文件权力与任务总览 | 各现行专项入口 | current v2.0 | L3 navigation | 无 | `总入口_更新版.md` 及两个幽灵入口 | 不定义理论 | 权力地图→总入口→专项正本 | 本轮提交后回读核验 |

## 本轮结论

1. 强制必读中枢已同步到 v8.14，理论唯一运行账本同步到 v10.12。
2. 治理运行账本的总表登记由错误的 `active v2.9，待本轮更新` 修正为 `active v3.1`。
3. 关系审计索引保持 v0.6；`zn生n`、`xz生zx` 旧二审继续只按 evidence-only 读取。
4. `xz克zn` 三次审计与强制必读 v8.14 的未锁定状态一致，不越级调用。
5. 两份长补丁继续保留全文；文件自身 frontmatter 仍待无损降级，但其理论覆盖资格已由专项索引与治理总表撤销。
6. UQ-003、UQ-005 继续活动；本轮没有理论 `resolves` 证据，不做治理性关闭。
7. 三元与十元继续并行，文件层级关系不构成理论父子派生。
8. `00-中枢索引/` 已按 3 个现行中枢、4 个兼容路由、1 个 L5 材料、16 个 L6 历史材料收口；目录位置不再自动赋权。
9. 97 份理论运行补记已消化为 1 份 L6 摘要并从活动目录删除；现行账本继续保持唯一。
10. `xn克zn` 孤立旧审计已降为 L6；核心表未登记该边，不能由旧补记反向恢复。


<!-- CANVAS-LOCATOR-BEGIN -->
## Canvas 全库四层定位｜2026-12-09 物理登记快照

状态：L3 治理索引；物理位置已枚举，语义层级与现行身份待逐张核验。只增加索引，不修改理论、原 Canvas、节点、边、颜色、文件名或目录。

- V1：Vault 仓库 → V2：真实目录/已证系统 → V3：精确 Canvas 路径 → V4：Canvas 内原生 node.id。V 与文件权力 L0–L6、问题级别 L1–L4、体量尺标分开；V2 目录仅为物理分组，不是知识 is-a。
- 稳定定位合同：repo + exact_path + node_id（文件级可为空）+ source_commit + blob_sha；跨路径迁移需显式迁移证据，不凭同名、同 blob 或 group 坐标合并。未读节点使用 UNKNOWN_NODE，未证父关系使用 UNKNOWN_PARENT；工单 ID、生命周期、体量、颜色和语义父子仅从现行来源读取，未知不补。
- 同 blob 仅代表同字节；同名仅提示路径消歧；历史路径标记只是候选，均不是删除、降权或合并授权。正本以既有登记、父子以 canonical 明示字段为准。
- 现行治理入口仍是 `00-中枢索引/总入口.md` 与 `00-中枢索引/AI文件权力与任务总览.md/.canvas`；旧 Vault 可视化总览不得自动恢复为正本；现有画布与排版 Skill 原路径复用。
- 维护合同：后续以最新 main 的 Git tree 全量枚举并按路径/blob 差量更新本区块；不创建平行 Canvas；新增、删除、移动分别记差量，未核验节点不可宣称已定位。UI 接入须另验实际定位、上下钻、返回父级、同名消歧及重开读回。

快照 main: `eb20b0b0b46c8c86490238cfc297ed5692bc7e35`；Git tree 条目 8888；Canvas 456；物理目录 17；同名组 65；同 blob 组 64，涉及 146 文件。以下是完整物理登记；每行的 V3 完整路径为本节目录 + / + 相对路径。V4 未全量读取。

### V2 物理目录：14-角色库（156）

| V3 精确相对路径（相对于本节目录） | Git blob SHA | 仅机械风险标记 |
|---|---|---|
| `01_发型/X/X_9种发型.canvas` | `478b0f0d440f35a6de0333bb178d05f83c97f018` | 同名×2 |
| `01_发型/ZX/ZX_9种发型.canvas` | `5f55e1b43cdb6ea585e3705ad350647020e138cf` | 同名×2 |
| `01_发型/刘海98种/00_总索引.canvas` | `548fe07cdf3051a6eb3d97fd324feb898b7677a9` | 同blob×2；同名×6 |
| `01_发型/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/00_总索引.canvas` | `a4b232d6e51867de0469bc54db9618091ca32d16` | 同blob×2；同名×6；历史路径候选 |
| `01_发型/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/01_十元分布统计与映射纠偏.canvas` | `c99bc55be736cfd8a569c2c1713b1bdacb674365` | 同blob×2；同名×4；历史路径候选 |
| `01_发型/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/98种流行女性刘海.canvas` | `55e345a19b04c064535e33603d115fb45dbcb6f8` | 同blob×2；同名×4；历史路径候选 |
| `01_发型/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次06_斜扫刘海_待合并.canvas` | `b5374ece2ab01f7d7bc7650fd750dc13a8952fd1` | 同blob×4；同名×4；历史路径候选 |
| `01_发型/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次07_中分与长刘海.canvas` | `5049ae50c0752f08c6eb0fccf78a8b5a3e36092f` | 同blob×4；同名×4；历史路径候选 |
| `01_发型/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次08_Baby与Micro刘海.canvas` | `44de5a60baf9dc5d2c027d8ab34f43d9a6502f8f` | 同blob×4；同名×4；历史路径候选 |
| `01_发型/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次09_碎剪与羽化刘海.canvas` | `37067c8110dff53e1ee33e90cf843a7b59de988a` | 同blob×4；同名×4；历史路径候选 |
| `01_发型/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次10_法式与Birkin刘海.canvas` | `6e2f33ec3d0cb8159ad5ae62113c1b8974a0f83f` | 同blob×4；同名×4；历史路径候选 |
| `01_发型/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次11_宽版与几何切割刘海.canvas` | `561c99ef3214405af9cd74eae20352eaf1e06f28` | 同blob×2；同名×4；历史路径候选 |
| `01_发型/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次12_框脸与长侧束刘海.canvas` | `515bba80a6d42a69b36c7c901bf77b3f0095e1ea` | 同blob×4；同名×4；历史路径候选 |
| `01_发型/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次13_卷曲与纹理刘海.canvas` | `39185002316e9d8741ce09696f94096acfcc66a6` | 同blob×4；同名×4；历史路径候选 |
| `01_发型/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次14_复古与造型型刘海.canvas` | `0deac217351fcc9c9ce4abfb58d320d7170eb132` | 同blob×2；同名×4；历史路径候选 |
| `01_发型/刘海98种/01_十元分布统计与映射纠偏.canvas` | `6cdfb2bd498c3ab3e7a299b75a9d91cec19ddbff` | 同名×4 |
| `01_发型/刘海98种/02_五行十元重组/00_五行总索引.canvas` | `da721a5c0d7aadf8ce0f5da5e46e36d3063020e3` | 同blob×2；同名×2 |
| `01_发型/刘海98种/02_五行十元重组/01_十元相近相远总图.canvas` | `c300fb734e055e9ae1c0902bc859ecd6b1df8246` | 同blob×2；同名×2 |
| `01_发型/刘海98种/02_五行十元重组/五行库/土/土_n-x并z.canvas` | `812a539940d3f3f3ed592a39308c4363172a0fc7` | 同blob×2；同名×2 |
| `01_发型/刘海98种/02_五行十元重组/五行库/木/木_zx-nx.canvas` | `89b945c4835484c773ddc20f058050f09e4b0b5a` | 同blob×2；同名×2 |
| `01_发型/刘海98种/02_五行十元重组/五行库/水/水_xz-nz.canvas` | `ce622b2398bcc7a5e25919328f276c797bf33109` | 同blob×2；同名×2 |
| `01_发型/刘海98种/02_五行十元重组/五行库/火/火_zn-x.canvas` | `16e51f59b0da684b131ce26cda9fdc36c0ee1278` | 同blob×2；同名×2 |
| `01_发型/刘海98种/02_五行十元重组/五行库/金/金_xn-z.canvas` | `8f3b84e4fc6c4ff9c41ee01602df6b9d67dd02f7` | 同blob×2；同名×2 |
| `01_发型/刘海98种/98种流行女性刘海.canvas` | `4ea1e4cd48d304908a59ebdf127be42142884be5` | 同blob×2；同名×4 |
| `01_发型/刘海98种/批次06_斜扫刘海_待合并.canvas` | `b5374ece2ab01f7d7bc7650fd750dc13a8952fd1` | 同blob×4；同名×4 |
| `01_发型/刘海98种/批次07_中分与长刘海.canvas` | `5049ae50c0752f08c6eb0fccf78a8b5a3e36092f` | 同blob×4；同名×4 |
| `01_发型/刘海98种/批次08_Baby与Micro刘海.canvas` | `44de5a60baf9dc5d2c027d8ab34f43d9a6502f8f` | 同blob×4；同名×4 |
| `01_发型/刘海98种/批次09_碎剪与羽化刘海.canvas` | `37067c8110dff53e1ee33e90cf843a7b59de988a` | 同blob×4；同名×4 |
| `01_发型/刘海98种/批次10_法式与Birkin刘海.canvas` | `6e2f33ec3d0cb8159ad5ae62113c1b8974a0f83f` | 同blob×4；同名×4 |
| `01_发型/刘海98种/批次11_宽版与几何切割刘海.canvas` | `e405fff80fc734b253ce73d013b4e573c93748db` | 同blob×2；同名×4 |
| `01_发型/刘海98种/批次12_框脸与长侧束刘海.canvas` | `515bba80a6d42a69b36c7c901bf77b3f0095e1ea` | 同blob×4；同名×4 |
| `01_发型/刘海98种/批次13_卷曲与纹理刘海.canvas` | `39185002316e9d8741ce09696f94096acfcc66a6` | 同blob×4；同名×4 |
| `01_发型/刘海98种/批次14_复古与造型型刘海.canvas` | `a37f4e0f9433987c7b676b1c05fe855d61d1d4ff` | 同blob×2；同名×4 |
| `01_发型/十元发型Canvas/00_五行十元发型特征总览.canvas` | `e7db8165bc37c3b0e92af4ad45d29d65bc981674` | 同名×2 |
| `01_发型/十元发型Canvas/01_十元形状与轴变换总览.canvas` | `8c6cb0186644c0dcef8e263fe35d1110618555e6` | 同名×2 |
| `01_发型/十元发型Canvas/X/X_9种发型_图片定义.canvas` | `e5ac145dfe6da88ee3217671b691552aa690aed8` | 同名×2 |
| `02_服装/现代服装/00_总索引.canvas` | `f55118a6882163cd32273855b1c81f912ae4ff4b` | 同blob×2；同名×6 |
| `02_服装/现代服装/批次01_十元现代基础服装.canvas` | `7dc575c4726de432bda1e4007ad7cb8a2d066ea3` | 同blob×2；同名×2 |
| `02_服装/现代服装库/00_现代服装库总索引.canvas` | `480892dc341ef49be073df0348599a5044f3a9db` | 同blob×2；同名×2 |
| `02_服装/现代服装库/06_现代名牌服装真实图片URL库.canvas` | `2ef72fdcb90f1679a36559a11c1c187e1665ca81` | 同blob×2；同名×2 |
| `02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/00_真实图片总索引.canvas` | `36a0b7fb866fcc87b365ae15e97d7a1741780b4f` | 同blob×2；同名×2 |
| `02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/01_Chanel_Spring_2026_Ready-to-Wear.canvas` | `dfc7339b2bb39cc2a18d11009545019d0070c1be` | 同blob×2；同名×2 |
| `02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/02_Prada_Spring_2026_Ready-to-Wear.canvas` | `59a5cd3e5b968ea57b8ecce6c7764e331a0ddf5b` | 同blob×2；同名×2 |
| `02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/03_Prada_Fall_2026_Ready-to-Wear.canvas` | `1678bb1cc085987bc13d47ced0b4b3500f7be663` | 同blob×2；同名×2 |
| `02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/04_Miu_Miu_Spring_2026_Ready-to-Wear.canvas` | `d249baf0221d69037e4f47fe341eb14dc98b6290` | 同blob×2；同名×2 |
| `02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/05_Loewe_Spring_2026_Ready-to-Wear.canvas` | `3120355ed88b31f806375c6895ac9e9adc2e2c26` | 同blob×2；同名×2 |
| `02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/06_Loewe_Fall_2026_Ready-to-Wear.canvas` | `ba418108ba61a26dae8fc02f7e3393dbb592011c` | 同blob×2；同名×2 |
| `02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/07_Saint_Laurent_Spring_2026_Ready-to-Wear.canvas` | `929a9217248dbc1314a10039c6e80f323214c1aa` | 同blob×2；同名×2 |
| `02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/08_Saint_Laurent_Fall_2026_Ready-to-Wear.canvas` | `8edb455869064d376cf78fb9f365962d2fef8782` | 同blob×2；同名×2 |
| `02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/09_Balenciaga_Spring_2026_Ready-to-Wear.canvas` | `c9638e09a63c179790e88b47645f0b2b9955a138` | 同blob×2；同名×2 |
| `02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/10_Versace_Spring_2026_Ready-to-Wear.canvas` | `eb628cad33f46e41a5e88a08edf7bad2da990ee4` | 同blob×2；同名×2 |
| `02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/11_Gucci_Spring_2026_Ready-to-Wear.canvas` | `ed1635f0b5a84dc053c26e254510fbd6e6cc932d` | 同blob×2；同名×2 |
| `02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/12_Victoria_Beckham_Spring_2026_Ready-to-Wear.canvas` | `0b41ebe9c5850f5c77a43b870e027d32a826e0d2` | 同blob×2；同名×2 |
| `02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/13_Emilio_Pucci_Spring_2026_Ready-to-Wear.canvas` | `2fa0f802ef448bb360878ccb6567f6914599c16e` | 同blob×2；同名×2 |
| `02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/14_Giorgio_Armani_Spring_2026_Ready-to-Wear.canvas` | `0fb0366ec2a9cc0b3d8a9730a0c32a2ec7a37e61` | 同blob×2；同名×2 |
| `02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/15_Tom_Ford_Spring_2026_Ready-to-Wear.canvas` | `45d5e209ce77dfd5acac1cd4a03e264aea7276e2` | 同blob×2；同名×2 |
| `02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/16_Bottega_Veneta_Fall_2026_Ready-to-Wear.canvas` | `3e0b1fae5968dc0d29cf509d02e88087a1c9c34b` | 同blob×2；同名×2 |
| `02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/17_Fendi_Spring_2026_Ready-to-Wear.canvas` | `17740e7a65563e8af3e70fb10fdd728435b90548` | 同blob×2；同名×2 |
| `02_服装/现代服装库/06_第一大轮_总索引.canvas` | `2bc1e40e4fe2d0231fbbf628e8dbd4e75b9c088d` | 同blob×2；同名×2 |
| `02_服装/现代服装库/06_第一大轮_第1组_01-05.canvas` | `1420d2075587f2853583fbf57b551c81f2782742` | 同blob×2；同名×2 |
| `02_服装/现代服装库/06_第一大轮_第2组_06-10.canvas` | `bd7f42ffbd30f4254f4bf72a63be0958ca275ba4` | 同blob×2；同名×2 |
| `02_服装/现代服装库/06_第一大轮_第3组_11-15.canvas` | `07cc5cb9dd413792ada8cc21baa6900024bb39b3` | 同blob×2；同名×2 |
| `02_服装/现代服装库/06_第一大轮_第4组_16-20.canvas` | `23165e2a3a554201d7acb616890dae3e685706e7` | 同blob×2；同名×2 |
| `02_服装/现代服装库/06_第一大轮_第5组_21-25.canvas` | `23a5aa0f8d494a77958d18e53baec516adf009d8` | 同blob×2；同名×2 |
| `02_服装/现代服装库/07_第二大轮_总索引.canvas` | `aac8bb0a3a3710d3a08149f3755d1321ea3eabec` | 同blob×2；同名×2 |
| `02_服装/现代服装库/07_第二大轮_第1组_26-30.canvas` | `7deec4109a7ea9ac7f0e2efaba342f4d8d9b289d` | 同blob×2；同名×2 |
| `02_服装/现代服装库/07_第二大轮_第2组_31-35.canvas` | `b0637209603212861eb7592c62cfbb42d723e964` | 同blob×2；同名×2 |
| `02_服装/现代服装库/07_第二大轮_第3组_36-40.canvas` | `5b5be248152e6d280d103cf969529f9b9f001af4` | 同blob×2；同名×2 |
| `02_服装/现代服装库/07_第二大轮_第4组_41-45.canvas` | `d3fba1d6bc5ac90fff4ffccd052b9192a809e5c6` | 同blob×2；同名×2 |
| `02_服装/现代服装库/07_第二大轮_第5组_46-50.canvas` | `10a7b932520bdd256ce10ee7855ef7ecdf85c918` | 同blob×2；同名×2 |
| `02_服装/现代服装库/08_第四大轮_第2组_81-85.canvas` | `b1315a263c44c5f81daf76b8af7c4b3ddad91f03` | 同blob×2；同名×2 |
| `02_服装/现代服装库/08_第四大轮_第3组_86-90.canvas` | `a106c89d1a237a0aedb0349c022cb8f2c60da4fb` | 同blob×2；同名×2 |
| `02_服装/现代服装库/08_第四大轮_第4组_91-95.canvas` | `4854ac614ecedb3818f8e47f8ded6b5de8d004fb` | 同blob×2；同名×2 |
| `02_服装/现代服装库/08_第四大轮_第5组_96-98.canvas` | `e068755ccee5f6d19a02ee41f77e955608a801fb` | 同blob×2；同名×2 |
| `04_发散引擎/发散引擎/十元发散引擎.canvas` | `cbaae4f50fb1dc073991cc396b6c1967fd674510` | 同名×2 |
| `04_发散引擎/发散引擎/十元发散操作表_发散树_放射.canvas` | `ec92606efd73417ae4562d7e2edc96491aab825c` | — |
| `04_发散引擎/发散引擎/角色设计_拆解发散引擎_放射版.canvas` | `2bed084de580fb15aa565a07c992fb7418246c5d` | — |
| `05_体态库/体态库Canvas.canvas` | `fc47f245cb4ec7df157e22ce3a884360e4594110` | — |
| `X/X_9种发型.canvas` | `d58930b437d01805de9483ab6d9147e7884f7bca` | 同名×2 |
| `X/未命名 1.canvas` | `24142678bed7fc2cd3aba1cfd09b42b0fb315c02` | — |
| `ZX/ZX_9种发型.canvas` | `1199ff427355a2f959933c45cdbc50df9e9c15fa` | 同名×2 |
| `_待归档/十元发散引擎_发散树_放射 1.canvas` | `97c7bf29e827863b61c14380525518c106dad169` | 历史路径候选 |
| `_待归档/未命名 1_来自X.canvas` | `36c29ae055b872424844b03ea3c626fe8658ddf7` | 历史路径候选 |
| `刘海98种/00_总索引.canvas` | `548fe07cdf3051a6eb3d97fd324feb898b7677a9` | 同blob×2；同名×6 |
| `刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/00_总索引.canvas` | `a4b232d6e51867de0469bc54db9618091ca32d16` | 同blob×2；同名×6；历史路径候选 |
| `刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/01_十元分布统计与映射纠偏.canvas` | `c99bc55be736cfd8a569c2c1713b1bdacb674365` | 同blob×2；同名×4；历史路径候选 |
| `刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/98种流行女性刘海.canvas` | `55e345a19b04c064535e33603d115fb45dbcb6f8` | 同blob×2；同名×4；历史路径候选 |
| `刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次06_斜扫刘海_待合并.canvas` | `b5374ece2ab01f7d7bc7650fd750dc13a8952fd1` | 同blob×4；同名×4；历史路径候选 |
| `刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次07_中分与长刘海.canvas` | `5049ae50c0752f08c6eb0fccf78a8b5a3e36092f` | 同blob×4；同名×4；历史路径候选 |
| `刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次08_Baby与Micro刘海.canvas` | `44de5a60baf9dc5d2c027d8ab34f43d9a6502f8f` | 同blob×4；同名×4；历史路径候选 |
| `刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次09_碎剪与羽化刘海.canvas` | `37067c8110dff53e1ee33e90cf843a7b59de988a` | 同blob×4；同名×4；历史路径候选 |
| `刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次10_法式与Birkin刘海.canvas` | `6e2f33ec3d0cb8159ad5ae62113c1b8974a0f83f` | 同blob×4；同名×4；历史路径候选 |
| `刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次11_宽版与几何切割刘海.canvas` | `561c99ef3214405af9cd74eae20352eaf1e06f28` | 同blob×2；同名×4；历史路径候选 |
| `刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次12_框脸与长侧束刘海.canvas` | `515bba80a6d42a69b36c7c901bf77b3f0095e1ea` | 同blob×4；同名×4；历史路径候选 |
| `刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次13_卷曲与纹理刘海.canvas` | `39185002316e9d8741ce09696f94096acfcc66a6` | 同blob×4；同名×4；历史路径候选 |
| `刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次14_复古与造型型刘海.canvas` | `0deac217351fcc9c9ce4abfb58d320d7170eb132` | 同blob×2；同名×4；历史路径候选 |
| `刘海98种/01_十元分布统计与映射纠偏.canvas` | `a854e92ce8a4276fbd180f61564593cb28638fe2` | 同名×4 |
| `刘海98种/02_五行十元重组/00_五行总索引.canvas` | `da721a5c0d7aadf8ce0f5da5e46e36d3063020e3` | 同blob×2；同名×2 |
| `刘海98种/02_五行十元重组/01_十元相近相远总图.canvas` | `c300fb734e055e9ae1c0902bc859ecd6b1df8246` | 同blob×2；同名×2 |
| `刘海98种/02_五行十元重组/五行库/土/土_n-x并z.canvas` | `812a539940d3f3f3ed592a39308c4363172a0fc7` | 同blob×2；同名×2 |
| `刘海98种/02_五行十元重组/五行库/木/木_zx-nx.canvas` | `89b945c4835484c773ddc20f058050f09e4b0b5a` | 同blob×2；同名×2 |
| `刘海98种/02_五行十元重组/五行库/水/水_xz-nz.canvas` | `ce622b2398bcc7a5e25919328f276c797bf33109` | 同blob×2；同名×2 |
| `刘海98种/02_五行十元重组/五行库/火/火_zn-x.canvas` | `16e51f59b0da684b131ce26cda9fdc36c0ee1278` | 同blob×2；同名×2 |
| `刘海98种/02_五行十元重组/五行库/金/金_xn-z.canvas` | `8f3b84e4fc6c4ff9c41ee01602df6b9d67dd02f7` | 同blob×2；同名×2 |
| `刘海98种/98种流行女性刘海.canvas` | `4ea1e4cd48d304908a59ebdf127be42142884be5` | 同blob×2；同名×4 |
| `刘海98种/批次06_斜扫刘海_待合并.canvas` | `b5374ece2ab01f7d7bc7650fd750dc13a8952fd1` | 同blob×4；同名×4 |
| `刘海98种/批次07_中分与长刘海.canvas` | `5049ae50c0752f08c6eb0fccf78a8b5a3e36092f` | 同blob×4；同名×4 |
| `刘海98种/批次08_Baby与Micro刘海.canvas` | `44de5a60baf9dc5d2c027d8ab34f43d9a6502f8f` | 同blob×4；同名×4 |
| `刘海98种/批次09_碎剪与羽化刘海.canvas` | `37067c8110dff53e1ee33e90cf843a7b59de988a` | 同blob×4；同名×4 |
| `刘海98种/批次10_法式与Birkin刘海.canvas` | `6e2f33ec3d0cb8159ad5ae62113c1b8974a0f83f` | 同blob×4；同名×4 |
| `刘海98种/批次11_宽版与几何切割刘海.canvas` | `e405fff80fc734b253ce73d013b4e573c93748db` | 同blob×2；同名×4 |
| `刘海98种/批次12_框脸与长侧束刘海.canvas` | `515bba80a6d42a69b36c7c901bf77b3f0095e1ea` | 同blob×4；同名×4 |
| `刘海98种/批次13_卷曲与纹理刘海.canvas` | `39185002316e9d8741ce09696f94096acfcc66a6` | 同blob×4；同名×4 |
| `刘海98种/批次14_复古与造型型刘海.canvas` | `a37f4e0f9433987c7b676b1c05fe855d61d1d4ff` | 同blob×2；同名×4 |
| `十元发型Canvas/00_五行十元发型特征总览.canvas` | `4ff99d478ed03114215f8436cea35c05e0a19d79` | 同名×2 |
| `十元发型Canvas/01_十元形状与轴变换总览.canvas` | `f4d7e18fcdf93519e0ecdb3c3b506e0c08ee057e` | 同名×2 |
| `十元发型Canvas/X/X_9种发型_图片定义.canvas` | `5e89e3a23934d6ebe9aa64313bc3a1b29637901a` | 同名×2 |
| `发散引擎/十元发散引擎.canvas` | `8f6d6440cbbd8d49b4bac293b0118deea698494e` | 同名×2 |
| `现代服装/00_总索引.canvas` | `f55118a6882163cd32273855b1c81f912ae4ff4b` | 同blob×2；同名×6 |
| `现代服装/批次01_十元现代基础服装.canvas` | `7dc575c4726de432bda1e4007ad7cb8a2d066ea3` | 同blob×2；同名×2 |
| `现代服装库/00_现代服装库总索引.canvas` | `480892dc341ef49be073df0348599a5044f3a9db` | 同blob×2；同名×2 |
| `现代服装库/06_现代名牌服装真实图片URL库.canvas` | `2ef72fdcb90f1679a36559a11c1c187e1665ca81` | 同blob×2；同名×2 |
| `现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/00_真实图片总索引.canvas` | `36a0b7fb866fcc87b365ae15e97d7a1741780b4f` | 同blob×2；同名×2 |
| `现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/01_Chanel_Spring_2026_Ready-to-Wear.canvas` | `dfc7339b2bb39cc2a18d11009545019d0070c1be` | 同blob×2；同名×2 |
| `现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/02_Prada_Spring_2026_Ready-to-Wear.canvas` | `59a5cd3e5b968ea57b8ecce6c7764e331a0ddf5b` | 同blob×2；同名×2 |
| `现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/03_Prada_Fall_2026_Ready-to-Wear.canvas` | `1678bb1cc085987bc13d47ced0b4b3500f7be663` | 同blob×2；同名×2 |
| `现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/04_Miu_Miu_Spring_2026_Ready-to-Wear.canvas` | `d249baf0221d69037e4f47fe341eb14dc98b6290` | 同blob×2；同名×2 |
| `现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/05_Loewe_Spring_2026_Ready-to-Wear.canvas` | `3120355ed88b31f806375c6895ac9e9adc2e2c26` | 同blob×2；同名×2 |
| `现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/06_Loewe_Fall_2026_Ready-to-Wear.canvas` | `ba418108ba61a26dae8fc02f7e3393dbb592011c` | 同blob×2；同名×2 |
| `现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/07_Saint_Laurent_Spring_2026_Ready-to-Wear.canvas` | `929a9217248dbc1314a10039c6e80f323214c1aa` | 同blob×2；同名×2 |
| `现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/08_Saint_Laurent_Fall_2026_Ready-to-Wear.canvas` | `8edb455869064d376cf78fb9f365962d2fef8782` | 同blob×2；同名×2 |
| `现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/09_Balenciaga_Spring_2026_Ready-to-Wear.canvas` | `c9638e09a63c179790e88b47645f0b2b9955a138` | 同blob×2；同名×2 |
| `现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/10_Versace_Spring_2026_Ready-to-Wear.canvas` | `eb628cad33f46e41a5e88a08edf7bad2da990ee4` | 同blob×2；同名×2 |
| `现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/11_Gucci_Spring_2026_Ready-to-Wear.canvas` | `ed1635f0b5a84dc053c26e254510fbd6e6cc932d` | 同blob×2；同名×2 |
| `现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/12_Victoria_Beckham_Spring_2026_Ready-to-Wear.canvas` | `0b41ebe9c5850f5c77a43b870e027d32a826e0d2` | 同blob×2；同名×2 |
| `现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/13_Emilio_Pucci_Spring_2026_Ready-to-Wear.canvas` | `2fa0f802ef448bb360878ccb6567f6914599c16e` | 同blob×2；同名×2 |
| `现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/14_Giorgio_Armani_Spring_2026_Ready-to-Wear.canvas` | `0fb0366ec2a9cc0b3d8a9730a0c32a2ec7a37e61` | 同blob×2；同名×2 |
| `现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/15_Tom_Ford_Spring_2026_Ready-to-Wear.canvas` | `45d5e209ce77dfd5acac1cd4a03e264aea7276e2` | 同blob×2；同名×2 |
| `现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/16_Bottega_Veneta_Fall_2026_Ready-to-Wear.canvas` | `3e0b1fae5968dc0d29cf509d02e88087a1c9c34b` | 同blob×2；同名×2 |
| `现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/17_Fendi_Spring_2026_Ready-to-Wear.canvas` | `17740e7a65563e8af3e70fb10fdd728435b90548` | 同blob×2；同名×2 |
| `现代服装库/06_第一大轮_总索引.canvas` | `2bc1e40e4fe2d0231fbbf628e8dbd4e75b9c088d` | 同blob×2；同名×2 |
| `现代服装库/06_第一大轮_第1组_01-05.canvas` | `1420d2075587f2853583fbf57b551c81f2782742` | 同blob×2；同名×2 |
| `现代服装库/06_第一大轮_第2组_06-10.canvas` | `bd7f42ffbd30f4254f4bf72a63be0958ca275ba4` | 同blob×2；同名×2 |
| `现代服装库/06_第一大轮_第3组_11-15.canvas` | `07cc5cb9dd413792ada8cc21baa6900024bb39b3` | 同blob×2；同名×2 |
| `现代服装库/06_第一大轮_第4组_16-20.canvas` | `23165e2a3a554201d7acb616890dae3e685706e7` | 同blob×2；同名×2 |
| `现代服装库/06_第一大轮_第5组_21-25.canvas` | `23a5aa0f8d494a77958d18e53baec516adf009d8` | 同blob×2；同名×2 |
| `现代服装库/07_第二大轮_总索引.canvas` | `aac8bb0a3a3710d3a08149f3755d1321ea3eabec` | 同blob×2；同名×2 |
| `现代服装库/07_第二大轮_第1组_26-30.canvas` | `7deec4109a7ea9ac7f0e2efaba342f4d8d9b289d` | 同blob×2；同名×2 |
| `现代服装库/07_第二大轮_第2组_31-35.canvas` | `b0637209603212861eb7592c62cfbb42d723e964` | 同blob×2；同名×2 |
| `现代服装库/07_第二大轮_第3组_36-40.canvas` | `5b5be248152e6d280d103cf969529f9b9f001af4` | 同blob×2；同名×2 |
| `现代服装库/07_第二大轮_第4组_41-45.canvas` | `d3fba1d6bc5ac90fff4ffccd052b9192a809e5c6` | 同blob×2；同名×2 |
| `现代服装库/07_第二大轮_第5组_46-50.canvas` | `10a7b932520bdd256ce10ee7855ef7ecdf85c918` | 同blob×2；同名×2 |
| `现代服装库/08_第四大轮_第2组_81-85.canvas` | `b1315a263c44c5f81daf76b8af7c4b3ddad91f03` | 同blob×2；同名×2 |
| `现代服装库/08_第四大轮_第3组_86-90.canvas` | `a106c89d1a237a0aedb0349c022cb8f2c60da4fb` | 同blob×2；同名×2 |
| `现代服装库/08_第四大轮_第4组_91-95.canvas` | `4854ac614ecedb3818f8e47f8ded6b5de8d004fb` | 同blob×2；同名×2 |
| `现代服装库/08_第四大轮_第5组_96-98.canvas` | `e068755ccee5f6d19a02ee41f77e955608a801fb` | 同blob×2；同名×2 |

### V2 物理目录：09-给674（我）用的库（105）

| V3 精确相对路径（相对于本节目录） | Git blob SHA | 仅机械风险标记 |
|---|---|---|
| `09-方法论与工作流/AI合作.canvas` | `de74db48c0857b4e5a477d090097b09bde272886` | — |
| `09-方法论与工作流/学Codex发散树.canvas` | `343bd54a25de113d9f9413c52cea75578fd78347` | — |
| `09-方法论与工作流/学Codex发散树_03_子代理.canvas` | `62eba512a65729d422f1310679d1f97fcbce3d42` | — |
| `assets/未命名/未命名 1/AI_Almost_Anything_Knowledge_Map.canvas` | `d7522836e3d69780b33c896b697abbaeac31f835` | — |
| `assets/未命名/未命名/赛博朋克美学.canvas` | `54ef70edc67697edaa6d075058f4f0b6bdd72793` | — |
| `npr.canvas` | `84c2526ba7c1ee016f854121e0e77d99174c61e3` | — |
| `三元理论/五行十元/三元.canvas` | `9da0e4938ebcf97aab7eaebf8b9c4bd7f9a9a981` | — |
| `三库试验/三库试验总览.canvas` | `e662671bbf1c5762be192cd51576d42330a63fda` | — |
| `旅游攻略/北滘半日游_文艺与小店.canvas` | `8ef1ed4284dd3740a91b98931e8a5750ca82f992` | — |
| `旅游攻略/北滘半日游人格讨论/北滘半日游_双人格十轮讨论.canvas` | `844265e588e205ef8f5addc0b3b83ffae050bb46` | — |
| `概念库/乌托邦仙境_is-a名词素材库.canvas` | `65a556ae922419f04235b0bee307bef00d88d886` | — |
| `概念库/亡灵诅咒_is-a名词素材库.canvas` | `b5554ab1add082f099121649e45a8fbc990074b5` | — |
| `概念库/哥特奇幻_is-a名词素材库 1.canvas` | `1061a9cf21f7920d2a3712429f4257ca2165b83b` | — |
| `概念库/哥特奇幻_is-a名词素材库.canvas` | `1d4714f0cb6580f466a8449e7b6a4b3f5c9e1533` | — |
| `概念库/天使神域_is-a名词素材库.canvas` | `93a590a2460ac60e1f4d41255cfcfedc0e89402c` | — |
| `概念库/奇幻子类型谱系.canvas` | `92f2b00e14bc5a988e0bbe83752e9cacf7a89afa` | — |
| `概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/01_龙与魔法/龙与魔法_全链总图.canvas` | `4b2ed1914c0c89dc181179d59f27ce836b0690d1` | — |
| `概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/02_精灵森林/精灵森林_全链总图.canvas` | `3a9b1a4f17dcd7c0fd588425af447d9c241b3c26` | — |
| `概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/03_自然之灵/自然之灵_全链总图.canvas` | `db82f8786db5fa4169761f838e98c659f95f55b2` | — |
| `概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/04_天使神域/天使神域_全链总图.canvas` | `b370d3da8169357db1aa00016a68e9731977e843` | — |
| `概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/05_远古创世/远古创世_全链总图.canvas` | `ec92ea7d2322b8930ae5622b416445517adc43f3` | — |
| `概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/06_乌托邦仙境/乌托邦仙境_全链总图.canvas` | `1962625d9e7e6fb928ead8b472cef8fdcafd7611` | — |
| `概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/07_矮人地底/矮人地底_全链总图.canvas` | `920ffa265855a5458ab2ae670730894dbbe20957` | — |
| `概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/08_秘术学院/秘术学院_全链总图.canvas` | `817d68c587edd65631db8131a9714bd595968767` | — |
| `概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/09_海盗航海/海盗航海_全链总图.canvas` | `217dd0ace1642576f668fe50e4b64bcae1c3ade3` | — |
| `概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/10_时间遗迹/时间遗迹_全链总图.canvas` | `7d460830d03162ac6b9c1dbb6ec2993dab6c7e49` | — |
| `概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/11_骑士王国/骑士王国_全链总图.canvas` | `fcda111471a5ec4a6f15cab66bbeef44e7f89f18` | — |
| `概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/12_游牧流浪/游牧流浪_全链总图.canvas` | `1403896a7af28697f6f540cc290ac192133e7eff` | — |
| `概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/13_巨人山脉/巨人山脉_全链总图.canvas` | `87d3070210ec83ffd6d42a8d869aa3ea117a66fc` | — |
| `概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/14_深渊混沌/深渊混沌_全链总图.canvas` | `c0eeb615599ff355dd0ffe8144ac97cd4716abb1` | — |
| `概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/15_血源诅咒/血源诅咒_全链总图.canvas` | `600b13c7e04bc01b46b07c48dd121bc482eec154` | — |
| `概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/16_魂系/魂系_全链总图.canvas` | `0d7c3351676dde1b0e90c3b2811fbe6f889ed382` | — |
| `概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/17_洛夫克拉夫特/洛夫克拉夫特_全链总图.canvas` | `90800b068a11a1a21beae29f2bdfa9607101a0b8` | — |
| `概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/18_末世废土/末世废土_全链总图.canvas` | `df0146cf5ccb51fdeb5b5c08e1b0d3cc4a28b2ff` | — |
| `概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/19_亡灵诅咒/亡灵诅咒_全链总图.canvas` | `32fb1998765d380ffc3024bb193344e60edd682c` | — |
| `概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/20_哥特奇幻/哥特奇幻_全链总图.canvas` | `f6b6570968f93754ff72277d9a895b0f30e5865a` | — |
| `概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/_奇幻20风格全链横向挖总图.canvas` | `e4e5733973341c68649357232dae4208a913060c` | — |
| `概念库/奇幻环境分类树_十元映射.canvas` | `70462521ce6e718d91a93b0cc523eb2134a5766a` | — |
| `概念库/巨人山脉_is-a名词素材库.canvas` | `e17334459068520996072e049e970b01cd318e8b` | — |
| `概念库/时间遗迹_is-a名词素材库.canvas` | `f1c637338d0e725c05d371631baec6cf76adeb7c` | — |
| `概念库/末世废土_is-a名词素材库.canvas` | `6c45331dcf8588ac373654f79f739d91736bae55` | — |
| `概念库/民国_is-a名词素材库.canvas` | `df320aa77930a2eb301a22fbebc376bfa75e5f2e` | — |
| `概念库/洛夫克拉夫特_is-a名词素材库.canvas` | `673bcb954e4820991246ec3027a3252d3b4481c7` | — |
| `概念库/海盗航海_is-a名词素材库.canvas` | `fae12e270caaaae7730d90808993ff34b4daf847` | — |
| `概念库/深渊混沌_is-a名词素材库.canvas` | `888dfb49bfc584d80be7af2659a2e5d6c4381e57` | — |
| `概念库/游牧流浪_is-a名词素材库.canvas` | `dfd5b883ec4dd15014b7b2a8847645b769e5c476` | — |
| `概念库/环境概念设计总库/06_社会结构/QS_334_R01-R21_全组织去重材料总览_20261115.canvas` | `a11bebe05624f8ac4294bac721e61421fc5ec84a` | — |
| `概念库/环境概念设计总库/06_社会结构/QS_334_R22_组织包含与关系审核图_20261115.canvas` | `47eeade10f51eac463c1dc1f1448a085f68921d7` | — |
| `概念库/环境概念设计总库/06_社会结构/QS_334_R23_世界影响体量W分层总图_20261115.canvas` | `e13bfb4511a9d41a0b6abbe12d895d8269c5748b` | — |
| `概念库/环境概念设计总库/06_社会结构/QS_334_R24_全组织世界社会体量总树_20261115.canvas` | `9abc177bd442f38c3842a789e3d05b9d5464f182` | — |
| `概念库/环境概念设计总库/06_社会结构/QS_社会组织与W标记_阶段Canvas_20261114.canvas` | `7c394aa21be21b99a8ce4bdca7e245adab2dbf58` | — |
| `概念库/环境概念设计总库/总索引.canvas` | `e1ecd50ef75026b029134f88d3492e0e288b1ff8` | — |
| `概念库/矮人地底_is-a名词素材库.canvas` | `615340032316f2cb97ead3689c430909faa5bbcd` | — |
| `概念库/秘术学院_is-a名词素材库.canvas` | `eccd201be9f549c55e45a60dd65771ae56944885` | — |
| `概念库/精灵森林_is-a名词素材库.canvas` | `47662f5d9c6c97eab0625cd32a2520364ea7d76f` | — |
| `概念库/自然之灵_is-a名词素材库.canvas` | `6c73d8fd600fadef873c95ae84e9e7f4eabfa0e0` | — |
| `概念库/血源诅咒_is-a名词素材库.canvas` | `c701b0ecc281ffbb8c1863737a72660aebf0f498` | — |
| `概念库/远古创世_is-a名词素材库.canvas` | `337bcc88163eeba4a33ce71c812060e16f39f2c7` | — |
| `概念库/骑士王国_is-a名词素材库.canvas` | `ccb0e54ddd46ec6f8e691292ccc37742866a244e` | — |
| `概念库/魂系_is-a名词素材库.canvas` | `42243352357f033cfd3f04030e618b409c7f636e` | — |
| `概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_乌托邦仙境.canvas` | `11516f225ad598c3952b61f13b865f62088c5767` | — |
| `概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_亡灵诅咒.canvas` | `f179615157e3497ab65a02395bb4837f86d29ad1` | — |
| `概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_哥特奇幻.canvas` | `9a4a63c176168f303f4e02df1951c51f7ecab9d5` | — |
| `概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_天使神域.canvas` | `dee4bac882b46350d468b982cb27ca68fc614250` | — |
| `概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_巨人山脉.canvas` | `b06b5ce534eadbc3d9b1d877043f3e814b77832e` | — |
| `概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_时间遗迹.canvas` | `89038c0fe0a0c9b544cf35b2fc1811f295cfc80a` | — |
| `概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_末世废土.canvas` | `a7512550724fa5cc4683f162dddc45f750775d75` | — |
| `概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_洛夫克拉夫特.canvas` | `e4b311fddb94c23e67dd1b5e4c8f7ff3eba51f44` | — |
| `概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_海盗航海.canvas` | `7b1ea8b1535eeb64478acbec877b0c4ee60b160b` | — |
| `概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_深渊混沌.canvas` | `18426a085ab7249f9d6f1a44f9e577d671956620` | — |
| `概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_游牧流浪.canvas` | `471380791c42727eec515c3093177ebac9159925` | — |
| `概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_矮人地底.canvas` | `a81adc42bf76e8e6e36fa17da204dd34e4b47baa` | — |
| `概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_秘术学院.canvas` | `7c882d3db2aeb16bb122175e3f23907aa43a9bdc` | — |
| `概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_精灵森林.canvas` | `b48dbafd54d3d1fb2f1d1ba6894c1d997c8841fc` | — |
| `概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_自然之灵.canvas` | `12c5a2d46c0e49b2b80f7a3d2db1bdc6a6a4e2bb` | — |
| `概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_血源诅咒.canvas` | `3fcd4cb36d5beba3845a7b0d7a7d0e97b802aa46` | — |
| `概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_远古创世.canvas` | `9b90b62a754376d5b5b57dfee3618420d22a7930` | — |
| `概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_骑士王国.canvas` | `d33153525f3008b13ba3aba7105d51fb7a888735` | — |
| `概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_魂系.canvas` | `401012e3a6a6ee080af527515b0bd255d2ad9391` | — |
| `概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_龙与魔法.canvas` | `15a3d737ff1a962f1a108c385676f2b32b5b174a` | — |
| `概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/环境_城市聚落.canvas` | `86891c5cc57b8576894dce1ae3fe866633676574` | — |
| `概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/环境_幻想异界.canvas` | `5006011cbc49e4df4e17bc5657b1cfd695582d35` | — |
| `概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/环境_废墟遗迹.canvas` | `5b825f6ced5506a5e700946c1ad8065a661abbce` | — |
| `概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/环境_秘境圣所.canvas` | `3303e3c9e02f0418bfd094e97e8039b70209dc69` | — |
| `概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/环境_自然环境.canvas` | `9df4fa3b039d1fe5ffb45d4f68396c15328de49e` | — |
| `概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/环境概念设计_五维分类.canvas` | `a9b2c4373f4b27ed7dec2cd4836f3aee45dbebcb` | — |
| `漫画理论/韩国漫画大学课程库/04_知识模块/角色心理与行为库_R7运行总览.canvas` | `3bd71b290d209c47a2c77a707c2df2723b7d8235` | — |
| `漫画理论/韩国漫画大学课程库/专业课程_R6_C模式运行工作台.canvas` | `c9d105b238503952e4f1ba6cb90ee649b1dce171` | — |
| `漫画理论/韩国漫画大学课程库/专业课程_R6全量十元知识主工作台.canvas` | `a01734125d9cc070483cd337257f26159bcdedd7` | — |
| `漫画理论/韩国漫画大学课程库/韩国漫画大学课程库_十元化总览.canvas` | `e80817b3523db108ba1a8e735141b2337cce3684` | — |
| `漫画理论/韩国漫画大学课程库/韩国漫画大学课程库_总览.canvas` | `8301f7aa1da24db017b994da1b918b91709532af` | — |
| `画画理论/个人绘画发展诊断_线稿收束30天计划.canvas` | `fd59cc480beddb10d28e2deee97b87c33f4e9cb0` | — |
| `画画理论/分镜知识_五行十元分析.canvas` | `b88e69456337c15e8f90260d96dc875205640d2e` | — |
| `画画理论/帧数节奏_十元克制映射.canvas` | `830f160c110b61a2e0cc2c46e42f6d78dc2dee3b` | — |
| `画画理论/海报构成/海报构成的八项体系.canvas` | `c6977e5fe3265da760900c05f7b28571349050aa` | — |
| `画画理论/版式/B_结构对齐_十元映射与参考图谱.canvas` | `ccc93deae320aa7d28034f6fa877be876b3783a2` | — |
| `画画理论/版式/字体设计的十元总树.canvas` | `e33c3b7a9d1d6ec61357f4d7d90148094fd441a1` | — |
| `画画理论/版式/对齐的n+xn骨架系统.canvas` | `28811acd67a89172aeeefecd5eca4dae453dd491` | — |
| `画画理论/版式/版式设计的十元大全景.canvas` | `f028cfc25fcb2f1c815e4ccb4054cdd2258adf62` | — |
| `画画理论/版式/留白的n+nx呼吸系统.canvas` | `38887576d6fffdd7c68ba95b37731b9ce6def1ab` | — |
| `画画理论/线稿/线稿收束_找老师与参考图谱.canvas` | `e650683f3fa6454401df7ed15b5016f0dd44b1dc` | — |
| `画画理论/绘画基础误区与解决方案.canvas` | `7fca5a448a895853182abf0dd99192f578b72c01` | — |
| `画画理论/镜头时间感.canvas` | `732b29d3cda9a8ceadebf20698a7fa3871495ed2` | — |
| `竞技游戏运营与上分/LOL_高级运营与上分_研究总图.canvas` | `8c71bf5fb64fd50153570542cfd72b98f807ffd1` | — |
| `黎黎隆_问题系统_Canvas_v1 1.canvas` | `d1d8b0316f13696e1d84ef7fa250cd4c334728f7` | — |

### V2 物理目录：黎黎隆项目（84）

| V3 精确相对路径（相对于本节目录） | Git blob SHA | 仅机械风险标记 |
|---|---|---|
| `00_世界观发散树.canvas` | `b11940d809fe76c3f9d90f0c403a8306a10f0d8d` | — |
| `00_总览/674总览.canvas` | `27350ee9c142c76dc58e855dd21c31da2e496484` | — |
| `00_总览/B端问题系统.canvas` | `0aa7e56e3445dca273ea8fd4dd94b13dfa6d75ff` | — |
| `00_总览/H3_15秒多代理问题系统_R4-R6_20261010.canvas` | `753f8048d060f006fe561481432d07c1ea863d21` | — |
| `00_总览/H3生态能力总树_20261202.canvas` | `bbdb0e4e3733cb50ca25c199d9a057405adbaaa0` | — |
| `00_总览/H3视频生产系统发展路线_20261202.canvas` | `bb5fd4803cd5bd1d71ee9ab4e65659689f712e2c` | — |
| `00_总览/H3视频生产问题.canvas` | `f5b62a5a21857985ec6b20ea6053d8e5355f4b20` | — |
| `00_总览/角色代理.canvas` | `fdcffee14772c609bd7f00c56a718a74344ad279` | — |
| `00_总览/黎黎隆_原始灵感板_v0.1.canvas` | `1936c35a9b7ffe8ae9962bbf7697bca1357ce94c` | — |
| `00_总览/黎黎隆_项目总览与验收_R1_v1.0.canvas` | `b297bf838113766bf1d85768d132bf0d754c17d9` | — |
| `00_总览/黎黎隆问题系统.canvas` | `4876297022086f9327b672c06eebd25c9426da6a` | — |
| `01_世界观/03_NEW_CANDIDATES/头像色卡探索 与旧世界观融合/头像色卡探索 与旧世界观融合.before-fullbody-20260925.canvas` | `b0ed2b7d86df654ccdc31aab44d1a81e13f17989` | — |
| `01_世界观/03_NEW_CANDIDATES/头像色卡探索 与旧世界观融合/头像色卡探索 与旧世界观融合.canvas` | `85884f83d90d5ba6af551b423c8d8e9edc3c669d` | — |
| `01_世界观/03_NEW_CANDIDATES/头像角色小世界观_独立探索_2026-09-24/旧版头像角色小世界观_动态向量探索_H01-H30_历史.canvas` | `238da3c8bda1ce45c38c2957f0de374ce5f72ccf` | — |
| `01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/三轮入选头像_独立世界发散.canvas` | `1f1a7f4d210d02de6be5953a5aa8f1a1a9736975` | — |
| `01_世界观/03_NEW_CANDIDATES/黎黎隆地图探索_2026-09-25/黎黎隆地图探索.canvas` | `7c31ab04abf115e07183b459a52b260de9a48fdd` | — |
| `01_世界观/黎黎隆_世界观事件库_R4_全量_v1.0.canvas` | `8a1bcc8b1db868af71cf90c375330180053a4b03` | — |
| `01_世界观/黎黎隆_世界观事件库_R4_阅读版_v1.0.canvas` | `dc5a327f609f9ab4e3ebdfceb204602e30a83696` | — |
| `01_世界观/黎黎隆_世界观发散树_R5_全量_v1.0.canvas` | `33a2fd7d30238d01ec6bc35c48ffb295a5df4d25` | — |
| `01_世界观/黎黎隆_世界观发散树_R5_阅读版_v1.0.canvas` | `fdcb2bf09d684b87554e6f15cf8d7d35e6a19f9d` | — |
| `01_世界观/黎黎隆_世界观总纲_v2.0.canvas` | `f072e15cf976384588d7ab04fa335fffa1f6565e` | — |
| `01_灵感墙_R4_十元阅读版.canvas` | `168cd5c0a26cec2242ed7db13c9f0cc5753de103` | — |
| `01_灵感墙_R5_方志敏规则发散树.canvas` | `f736bc89c3c8a7bfedd569874ca8126047cbe46b` | — |
| `02_机制/黎黎隆_X并Z克NZ_参考墙_R1-R5_本地化_v4.0.canvas` | `13f3d153be6d6f57121b0a01380faea57c5c0364` | — |
| `02_机制/黎黎隆_X并Z克NZ_机制发散_R1_v1.0.canvas` | `13374040a57e0f8b3229ab78efb92a9e40218884` | — |
| `03_角色/角色库/00_角色总览.canvas` | `e3eb5c5747d53397df4c5752716a29816cfb005a` | — |
| `03_角色/角色库/02_H3专用角色库/CH-003_逃票魔法学徒_H3.canvas` | `1836cb73f271e3e1aa2a93423971e746dd92ba91` | — |
| `03_角色/角色库/02_H3专用角色库/CH-005_黎黎_H3.canvas` | `ae6f1b942f8a6644634761d24722b4d4b7ac107a` | — |
| `03_角色/角色库/02_H3专用角色库/CH-013_冒险者_H3.canvas` | `661110554869877f19d48132e1fc517aa4723a2b` | — |
| `03_角色/角色库/02_H3专用角色库/H3角色卡模板_角色魅力B端_9x16.canvas` | `c06f0183b87bf348a89d9fb26e0d5e4065b8a593` | — |
| `03_角色/角色库/02_H3专用角色库/NPC-01_待命名披肩居民_H3.canvas` | `b8d306eb2f42f260a95b4b96470ad308f22eadc6` | — |
| `03_角色/角色库/07_工具/角色总Canvas.backup_20260928_2305.canvas` | `f313b4740be3e5ca08b5f056fc7bf1c015a0eae0` | — |
| `03_角色/角色库/07_工具/角色总Canvas.backup_20260928_2352.canvas` | `42afe03931b5cf11975016f1448976355ee076af` | — |
| `03_角色/角色库/07_工具/角色总Canvas.backup_20260929_0008.canvas` | `f200cf5bbb222217fef99a13b775802fb1ec0ccf` | — |
| `03_角色/角色库/07_工具/角色总Canvas.backup_20260929_0240.canvas` | `b328486b6f500e505fbb51e47ff83422ca477aa0` | — |
| `03_角色/角色库/07_工具/角色总Canvas.backup_20260929_1935.canvas` | `e6760a138e74c0ce254f9610307e62daa21dcddc` | — |
| `03_角色/角色库/07_工具/角色总Canvas.backup_20260929_2058.canvas` | `9ba9851128c3b15b8efed73cae35c418ec96de73` | — |
| `03_角色/角色库/07_工具/角色总Canvas.backup_20260929_2305.canvas` | `5b125a0637f24da43ddc1ad34a189ba37bd49633` | 同blob×5 |
| `03_角色/角色库/07_工具/角色总Canvas.backup_20260929_2325.canvas` | `5b125a0637f24da43ddc1ad34a189ba37bd49633` | 同blob×5 |
| `03_角色/角色库/07_工具/角色总Canvas.backup_20260929_2332.canvas` | `5b125a0637f24da43ddc1ad34a189ba37bd49633` | 同blob×5 |
| `03_角色/角色库/07_工具/角色总Canvas.backup_20260929_2340.canvas` | `5b125a0637f24da43ddc1ad34a189ba37bd49633` | 同blob×5 |
| `03_角色/角色库/07_工具/角色总Canvas.backup_20260930_0455.canvas` | `6c257efabdd4c00bc52d9d7ad5c70934d6cac248` | — |
| `03_角色/角色库/07_工具/角色总Canvas.backup_20260930_0512.canvas` | `3c4c3668e2686dd0fd8daa1834ec0971e4f63090` | — |
| `03_角色/角色库/07_工具/角色总Canvas.backup_20260930_0605.canvas` | `7bd8df5d4e3144cd0177321071892c19a1cb39b4` | — |
| `03_角色/角色库/07_工具/角色总Canvas.backup_20260930_0728.canvas` | `444ef97c15527eec733a298e3127089194eeb1c3` | — |
| `03_角色/角色库/07_工具/角色总Canvas.backup_20260930_1406.canvas` | `0de57afdcf92ee40831b2566b7da989a0d415e11` | 同blob×3 |
| `03_角色/角色库/07_工具/角色总Canvas.backup_20260930_1407.canvas` | `0de57afdcf92ee40831b2566b7da989a0d415e11` | 同blob×3 |
| `03_角色/角色库/07_工具/角色总Canvas.backup_20260930_1408.canvas` | `31eb2ae8fead5d58eec0c37e974bce7e17142f19` | — |
| `03_角色/角色库/07_工具/角色总Canvas.backup_20260930_2306.canvas` | `a3d2dbc37255d0cb8e94b055d69bfd3f6484e9db` | — |
| `03_角色/角色库/07_工具/角色总Canvas.backup_20260930_2311.canvas` | `ba988036d860ff7e56cad40c8cd83ab2da6f32d2` | — |
| `03_角色/角色库/07_工具/角色总Canvas.backup_20260930_2321.canvas` | `f7abd7bb7003423fabdd1c7e1c6bba48e7fe2a3d` | — |
| `03_角色/角色库/07_工具/角色总Canvas.backup_20261001_0207.canvas` | `c0873168fb20b273a56eefe144d9928359366673` | — |
| `03_角色/角色库/07_工具/角色总Canvas.backup_20261002_1715.canvas` | `f110420c8deb45be7dd590ac98d29d6206988395` | — |
| `03_角色/角色库/07_工具/角色总Canvas.backup_20261003_0403.canvas` | `d2d83ab7b53d84cc17e79e7ee692a4130dfe28dd` | — |
| `03_角色/角色库/07_工具/角色总Canvas.backup_before_relayout.canvas` | `0de57afdcf92ee40831b2566b7da989a0d415e11` | 同blob×3 |
| `03_角色/角色库/07_工具/黎黎隆_角色风格统一_持续发散.canvas` | `5b125a0637f24da43ddc1ad34a189ba37bd49633` | 同blob×5 |
| `03_角色/角色库/角色总Canvas.canvas` | `79c9ba5ee49976336e0c55032bcbc0ba23cc739f` | — |
| `03_角色/黎黎隆_角色限定色_v0.1.canvas` | `725be973d835fb8807a23166aaaa190f33c1b823` | — |
| `03_角色/黎黎隆_角色风格_R1-R3_本地化_v1.0.canvas` | `5aecaf9ec6ec48b63f41cd0855a31f103c5f4ee9` | — |
| `04_场景/01_五色视觉系统/补充实验/05_具象化映像/P00_颜色具象化映像_15张实验_v1.0.canvas` | `1a0370798ef33a18be9afbc5c19f7d5374e36ad5` | — |
| `04_场景/03_白骨营地/黎黎隆_场景参考_I04_骨骼空港_image-well测试_v1.0.canvas` | `b1c33b9ec8910419b79268b670c71eaa55893003` | 同blob×2；同名×2 |
| `04_场景/03_白骨营地/黎黎隆_场景风格视觉化_R1-R6_本地全量_v1.4_整理版.canvas` | `45e06cd80cbffb32e10cef7f68063028c469812e` | 同名×2 |
| `04_场景/05_素材整理_候选/674-68_场景整理_候选.canvas` | `ec74cf4fd13c2af437a29d9b90b3b02df358a382` | — |
| `04_场景/07_工具/场景总Canvas.backup_20260928_2338.canvas` | `2b4b4d11b55885fdd343b5440495e933125c3b08` | — |
| `04_场景/场景总Canvas.canvas` | `39b924e794059a1713d783973c825198b659d65b` | — |
| `04_场景/黎黎隆_五色视觉系统_总控_V1.0.canvas` | `7aa507c562ad0d4414386b7b47cd3a9bc73a8a2e` | 同名×2 |
| `06_外发聊天系统/世界观发散Canvas_v0.1.canvas` | `206b01a0de528708e4bd701d1e4f6c787d4ffa0d` | — |
| `06_外发聊天系统/场景发散Canvas_v0.1.canvas` | `7945037b2d6c225506fcc57eb76f9301e613765d` | — |
| `06_外发聊天系统/角色发散Canvas_v0.1.canvas` | `c23bff1739166682b391414e57942c80ac78429a` | — |
| `06_外发聊天系统/黎黎隆_发散Canvas_v0.1.canvas` | `a2f1afb13773ae8a850c8ad50a5d17ef503854d8` | — |
| `07_持续发散/2026-10-03_粉色世界_小魔法师锚点_角色与生活景视探索/JOB-LLL-PINK-MAGECITY-001.canvas` | `41a51028c1c45e1eae4bc41bd932fb6e39d6ef3a` | — |
| `99_归档/canvas旧版/场景总Canvas_v1.0.canvas` | `c6d1658ab0ddd5e825fc1bf1bd414090f6bc37c7` | 历史路径候选 |
| `99_归档/canvas旧版/角色总Canvas_v1.0.canvas` | `25e61b08ed0b3191ec93a2ffe1b9d46708b2ed2b` | 历史路径候选 |
| `99_归档/场景中间版本/_中间版本_v14-v16/黎黎隆_场景风格视觉化_R1-R6_本地全量_v1.4.canvas` | `8867d1ce8b2844281104b0984351c96f5fc9e2fb` | 历史路径候选 |
| `99_归档/场景中间版本/_中间版本_v14-v16/黎黎隆_场景风格视觉化_R1-R6_本地全量_v1.5.canvas` | `5f48bf14a7b58a9a630bcd68faf3b87936677ecf` | 历史路径候选 |
| `99_归档/场景中间版本/_中间版本_v14-v16/黎黎隆_场景风格视觉化_R1-R6_本地全量_v1.6.canvas` | `5324d3fee6defe8920f1656ac1c4bb523785ff9d` | 历史路径候选 |
| `99_归档/场景垃圾桶_20260928/D03_I02旧枢纽冒险者工会_绘制准备.canvas` | `7573a3d7f5e47f2d140be84aefc6080927d84806` | 历史路径候选 |
| `99_归档/场景垃圾桶_20260928/黎黎隆_五色视觉系统_总控_V1.0.canvas` | `e5587b9f2eadec4c5c011fbac0d20a893a6cee88` | 同名×2；历史路径候选 |
| `99_归档/场景垃圾桶_20260928/黎黎隆_场景参考_I04_骨骼空港_image-well测试_v1.0.canvas` | `b1c33b9ec8910419b79268b670c71eaa55893003` | 同blob×2；同名×2；历史路径候选 |
| `99_归档/场景垃圾桶_20260928/黎黎隆_场景风格视觉化_R1-R6_本地全量_v1.3.canvas` | `7cb731b562632bd18173fabdde6e8f40e20b33ce` | 历史路径候选 |
| `99_归档/场景垃圾桶_20260928/黎黎隆_场景风格视觉化_R1-R6_本地全量_v1.4_整理版.canvas` | `123603b78b1e3b009d28578efa314ca9dc7e502e` | 同名×2；历史路径候选 |
| `99_归档/场景垃圾桶_20260928/黎黎隆_场景风格视觉化_R1-R6_本地全量_v2.0.canvas` | `d5fae3ef1519c8baf04120820df3ca049e529fb0` | 历史路径候选 |
| `场景视觉参考/image-well-test/I04_骨骼空港/I04_骨骼空港_imagewell_test.canvas` | `9c989af85c2403b73ad26dabe7b3c919c0c69613` | — |
| `黎黎隆_角色总览_素材汇总_v0.1.canvas` | `d5a9112eb91bc5aa2e3c98381de382234df6c5fa` | — |

### V2 物理目录：AI问题解决Canvas（40）

| V3 精确相对路径（相对于本节目录） | Git blob SHA | 仅机械风险标记 |
|---|---|---|
| `121_Agency_Control.canvas` | `1a20a3a0a3652be1b46ebc58a8f2888d812e4275` | — |
| `278_USER_TO_SOCIETY/278_USER_TO_SOCIETY_教学地图.canvas` | `6a0a6c5234c027c8491e8ba8b4d950889c8656f5` | — |
| `278_USER_TO_SOCIETY/USER_TO_SOCIETY_最终总图.canvas` | `54aaed8e97260d63ee941f5df8d7937d267f64a8` | — |
| `674-308_工地恋歌与赛博小说_R1-R4_联合Canvas.canvas` | `bba55aa246340582c07d1d67a94d73d1d212d4a6` | — |
| `AI漫剧成熟工作流复现_学习总图_20261014.canvas` | `54700b7cbea4bb380aa8cc54ffe880eac2883630` | — |
| `AI问题解决总图_L1.canvas` | `0073e98eea9bef75ff070f9227679ebb836eff06` | — |
| `C_控制与对齐_L2.canvas` | `760fdf7a58fff556a1db07d6d18ed936c69984f0` | — |
| `E_评价_122_REAL_EVAL.canvas` | `8a48463a4b9e6b26be20ac8eaa2749505de77a62` | — |
| `F_工业与生产_L2.canvas` | `f4c11ccb634e1d75f03dc685b8199ea91af23644` | — |
| `主观感受_第三解释路线_四轮中控台.canvas` | `57e0f2ed61f15cdcc68f72adfabf21f0026a93b2` | — |
| `五行十元研究/R2_感受模型影响面盘点_20261007.canvas` | `db079af7d717b329c5e44b208242d314d61b0e9b` | — |
| `五行十元研究/R5_五行与中国传统理论网络.canvas` | `b3e6086466130835d65b328012f0df126bc774ce` | — |
| `五行十元研究/R6.1_现代概念是什么与十元位置.canvas` | `1079585913707dd9510d8d7767cb62675e483e18` | — |
| `五行十元研究/R6.2_十元映射理论核心纠偏.canvas` | `1849b2c10905cce45a39387edcce0db55c094f2b` | — |
| `五行十元研究/R6_五行与现代关系系统网络理论.canvas` | `cd194988026444769ddf209b8607dce7ce2644e2` | — |
| `五行十元研究/R7_五行到十元来源审计.canvas` | `da19cb21933fdecc46ad480808cfab1436db3289` | — |
| `五行十元研究/R8_最终理论定位与验证边界.canvas` | `156f0401aa08d9edac170bf4515c52299acfcbef` | — |
| `五行十元研究/五行十元研究总图_L1.canvas` | `a5f2b24a885b5346bac570a11507b623c8414745` | — |
| `五行十元研究/十元审美构成研究/R1_审美变量与实验语法冻结.canvas` | `fadb41c8c043a9eed715a67aa9ddca2d5a3f0443` | — |
| `五行十元研究/十元审美构成研究/R2_同型统一与关系对折最小实验.canvas` | `e9b809a6a330af1335d0dc877936a6b7dc950a5c` | — |
| `五行十元研究/十元审美构成研究/R3_动态链魅力实验协议.canvas` | `6a694819be95b7fbe2de5e4d48ca39bcb2794af0` | — |
| `五行十元研究/十元审美构成研究/十元审美构成研究_L1.canvas` | `dd5453ffe984ea846f5d49ec686dc5874abfbd86` | — |
| `五行十元研究/现代理论与十元/R1_十元映射链的现代身份.canvas` | `b741a2e33e3387c559d2e7904bd00d4039b4f2f1` | — |
| `五行十元研究/现代理论与十元/R2.1_五轴跨领域结构保持.canvas` | `4aa8b2a5dfe1fbdc7bd885e1b16380b1295aeb84` | — |
| `五行十元研究/现代理论与十元/R2_结构保持判据.canvas` | `827bcdfa0d5f66114ec68e51e364af9854ad5fc9` | — |
| `创作意图结构化研究_L1.canvas` | `c939f1d7f054352b95fc78e04602dd2277047f31` | — |
| `创作意图论文_大白话教学总图_L1.canvas` | `4d30669bcb8dfa9f1367c9eb3eef9f56d843ae18` | — |
| `十元现代理论定位研究_L1.canvas` | `814b903691fe8756d3db29f7a85ba3dc3acfb379` | — |
| `四主问题_CDEF/C_控制与对齐.canvas` | `99de8e788a21e9e4a96fe1a71a41dbed7240f48d` | — |
| `四主问题_CDEF/D_121_Agency_Control.canvas` | `c2df27b3fd0224aa2563ef5a6a37c902c095540e` | — |
| `四主问题_CDEF/E_122_REAL_EVAL.canvas` | `37b2239005c74fd9060e849955a5595e88ac285b` | — |
| `四主问题与社会映射/SOCIAL_TO_US_社会到我们_学习与吸收.canvas` | `d207446ee34ad0a7189ba8a06d1319abe8472d4f` | — |
| `四主问题与社会映射/US_TO_SOCIAL_我们到社会_贡献与验证.canvas` | `0ad571548515b86daa196846a79cda8039ab4462` | — |
| `我的方向地图_L1.canvas` | `665ac233dca2eb53fa0a0330b8ef93ce4ed504a4` | — |
| `论文候选方向_L1.canvas` | `50f97517ab169787187423b5ebb98b4717c40cd7` | — |
| `论文同辈研究地图_L1.canvas` | `0444e5937e54d62113a8c28d59ab99ac8f205aeb` | — |
| `论文外部灵感_Camera中控台.canvas` | `ec2376bf7520cb2e6ef463c4a4c68dc01b846814` | — |
| `论文方向3_v2_十元映射模型_L1.canvas` | `635d2609bdf29e2b38cedc3d9d6a5da4efa284e4` | — |
| `论文知识主图_L1.canvas` | `58ff4fa9e0bc456543f1ce62c7b21debfd97bfb5` | — |
| `论文问题系统_L1.canvas` | `3fd0dc61172ff7fc7e363ecc6829628b770c2eec` | — |

### V2 物理目录：05-银矿库（16）

| V3 精确相对路径（相对于本节目录） | Git blob SHA | 仅机械风险标记 |
|---|---|---|
| `五大主题仓库/01-命运 xz+nz/命运主题电影可视化.canvas` | `66d0db31a845110d4e55ef76bcaf3e4f13edf0d7` | — |
| `五大主题仓库/02-时间 xn+z/时间主题电影分析.canvas` | `23a7412bebb352ff275160fdbaa4b662c9fe8d58` | — |
| `五大主题仓库/03-因果 zx+nx/因果主题电影可视化.canvas` | `0c7b935e73f3f5b813f2b0b696ea41c84b0f96bd` | — |
| `五大主题仓库/04-本体 zn+x/本体主题电影可视化.canvas` | `e8fe8d8babc4a7ad8aa2be9057af8e70f8fa169b` | — |
| `五大主题仓库/05-空间 x并z+n/空间主题电影可视化.canvas` | `c1362025e1f48424876fa53f27049ed8d7deab99` | — |
| `角色库/发型库总表/女性发型库_总索引.canvas` | `95b21b9eeb90ec85443d96f5e071ea6251aa566e` | — |
| `角色库/发型库总表/女性发型库总表.canvas` | `997c71db1521206af3050a7f325be6b0b1e56018` | — |
| `角色库/发型库总表/女性发型库总表_主要类型真实参考批次02.canvas` | `ac43845b62e4a9ab9ccd14a01bba3955e459a927` | — |
| `角色库/发型库总表/女性发型库总表_偏好方向批次07_长款Hush轻狼尾.canvas` | `8ab7d95f67a3d41c4d6434fc2e8db5f57898f62b` | — |
| `角色库/发型库总表/女性发型库总表_定向配图批次06.canvas` | `97886f9a0833f18c9ea677b94fc7214ee99e92e0` | — |
| `角色库/发型库总表/女性发型库总表_本地配图证据批次03.canvas` | `eaf440737374a111a99763a45e7e9c24e4959cd8` | — |
| `角色库/发型库总表/女性发型库总表_本地配图证据批次04.canvas` | `2aae3242844d45c68302775b415a6f47a8b94aea` | — |
| `角色库/发型库总表/女性发型库总表_真实网络参考子型批次01.canvas` | `8da6dc5c7b49e68c8e3587deb9b0cabcbb40617c` | — |
| `角色库/发型库总表/高质量中国女性发型人像图源池.canvas` | `bb5d2e8b9fe1033c80aa64e89434f2b1768429cb` | — |
| `角色库的/比例风格库/角色比例风格谱系.canvas` | `fc09bfad0d4926f52b20ed7101e03038888acffa` | — |
| `设计语法库_书籍封面/书籍封面设计语法.canvas` | `98cc47d5d9a64be70216abd7ac4e0248dc6d92fa` | — |

### V2 物理目录：15-总思路（15）

| V3 精确相对路径（相对于本节目录） | Git blob SHA | 仅机械风险标记 |
|---|---|---|
| `72小时现金流救急_状态树_20261120.canvas` | `b58ed92f1eb337a2866ecf4a823a5a8527e0bb15` | — |
| `BOSS求职.canvas` | `1b07b11a3221dabfb6713c974970bdfc5bb6cfde` | — |
| `BOSS求职方向与岗位线索.canvas` | `7cd7d93550172ea45db9e65866681d4eea331a81` | — |
| `世界观设计_社会组织与地点体量树_小说电影对比.canvas` | `3f980aa48e45feb4c21818c74e6b692eaa800f88` | — |
| `就业.canvas` | `5d2b1c257f0433008aac72be3c2d430f150c4b40` | — |
| `已看电影_GES世界体量与故事构成_15片研究.canvas` | `d680f358293a792b46881bef1a7c3c3d64ad2a7b` | — |
| `总思路.canvas` | `43738a7a951cef80bac6c52baf337bd2ba97051e` | — |
| `想睡觉_15点发散.canvas` | `edf15135cd0373ce0b3099d67265b1989e2ed30b` | — |
| `未命名 1/中心发散_十元标注_灰紫青机械生命.canvas` | `61bb77771f2f102e2d47a5dea35764fcdbd0c0f4` | — |
| `未命名 1/中心发散_十元标注_灰紫青机械生命_R1-R3参考图版.canvas` | `a543816818f515d56c5d66cc4ec7d1bc690354a4` | — |
| `睡觉.canvas` | `f3e2055c624a2c2bc08be84c7a8d37e802862967` | — |
| `视频生成管理_LibTV_ComfyUI_Spool_R2_总览_20261122.canvas` | `2bb19aa7a498d7efb597d855e28f480add87322d` | — |
| `青山_R24_全组织世界体量树_思维导图.canvas` | `6246fc78651bb921c3e86061adc8cf1e424ec708` | — |
| `青山_R25_人物组织关系_阶段思维导图.canvas` | `f58c9e6ece7495b92bd7782045914cac39369957` | — |
| `青山_R26_人物组织关系_阶段总图.canvas` | `11f41bb310d7d2a5a4d1c6ece4af6f1e6167b10a` | — |

### V2 物理目录：013_AI用素材库（11）

| V3 精确相对路径（相对于本节目录） | Git blob SHA | 仅机械风险标记 |
|---|---|---|
| `06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_64题材完全节点化总览.canvas` | `f1298325f9c5ec8439dc94e8a48632b3d61f897a` | — |
| `06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_A_恋爱与关系.canvas` | `5aa20d7aa9e4307332be4086caf4db859c4a00cf` | — |
| `06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_B_身份阶级与社会位置.canvas` | `ebdfdd0c1b170d3a3fe75fd005a913a57c220fbf` | — |
| `06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_B_身份阶级与社会位置_视觉总览.canvas` | `d10ff3f3e223a31089ced45c61cc75411c48fe70` | — |
| `06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_C_命运改写与信息优势.canvas` | `3425dbebdda6c66898a1113054fc5007a1ea4108` | — |
| `06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_D_能力成长战斗与竞争.canvas` | `372accb571d9bcecc48a9c81f1df39706fbe6c9d` | — |
| `06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_E_悬疑犯罪与危险.canvas` | `69d32591ff80451ecff7867f021866343ac33e04` | — |
| `06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_F_家庭日常与疗愈.canvas` | `321cdc66df5b38b46d9008f2cd0079e99c14a8e9` | — |
| `06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_G_执念控制与危险关系.canvas` | `e12eb5182e6d25ba5f44571da8ea9a2c8c3ead4f` | — |
| `06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_H_职业现实与行业.canvas` | `a969273adfb2c632c5b4fe3e36cc6a0f382fe8c3` | — |
| `06B_韩漫题材对象行为库_十元分析版/韩漫题材对象行为库_十元分析总览.canvas` | `727ce599107c46aed8c69f223692a707bc728be3` | — |

### V2 物理目录：07-Codex大脑库（8）

| V3 精确相对路径（相对于本节目录） | Git blob SHA | 仅机械风险标记 |
|---|---|---|
| `Hirayasumi_is-a漫画名词素材库_试作.canvas` | `4c5a6855720ed3c28e89d9f564b5c6e868d36484` | — |
| `_brain-map/sub-F12素材.canvas` | `c9a809bf55af70cda8ab369d5e5731ae756f96c0` | — |
| `_brain-map/sub-五大主题.canvas` | `e317f4d9e60c92b19f10b825795c988fb396d208` | — |
| `_brain-map/sub-十元语义.canvas` | `752b67cfb6bfb5b2425d54d910a120f03089590a` | — |
| `_brain-map/sub-待删减.canvas` | `e6b38b42f54f67a72683b9f47db35c934db847d8` | — |
| `_brain-map/sub-母型.canvas` | `a4e1a10c8c1b7e8908b8bf1bec9936ca0f8266f8` | — |
| `_brain-map/ten-yuan-root.canvas` | `36f437c44966704600f16462e40fa8cfb71ebc20` | — |
| `skills/vision-scale/通用视野系统.canvas` | `2c8c17564f4300c6d85be6439ca97ac05288cd9e` | — |

### V2 物理目录：10-创作（6）

| V3 精确相对路径（相对于本节目录） | Git blob SHA | 仅机械风险标记 |
|---|---|---|
| `00_AI漫剧_一级选题总Canvas.canvas` | `c7b43fc1ab2c879ff78bb429b4c9895ffef01dcb` | — |
| `二手书店的时间信封/00_项目总览.canvas` | `092ec5415f63031194dec1111e7e31311cae53de` | — |
| `二手书店的时间信封/信封发散树.canvas` | `e7770656b19893f26547d5df557f6ea8d99ee17c` | — |
| `二手书店的时间信封/导出/TimeEnvelope_B_Music_Canvas.canvas` | `911c93c8fd00481d193825dbaf0a233dbbb5a39c` | — |
| `二手书店的时间信封/当前工作区_首批/90_历史参考/人物十元主题发散树.canvas` | `a4bccecef877f714616df6c24ee932ed6c6dd42d` | — |
| `创作模板库/本体类故事库/本体类发散树.canvas` | `0a4643c7e1e97ceeb51ee0e6b4467ae684d46db0` | — |

### V2 物理目录：02_给我用的知识凝结库（4）

| V3 精确相对路径（相对于本节目录） | Git blob SHA | 仅机械风险标记 |
|---|---|---|
| `01_动态链条/00_动态链条总控_零件关系与完成度.canvas` | `ff5607f97913badf8186b4df8ddbca0e0ef55ed8` | — |
| `01_动态链条/00_十元链电影卡片.canvas` | `9af76a278f0f9da0478a28278d864b6dc3471fb6` | — |
| `01_动态链条/01_十元故事三级构成_图形横纵分幕视听.canvas` | `4cb7478679653322482babe29fa15a38c9d80db7` | — |
| `01_动态链条/02_主题与人物关系分析.canvas` | `919cbc4becf29ee91ae1ea685469e8a235bfcc58` | — |

### V2 物理目录：01-十元系统（3）

| V3 精确相对路径（相对于本节目录） | Git blob SHA | 仅机械风险标记 |
|---|---|---|
| `00_问题系统/十元问题系统.canvas` | `56d55383c0923d54addde9fdfcb64ad68fd6e12f` | — |
| `00_问题系统/历史冻结/十元问题系统_v1.0_感受迁移前_20261007.canvas` | `11943397d5557a2c029c3f1b00cf19982d823474` | 历史路径候选 |
| `03-十元准度卡/03-74思考准度卡.canvas` | `3de83ff85e7ac12f8ab5ba009490613693a88326` | — |

### V2 物理目录：00-中枢索引（2）

| V3 精确相对路径（相对于本节目录） | Git blob SHA | 仅机械风险标记 |
|---|---|---|
| `AI文件权力与任务总览.canvas` | `ab533014db99c996808255bea95f94451c6aa724` | — |
| `Vault可视化总览.canvas` | `eb6a677c33b880adb8f50605f0381d43c0aa5077` | — |

### V2 物理目录：_收件箱（2）

| V3 精确相对路径（相对于本节目录） | Git blob SHA | 仅机械风险标记 |
|---|---|---|
| `1.canvas` | `7d937e641943e83da2f8b48ed3edf24599ae4c66` | — |
| `个人状态.canvas` | `27da6620f042a4c18ccd000e2d2a7c3fb5ab5f38` | — |

### V2 物理目录：02-五大主题（1）

| V3 精确相对路径（相对于本节目录） | Git blob SHA | 仅机械风险标记 |
|---|---|---|
| `电影主题研究/五维主题感受词库_V1.canvas` | `49de72c0ed6d9cb4659b1d2390de83943f1a3624` | — |

### V2 物理目录：16 素材（1）

| V3 精确相对路径（相对于本节目录） | Git blob SHA | 仅机械风险标记 |
|---|---|---|
| `美少女身体穿搭分析.canvas` | `d4a896dbb5e74cc756ea19231a165079ad65d2ee` | — |

### V2 物理目录：二手书店的时间信封（1）

| V3 精确相对路径（相对于本节目录） | Git blob SHA | 仅机械风险标记 |
|---|---|---|
| `00_总览/时间信封.canvas` | `e964f7adfca7951dd7cea53e22d545670c5039f6` | — |

### V2 物理目录：青山库_十元版（1）

| V3 精确相对路径（相对于本节目录） | Git blob SHA | 仅机械风险标记 |
|---|---|---|
| `问题状态总树.canvas` | `081dcc16f1a0de92da99c265191cf9591a851813` | — |
<!-- CANVAS-LOCATOR-END -->


## Canvas V4 节点定位增量｜2026-12-09 R01
<!-- CANVAS-V4-BATCH-01 -->

来源 main `34a54e5651bb4b6ef19102d62b57adf21381dead`；物理快照456张。精确路径、返回URL、blob及JSON一致才登记。工单编号仅为节点原文引用，非正式归属；未见明确父关系保持 UNKNOWN_PARENT。原图、理论、颜色、目录均不修改；本地UI未验。

### `01-十元系统/00_问题系统/十元问题系统.canvas`
- blob `56d55383c0923d54addde9fdfcb64ad68fd6e12f`；24节点/25边；重复ID 0；悬空边 0。
- V4 IDs：`G0`、`LANE-A`、`G1`、`Q-FEEL-001`、`G2`、`Q-AXIS-002`、`G6`、`Q-MEDIA-001`、`G5`、`Q-DSL-002`、`G7`、`Q-GEN-002`、`LANE-B`、`G3`、`Q-REL-002`、`G4`、`Q-DYN-002`、`LANE-C`、`G8`、`Q-SYS-002`、`EVIDENCE`、`ORDER`、`LEGACY`、`APP_FILM_GOAL_Z_ROUTE`。
- 原文工单引用：无（UNKNOWN_OWNER）。

### `01-十元系统/00_问题系统/历史冻结/十元问题系统_v1.0_感受迁移前_20261007.canvas`
- blob `11943397d5557a2c029c3f1b00cf19982d823474`；37节点/41边；重复ID 0；悬空边 0。
- V4 IDs：`G0`、`G1`、`G2`、`G3`、`G4`、`G5`、`G6`、`G7`、`G8`、`Q-TEN-001`、`Q-AXIS-001`、`Q-REL-001`、`Q-DYN-001`、`Q-DSL-001`、`Q-VIS-001`、`Q-GEN-001`、`Q-SYS-001`、`Q-TEN-001.1`、`Q-TEN-001.2`、`Q-AXIS-001.1`、`Q-REL-001.1`、`Q-REL-001.2`、`Q-REL-001.3`、`Q-DYN-001.1`、`Q-DYN-001.2`、`Q-DSL-001.1`、`Q-DSL-001.2`、`Q-VIS-001.1`、`Q-VIS-001.2`、`Q-VIS-001.3`、`Q-VIS-001.4`、`Q-GEN-001.1`、`Q-GEN-001.2`、`Q-GEN-001.3`、`Q-SYS-001.1`、`Q-SYS-001.2`、`LEGEND`。
- 原文工单引用：无（UNKNOWN_OWNER）。

### `01-十元系统/03-十元准度卡/03-74思考准度卡.canvas`
- blob `3de83ff85e7ac12f8ab5ba009490613693a88326`；4节点/1边；重复ID 0；悬空边 0。
- V4 IDs：`e427beddf67d6fea`、`3c5c3841e9b3ef91`、`7a99091540f0d6ec`、`b2245f9d174b366d`。
- 原文工单引用：无（UNKNOWN_OWNER）。

### `00-中枢索引/AI文件权力与任务总览.canvas`
- blob `ab533014db99c996808255bea95f94451c6aa724`；44节点/26边；重复ID 0；悬空边 0。
- V4 IDs：`title`、`l0-label`、`agents`、`l1-label`、`theory-hub`、`theory-gate`、`chain-hub`、`chain-gate`、`l2-label`、`info-index`、`accuracy-index`、`relation-card-index`、`relation-table`、`canon-index`、`l3-label`、`authority-map`、`main-index`、`brain-index`、`governance-table`、`audit-index`、`l4-label`、`theory-ledger`、`chain-ledger`、`chain-index`、`evidence-note`、`archive-note`、`task-title`、`task-chain`、`task-audit`、`task-ontology`、`task-validate`、`task-compile`、`write-chain`、`write-audit`、`write-ontology`、`write-validate`、`write-compile`、`risk-path`、`risk-old-map`、`paused-canvas`、`final-rule`、`theory-directory-index`、`theory-directory-status`、`supplement-digest`。
- 原文工单引用：无（UNKNOWN_OWNER）。

### `00-中枢索引/Vault可视化总览.canvas`
- blob `eb6a677c33b880adb8f50605f0381d43c0aa5077`；11节点/6边；重复ID 0；悬空边 0。
- V4 IDs：`visual`、`center`、`theme`、`theory`、`archive`、`rule`、`f12`、`mine`、`ai-brief`、`brain`、`anime`。
- 原文工单引用：无（UNKNOWN_OWNER）。

### `青山库_十元版/问题状态总树.canvas`
- blob `081dcc16f1a0de92da99c265191cf9591a851813`；25节点/28边；重复ID 0；悬空边 0。
- V4 IDs：`root`、`p`、`s`、`l`、`r`、`match`、`evt`、`history`、`chain`、`local`、`qsautohub20261128`、`qsautocore20261128`、`qsautostatus20261128`、`qsauto_a01`、`qsauto_a02`、`qsauto_a03`、`qsauto_a04`、`qsauto_a05`、`qsauto_a06`、`qsauto_a07`、`qsauto_a08`、`qsauto_a09`、`qsauto_a10`、`qs_scale_tree_20261130`、`qsrole152screen20261201`。
- 原文工单引用：p→674-354；local→674-342。

本批 6/6；全库尚未登记V4 450 张。失败：无。
<!-- CANVAS-V4-BATCH-01-END -->


## Canvas V4 节点定位增量｜2026-12-09 R02
<!-- CANVAS-V4-BATCH-02 -->

来源 main `34a54e5651bb4b6ef19102d62b57adf21381dead`；继承 R01 校验与只读边界。工单原文引用不是归属裁决。

### `黎黎隆项目/00_总览/674总览.canvas`
- blob `27350ee9c142c76dc58e855dd21c31da2e496484`；8节点/3边；重复ID 0；悬空边 0。
- V4 IDs：`root`、`title`、`project`、`b`、`h3`、`status`、`need`、`rule`。
- 原文工单引用：status→674-116/674-286/674-282/674-298/674-356/674-27/674-291/674-341/674-4/674-293/674-148/674-342/674-3/674-355/674-76/674-276/674-359；need→674-173/674-154。

### `黎黎隆项目/00_总览/角色代理.canvas`
- blob `fdcffee14772c609bd7f00c56a718a74344ad279`；69节点/74边；重复ID 0；悬空边 0。
- V4 IDs：`az_root`、`z_l1`、`z_l2`、`z_l3`、`d_l1`、`d_l2`、`d_l3`、`h3_ready`、`crop_path`、`prod_path`、`asset_154`、`review_173`、`rework_125`、`pools`、`user_nx`、`cand_xn`、`verify`、`xn_lock`、`base`、`gap_next`、`role_warehouse_index_20261008`、`role_warehouse_entry_20261008`、`role_warehouse_base_20261008`、`face_ratio_root_20261109`、`face_ratio_ten_20261109`、`face_ratio_mix_20261109`、`face_ratio_test_20261109`、`face_ratio_review_20261109`、`face_ratio_spec_file_20261109`、`fg_fg_s01_20261109`、`fg_fg_s02_20261109`、`fg_fg_s03_20261109`、`fg_fg_s04_20261109`、`fg_fg_s05_20261109`、`fg_fg_s06_20261109`、`fg_fg_s07_20261109`、`fg_fg_s08_20261109`、`fg_fg_s09_20261109`、`fg_fg_s10_20261109`、`fg_fg_s11_20261109`、`fg_fg_s12_20261109`、`fg_fg_s13_20261109`、`fg_fg_s14_20261109`、`fg_tree_file_20261109`、`fg_keyboard_leaf_01_20261109`、`fg_keyboard_leaf_02_20261109`、`fg_keyboard_leaf_03_20261109`、`fg_keyboard_leaf_04_20261109`、`fg_keyboard_leaf_05_20261109`、`fg_keyboard_leaf_06_20261109`、`fg_keyboard_leaf_07_20261109`、`fg_keyboard_leaf_08_20261109`、`fg_keyboard_leaf_09_20261109`、`fg_keyboard_leaf_10_20261109`、`fg_keyboard_leaf_11_20261109`、`fg_keyboard_leaf_12_20261109`、`fg_keyboard_leaf_13_20261109`、`fg_keyboard_leaf_14_20261109`、`ag11_keyboard_reading_root_20261109`、`ag11_keyboard_q_20261109`、`ag11_keyboard_w_20261109`、`ag11_keyboard_e_20261109`、`ag11_keyboard_r_20261109`、`ag11_keyboard_t_20261109`、`ag11_keyboard_y_20261109`、`ag11_keyboard_u_20261109`、`ag11_keyboard_i_20261109`、`ag11_keyboard_index_file_20261109`、`l1_avatar_diversity_skill_20261129`。
- 原文工单引用：az_root→674-282/674-154；z_l1→674-173；z_l2→674-173；z_l3→674-173；crop_path→674-154；prod_path→674-154；asset_154→674-154；review_173→674-173；rework_125→674-125；face_ratio_root_20261109→674-331；ag11_keyboard_i_20261109→674-173；l1_avatar_diversity_skill_20261129→674-259/674-282/674-293/674-173/674-125。

### `黎黎隆项目/00_总览/黎黎隆问题系统.canvas`
- blob `4876297022086f9327b672c06eebd25c9426da6a`；9节点/4边；重复ID 0；悬空边 0。
- V4 IDs：`root`、`goal`、`subgoals`、`progress`、`nx`、`next`、`home`、`backend`、`rule`。
- 原文工单引用：无（UNKNOWN_OWNER）。

### `02_给我用的知识凝结库/01_动态链条/00_动态链条总控_零件关系与完成度.canvas`
- blob `ff5607f97913badf8186b4df8ddbca0e0ef55ed8`；50节点/25边；重复ID 0；悬空边 0。
- V4 IDs：`center`、`canonical`、`relation_comp`、`chain_core`、`hv`、`evaluator`、`classic`、`five_axis`、`style`、`relation_visual`、`visual_ops`、`auditor`、`dsl`、`world`、`lililong`、`archive`、`legend`、`topology_v1_gallery`、`topology_v1_intro`、`topology_v1_T01`、`topology_v1_T02`、`topology_v1_T03`、`topology_v1_T04`、`topology_v1_T05`、`topology_v1_T06`、`topology_v1_T07`、`topology_v1_T08`、`topology_v1_T09`、`topology_v1_T10`、`topology_v1_T11`、`topology_v1_T12`、`topology_v1_pipeline`、`topology_v1_five_head`、`topology_v1_five_classes`、`topology_v1_five_assignment`、`topology_v1_film_head`、`topology_v1_film_T01`、`topology_v1_film_T02`、`topology_v1_film_T03`、`topology_v1_film_T04`、`topology_v1_film_T05`、`topology_v1_film_T06`、`topology_v1_film_T07`、`topology_v1_film_T08`、`topology_v1_film_T09`、`topology_v1_film_T10`、`topology_v1_film_T11`、`topology_v1_film_T12`、`topology_v1_five_close`、`topology_v1_three_classes`。
- 原文工单引用：无（UNKNOWN_OWNER）。

### `02_给我用的知识凝结库/01_动态链条/00_十元链电影卡片.canvas`
- blob `9af76a278f0f9da0478a28278d864b6dc3471fb6`；118节点/55边；重复ID 0；悬空边 0。
- V4 IDs：`GROUP_TENYUAN_MOVIE_CASES`、`TENYUAN_MOVIE_CASES_INDEX`、`REL_MOTHER_CARD_01_DOUBLE_COMPLEMENT`、`REL_MOTHER_CARD_02_RECURSIVE_COMPLEMENT`、`REL_MOTHER_CARD_03_KE_BU_SHENG`、`REL_MOTHER_CARD_04_LATENT_COMPLEMENT_RELEASE`、`REL_MOTHER_CARD_05_DUAL_BRIDGE_LOVELETTER`、`REL_MOTHER_CARD_06_YOUR_NAME_RETRO_RESCUE`、`REL_MOTHER_CARD_07_TRUMAN_WORLD_SHELL_EXIT`、`TENYUAN_FILM_WATCH007_TOKYO_GODFATHERS_2003`、`TENYUAN_FILM_WATCH005_GROUNDHOG_DAY_1993`、`TENYUAN_FILM_WATCH011_MILLENNIUM_ACTRESS_SOUL_2001`、`TENYUAN_FILM_WATCH027_CUCKOOS_NEST_SOUL_1975`、`TENYUAN_FILM_WATCH026_TRAIN_TO_BUSAN_2016`、`TENYUAN_FILM_WATCH029_AMERICAN_PSYCHO_2000`、`TENYUAN_FILM_WATCH014_BEFORE_SUNRISE_1995`、`TENYUAN_FILM_WATCH020_DOCTOR_ZHIVAGO_1965`、`THEME_ZONE_TIME`、`THEME_ZONE_ONTOLOGY`、`THEME_ZONE_SPACE`、`TENYUAN_FILM_CAUSALITY_NOTE`、`THEME_ZONE_CAUSALITY`、`THEME_ZONE_FATE`、`TENYUAN_FILM_WATCH013_SHAWSHANK_REDEMPTION_1994`、`GROUP_FILM_CLASSIFICATION_THINKING`、`FILM_CLASSIFICATION_HUB_HEADER`、`FILM_CLASS_G_A`、`FILM_CLASS_A_THEME`、`FILM_CLASS_A_CHARACTER`、`FILM_CLASS_A_THEME_DUAL`、`FILM_CLASS_A_DUAL_LAYER`、`FILM_CLASS_G_B`、`FILM_CLASS_B_THREE`、`FILM_CLASS_B_TRIANGLE`、`FILM_CLASS_B_BRIDGE`、`FILM_CLASS_B_OTHER`、`FILM_CLASS_G_C`、`FILM_CLASS_C_EQUAL`、`FILM_CLASS_C_AGAINST`、`FILM_CLASS_C_ALIGN`、`FILM_CLASS_C_TRANSFORM`、`FILM_CLASS_G_D`、`FILM_CLASS_D_SCOPE`、`FILM_CLASS_D_TEST`、`FILM_CLASS_D_EXAMPLES`、`TENYUAN_FILM_WATCH004_INTERSTELLAR_2014`、`TENCHAIN_UNIFIED_CENTER`、`TENCHAIN_UNIFIED_NORTH`、`TENCHAIN_UNIFIED_EAST`、`TENCHAIN_UNIFIED_HUB`、`TENCHAIN_NORTH_HEAD`、`TENCHAIN_METHOD_L1`、`TENCHAIN_METHOD_L2`、`TENCHAIN_METHOD_L3`、`TENCHAIN_NORTH_STATE`、`TENCHAIN_NORTH_EVIDENCE`、`TENCHAIN_NORTH_OWNER`、`TENCHAIN_NORTH_LANES`、`TENCHAIN_NORTH_GATES`、`TENCHAIN_EAST_HEAD`、`TENCHAIN_EAST_NODE`、`TENCHAIN_EAST_CHAIN`、`TENCHAIN_EAST_AUDIT`、`TENCHAIN_topology_v1_T01`、`TENCHAIN_topology_v1_T02`、`TENCHAIN_topology_v1_T03`、`TENCHAIN_topology_v1_T04`、`TENCHAIN_topology_v1_T05`、`TENCHAIN_topology_v1_T06`、`TENCHAIN_topology_v1_T07`、`TENCHAIN_topology_v1_T08`、`TENCHAIN_topology_v1_T09`、`TENCHAIN_topology_v1_T10`、`TENCHAIN_topology_v1_T11`、`TENCHAIN_topology_v1_T12`、`TENCHAIN_EAST_END`、`TENYUAN_FILM_WATCH024_DEAD_POETS_SOCIETY_1989`、`TENYUAN_FILM_EDGERUNNERS_S1_AG09_2022`、`TENYUAN_FILM_WATCH006_PREDESTINATION_2014`、`TENCHAIN_MAIN_THEME_GROUP_TIME`、`TENCHAIN_MAIN_THEME_GROUP_ONTOLOGY`、`TENCHAIN_MAIN_THEME_GROUP_SPACE`、`TENCHAIN_MAIN_THEME_GROUP_CAUSALITY`、`TENCHAIN_MAIN_THEME_GROUP_FATE`、`TENCHAIN_MAIN_THEME_GROUP_PENDING`、`TENYUAN_FILM_WATCH012_BOUQUET_2021`、`TENYUAN_FILM_WATCH022_SPIRITED_AWAY_2001`、`TENYUAN_FILM_WATCH019_RASHOMON_1950`、`TENYUAN_NEW100_R01_INDEX`、`TENYUAN_NEW_R01_C25_MONSTER_2023`、`TENYUAN_NEW_R01_C26_A_SUN_2019`、`TENYUAN_NEW_R01_C27_MAY_DECEMBER_2023`、`TENYUAN_NEW_R01_C28_JOURNEY_WEST_2021`、`TENYUAN_NEW_R01_C32_NOMADLAND_2020`、`TENYUAN_NEW_R01_C33_PASSENGERS_NIGHT_2022`、`TENYUAN_NEW_R01_C30_WHEEL_FORTUNE_2021`、`TENYUAN_NEW_R01_C31_ONLY_RIVER_2023`、`TENYUAN_NEW_R01_C24_ROBOT_DREAMS_2023`、`TENYUAN_NEW_R01_C29_STILL_TOMORROW_2023`、`TENYUAN_NEW100_R02_INDEX`、`TENYUAN_NEW_R02_C34_HOLDOVERS_2023`、`TENYUAN_NEW_R02_C43_SACRED_FIG_2024`、`TENYUAN_NEW_R02_C36_WILD_ROBOT_2024`、`TENYUAN_NEW_R02_C38_DIFFERENT_MAN_2024`、`TENYUAN_NEW_R02_C39_SUBSTANCE_2024`、`TENYUAN_NEW_R02_C40_TIME_STILL_TURNS_PAGES_2023`、`TENYUAN_NEW_R02_C37_TEACHERS_LOUNGE_2023`、`TENYUAN_NEW_R02_C35_CLOSE_2022`、`TENYUAN_NEW_R02_C41_LAST_DANCE_2024`、`TENYUAN_NEW_R02_C42_HER_STORY_2024`、`TENYUAN_NEW_R03_C44_QUIET_GIRL_2022`、`TENYUAN_NEW_R03_C45_YUMA_COUNTY_2023`、`TENYUAN_NEW_R03_C46_THE_GUILTY_2018`、`TENYUAN_NEW_R03_C47_THE_FAREWELL_2019`、`TENYUAN_NEW_R03_C48_THE_VAST_OF_NIGHT_2019`、`TENYUAN_NEW_R03_C49_DROSTE_2020`、`TENYUAN_NEW_R03_C50_MAN_FROM_EARTH_2007`、`TENYUAN_NEW_R03_C51_THE_INFINITE_MAN_2014`。
- 原文工单引用：TENCHAIN_NORTH_HEAD→674-105；TENCHAIN_NORTH_OWNER→674-105/674-324。

### `02_给我用的知识凝结库/01_动态链条/01_十元故事三级构成_图形横纵分幕视听.canvas`
- blob `4cb7478679653322482babe29fa15a38c9d80db7`；204节点/62边；重复ID 0；悬空边 0。
- V4 IDs：`G_01`、`intro`、`L1`、`L2`、`L3`、`create_path`、`study_path`、`G_02`、`topo_head`、`topo_T01`、`topo_T02`、`topo_T03`、`topo_T04`、`topo_T05`、`topo_T06`、`topo_T07`、`topo_T08`、`topo_T09`、`topo_T10`、`topo_T11`、`topo_T12`、`topo_footer`、`G_03`、`r3_head`、`r3_diagram`、`event_ep201`、`event_ep202`、`event_ep303`、`event_ep304`、`r3_checks`、`r3_caption`、`G_04`、`mapping_head`、`map_ep201`、`map_ep202`、`map_ep303`、`map_ep304`、`mapping_review`、`G_05`、`round_head`、`round_R4`、`round_R5`、`round_R6`、`round_R7`、`round_R8`、`round_foot`、`G_R4`、`R4_header`、`R4_A02-C01`、`R4_A02-C02`、`R4_A03-C03`、`R4_A03-C04`、`R4_footer`、`G_R5`、`R5_head`、`R5_PIANIST`、`R5_LOVELETTER`、`R5_foot`、`G_A_ANCESTOR_01`、`A_NOTE`、`A_MAIN_VERTICAL`、`A_L1`、`A_SYMBOL`、`A_COMPARE`、`A_CARD_31`、`A_CARD_33`、`A_CARD_35`、`A_CARD_BRIDGE`、`A_FOOTER`、`G_MOVIEDB_01`、`MOVIEDB_HEAD`、`MOVIEDB_MAP`、`MOVIEDB_NARRATIVE`、`MOVIEDB_VISUAL`、`MOVIEDB_SEARCH`、`MOVIEDB_FOOT`、`G_R6_FILM`、`R6_TOP`、`R6_FILM_0`、`R6_FILM_1`、`R6_FILM_2`、`DB_C1_GROUP`、`DB_C1_TOP`、`DB_C1_1`、`DB_C1_2`、`DB_C1_3`、`DB_C1_4`、`DB_C1_5`、`DB_C1_6`、`DB_C1_7`、`DB_C1_8`、`DB_C1_FOOT`、`DB_C2_GROUP`、`DB_C2_HEAD`、`DB_C2_MAP`、`DB_C2_MND`、`DB_C2_MG`、`DB_C2_FA`、`DB_C2_JOIN`、`DB_C2_FOOT`、`G_R7`、`R7_head`、`R7_network`、`R7_A01-C01`、`R7_A01-C02`、`R7_A02-C01`、`R7_A02-C02`、`R7_A02-C03`、`R7_A03-C01`、`R7_A03-C02`、`R7_A03-C03`、`R7_note`、`R7_bottom`、`DB_C3_GROUP`、`DB_C3_HEAD`、`DB_C3_MAP`、`DB_C3_PASS`、`DB_C3_NEG`、`DB_C3_REJECT`、`DB_C3_FOOT`、`G_R8_LIGHTHOUSE`、`R8_HEAD`、`R8_NETWORK`、`R8_A01-C01`、`R8_A01-C02`、`R8_A02-C01`、`R8_A02-C02`、`R8_A03-C01`、`R8_A03-C02`、`R8_CLOSE`、`DB_C4_GROUP`、`DB_C4_HEAD`、`DB_C4_MAP`、`DB_C4_C01`、`DB_C4_C02`、`DB_C4_C03`、`DB_C4_FA`、`DB_C4_FOOT`、`DB_C5_GROUP`、`DB_C5_HEAD`、`DB_C5_MAP`、`DB_C5_Q_FILM`、`DB_C5_Q_EVENT`、`DB_C5_Q_VIS`、`DB_C5_Q_FEEL`、`DB_C5_R_FILM`、`DB_C5_R_EVENT`、`DB_C5_R_VIS`、`DB_C5_R_FEEL`、`DB_C5_FOOT`、`L1_HEAD`、`L1_ENTITIES`、`L1_SHAPE`、`L1_SPECTRUM`、`GROUP_STEP1`、`L2_HEAD`、`L2_GRAPH`、`L2_SYMBOL`、`L2_NEGATIVE`、`GROUP_STEP2`、`L3_HEAD`、`A01_C01`、`A01_C02`、`A02_C01`、`A02_C02`、`A03_C01`、`A03_C02`、`L3_GATE`、`GROUP_STEP3`、`FOOT_FORWARD`、`FOOT_REVERSE`、`FILE_MAIN_CANVAS`、`FILE_PROTOCOL`、`FOOT_TOPO`、`FOOT_GATES`、`FOOT_AUDIT`、`GROUP_READING`、`GROUP_PSYCHO_BARRIER`、`PB_HEAD_L1`、`PB_HEAD_L2`、`PB_HEAD_L3`、`PB_L1_EVENTS`、`PB_L2_GRAPH`、`PB_L3_CARDS`、`PB_L1_FOOT`、`PB_L2_FOOT`、`PB_L3_FOOT`、`GROUP_RASHOMON`、`RA_L1_HEAD`、`RA_L1_EVENT`、`RA_L1_ENGINES`、`RA_L1_TOPO`、`RA_L1_GATE`、`RA_L2_HEAD`、`RA_L2_GRAPH`、`RA_L2_SYMBOL`、`RA_L2_ABLATE`、`RA_L3_HEAD`、`RA_L3_ACT1`、`RA_L3_ACT2`、`RA_L3_ACT3`、`RA_L3_VIS`、`RA_L3_AUDIT`、`CORE_TEN_YUAN_CHAIN_ENTRY`。
- 原文工单引用：intro→674-324；round_R7→674-313；round_foot→674-324；R5_foot→674-313；A_FOOTER→674-324；MOVIEDB_HEAD→674-324；R7_head→674-324；RA_L3_AUDIT→674-325；CORE_TEN_YUAN_CHAIN_ENTRY→674-105。

### `02_给我用的知识凝结库/01_动态链条/02_主题与人物关系分析.canvas`
- blob `919cbc4becf29ee91ae1ea685469e8a235bfcc58`；64节点/10边；重复ID 0；悬空边 0。
- V4 IDs：`G_CASE_KIMINONA`、`G_METHOD_COMPARE`、`K_H`、`K_AXES`、`K_ROLE`、`K_CROSS`、`K_THEME`、`K_ROLE_EVENTS`、`K_CROSS_EVENTS`、`K_THEME_EVENTS`、`K_END`、`K_CONFLICT`、`K_LINKS`、`M_HEAD`、`M_A`、`M_B`、`M_R`、`M_C`、`M_FLOWER`、`M_TRUMAN`、`M_COMPARE`、`M_TEST`、`M_OPEN`、`B100_STATUS`、`B100_PROGRESS`、`B100_MASTER_MD`、`B100_LEGEND`、`B100_USER_LOCKS`、`B100_LEGACY`、`B100_NEXT`、`B100_G_FATE_OLD`、`B100_HEAD_FATE_OLD`、`B100_LIST_FATE_OLD_1`、`B100_LIST_FATE_OLD_2`、`B100_LIST_FATE_OLD_3`、`B100_LIST_FATE_OLD_4`、`B100_G_TIME_OLD`、`B100_HEAD_TIME_OLD`、`B100_LIST_TIME_OLD_1`、`B100_LIST_TIME_OLD_2`、`B100_LIST_TIME_OLD_3`、`B100_LIST_TIME_OLD_4`、`B100_G_CAUSAL_OLD`、`B100_HEAD_CAUSAL_OLD`、`B100_LIST_CAUSAL_OLD_1`、`B100_LIST_CAUSAL_OLD_2`、`B100_LIST_CAUSAL_OLD_3`、`B100_LIST_CAUSAL_OLD_4`、`B100_G_ONTO_OLD`、`B100_HEAD_ONTO_OLD`、`B100_LIST_ONTO_OLD_1`、`B100_LIST_ONTO_OLD_2`、`B100_LIST_ONTO_OLD_3`、`B100_LIST_ONTO_OLD_4`、`B100_G_SPACE_OLD`、`B100_HEAD_SPACE_OLD`、`B100_LIST_SPACE_OLD_1`、`B100_LIST_SPACE_OLD_2`、`B100_LIST_SPACE_OLD_3`、`B100_LIST_SPACE_OLD_4`、`B100_G_COMPARE`、`B100_HEAD_COMPARE`、`B100_COMPARE_A`、`B100_COMPARE_B`。
- 原文工单引用：无（UNKNOWN_OWNER）。

本批 7/7；累计登记 13/456，尚未登记V4 443 张。失败：无。
<!-- CANVAS-V4-BATCH-02-END -->


## Canvas V4 节点定位增量｜2026-12-09 R03
<!-- CANVAS-V4-BATCH-03 -->

来源 main `34a54e5651bb4b6ef19102d62b57adf21381dead`；继承 R01 校验与只读边界。工单原文引用不是归属裁决。

### `黎黎隆项目/00_总览/B端问题系统.canvas`
- blob `0aa7e56e3445dca273ea8fd4dd94b13dfa6d75ff`；10节点/5边；重复ID 0；悬空边 0。
- V4 IDs：`root`、`goal`、`subgoals`、`progress`、`nx`、`next`、`home`、`backend`、`rule`、`h3-15s-detail`。
- 原文工单引用：nx→674-296；next→674-296。

### `黎黎隆项目/00_总览/H3_15秒多代理问题系统_R4-R6_20261010.canvas`
- blob `753f8048d060f006fe561481432d07c1ea863d21`；33节点/32边；重复ID 0；悬空边 0。
- V4 IDs：`core`、`asset`、`asset_xn`、`asset_nx`、`asset_path`、`asset_ev`、`feeling`、`feeling_xn`、`feeling_nx`、`feeling_path`、`feeling_ev`、`story`、`story_xn`、`story_nx`、`story_path`、`story_ev`、`director`、`director_xn`、`director_nx`、`director_path`、`director_ev`、`runtime`、`runtime_xn`、`runtime_nx`、`runtime_path`、`runtime_ev`、`review`、`review_xn`、`review_nx`、`review_path`、`review_ev`、`blocker`、`method`。
- 原文工单引用：asset_path→674-296/674-173；asset_ev→674-286；story_ev→674-286；review_path→674-173/674-289；review_ev→674-286。

### `黎黎隆项目/00_总览/H3生态能力总树_20261202.canvas`
- blob `bbdb0e4e3733cb50ca25c199d9a057405adbaaa0`；53节点/52边；重复ID 0；悬空边 0。
- V4 IDs：`root`、`b0`、`b0n0`、`b0n1`、`b0n2`、`b1`、`b1n0`、`b1n1`、`b1n2`、`b1n3`、`b2`、`b2n0`、`b2n1`、`b2n2`、`b2n3`、`b3`、`b3n0`、`b3n1`、`b3n2`、`b4`、`b4n0`、`b4n1`、`b4n2`、`b4n3`、`b5`、`b5n0`、`b5n1`、`b5n2`、`b6`、`b6n0`、`b6n1`、`b6n2`、`b7`、`b7n0`、`b7n1`、`b8`、`b8n0`、`b8n1`、`b8n2`、`b9`、`b9n0`、`b9n1`、`b9n2`、`b10`、`b10n0`、`b10n1`、`b10n2`、`b11`、`b11n0`、`b11n1`、`b11n2`、`b11n3`、`ebf0782cc8216800`。
- 原文工单引用：root→674-341；ebf0782cc8216800→674-341。

### `黎黎隆项目/00_总览/H3视频生产系统发展路线_20261202.canvas`
- blob `bb5fd4803cd5bd1d71ee9ab4e65659689f712e2c`；9节点/12边；重复ID 0；悬空边 0。
- V4 IDs：`root`、`base`、`pi`、`editor`、`draft`、`later`、`merge`、`gate`、`done`。
- 原文工单引用：root→674-341/674-357；later→674-357。

### `黎黎隆项目/00_总览/H3视频生产问题.canvas`
- blob `f5b62a5a21857985ec6b20ea6053d8e5355f4b20`；9节点/4边；重复ID 0；悬空边 0。
- V4 IDs：`root`、`goal`、`subgoals`、`progress`、`nx`、`next`、`home`、`backend`、`rule`。
- 原文工单引用：无（UNKNOWN_OWNER）。

### `黎黎隆项目/00_总览/黎黎隆_原始灵感板_v0.1.canvas`
- blob `1936c35a9b7ffe8ae9962bbf7697bca1357ce94c`；103节点/3边；重复ID 0；悬空边 0。
- V4 IDs：`efd8ace2b8a73c3a`、`3d6707e602e1bab2`、`8883e06c2f1d1515`、`b1754e0cc7587371`、`77b8d4bfe0295259`、`08550c689712a4a7`、`df65e97f960a9771`、`005ec7a064b5e69e`、`89ee5fb7127917b1`、`84197cefe4ce8da8`、`7fede0f37968e417`、`be169be4dbd0fc85`、`5eaa752d4e8d1dba`、`179440be306f871d`、`81bf2a81119ac38a`、`b78d37c18481741f`、`70d84e93f031f2ae`、`0794be50227a1312`、`fcbc68bdc72cfed9`、`3256d1d8d486f4c9`、`9600dcdd6a611cdb`、`478775922da9ae2b`、`7de1fe43c5a84f1d`、`b95d48c1bdb44554`、`cc4bffc068897b58`、`3ef4b4b3266ec68e`、`28f1a84e512453d3`、`30dfeda256c889d6`、`353aa8cc8c93ee7a`、`cb60cdf32794437d`、`6f348e28a56e4673`、`bee8f11fe88cfbb4`、`18fffeee2dd6b7ff`、`4b178c7d341d6029`、`6a05b7ba6f323b04`、`32fe06bc860ab5ad`、`963f167dbf99aaab`、`87b7c9c80c784ca8`、`319b24375258a051`、`af5212b1340f7937`、`6a8a81e39f4f9aaa`、`b27286203d34e2d5`、`49e120ea1f78843e`、`21ac566bdd84b0c6`、`eb95a9559b25abfb`、`c70093134e72b986`、`715ea4563ea13667`、`bec92821bb51db59`、`80d3194e98a85f9c`、`e26b4212bb7f8d0a`、`623a223f6428c50f`、`dbfd3f553f3d3ecf`、`9f0b4c055b2e9b77`、`94043977888172aa`、`13bb96e35eca9636`、`8b586d49f3782468`、`3bb48bad87db9f7a`、`aa18f4a3c2860516`、`d7c22201c58f7568`、`c266acc7d5b83131`、`1c43ad9fdfaa9cd3`、`901ce64fa2ee53e7`、`e00ea3b53f89c63a`、`d20b1dd5075f3974`、`3347ea2f63606939`、`973c9466e84af647`、`48ac4a88719929d8`、`b698764ca24da837`、`398149a64ab25a51`、`6dbbd2110e065341`、`fe0ab3dd89dbfcd8`、`417e2d27f24bbe3c`、`b2cb807b99a2fa19`、`edd296b3c29e000a`、`3ca8d12bbcfeb6d3`、`2c88455cb7c0440a`、`21590084d2d06424`、`afc137f7b4336e27`、`09caa65cb577efe8`、`c925347305aeec53`、`e600068015c0e7f8`、`820f98f6a11c311f`、`c24724ef82b4ae8f`、`1f3f60981823aa8e`、`342118c7bdd1c285`、`2f0ba6aa9d837953`、`5f38d111cfeaf6a5`、`5b261a36698b3699`、`ca7adb00f5845587`、`c87e11e6341f7fb5`、`adc1de91248392d0`、`78ec59b919d428ff`、`f1cf2822a7c8f1c3`、`dc8f11e59764cc58`、`c8f97427e119724a`、`b36c16057b97b3e5`、`c84659cbfda014b1`、`bd74fefde10645cb`、`353063d242596471`、`77454a583353a85f`、`8d35d22e50e04a41`、`a28119149641a70b`、`8a84ad7f99cd6d32`。
- 原文工单引用：无（UNKNOWN_OWNER）。

### `黎黎隆项目/00_总览/黎黎隆_项目总览与验收_R1_v1.0.canvas`
- blob `b297bf838113766bf1d85768d132bf0d754c17d9`；47节点/15边；重复ID 0；悬空边 0。
- V4 IDs：`a1b2c3d4e5f60005`、`a1b2c3d4e5f60006`、`a1b2c3d4e5f60007`、`a1b2c3d4e5f60004`、`a1b2c3d4e5f60003`、`a1b2c3d4e5f60002`、`a1b2c3d4e5f60001`、`a1b2c3d4e5f60502`、`a1b2c3d4e5f60503`、`a1b2c3d4e5f60504`、`a1b2c3d4e5f60101`、`b7c8d9e0f1a20314`、`a1b2c3d4e5f60102`、`a1b2c3d4e5f60501`、`a1b2c3d4e5f60506`、`a1b2c3d4e5f60507`、`a1b2c3d4e5f60505`、`a1b2c3d4e5f60302`、`a1b2c3d4e5f60305`、`a1b2c3d4e5f60301`、`a1b2c3d4e5f60701`、`a1b2c3d4e5f60601`、`a1b2c3d4e5f60103`、`a1b2c3d4e5f60104`、`a1b2c3d4e5f60105`、`a1b2c3d4e5f60704`、`d5c9af48be46105f`、`a1b2c3d4e5f60602`、`a1b2c3d4e5f60702`、`a1b2c3d4e5f60603`、`a1b2c3d4e5f60703`、`a1b2c3d4e5f60604`、`a1b2c3d4e5f60303`、`a1b2c3d4e5f60201`、`a1b2c3d4e5f60203`、`a1b2c3d4e5f60202`、`a1b2c3d4e5f60204`、`a1b2c3d4e5f60205`、`a1b2c3d4e5f60801`、`a1b2c3d4e5f60810`、`a1b2c3d4e5f60811`、`a1b2c3d4e5f60304`、`a1b2c3d4e5f60306`、`a1b2c3d4e5f60401`、`a1b2c3d4e5f60402`、`a1b2c3d4e5f60403`、`a1b2c3d4e5f60404`。
- 原文工单引用：无（UNKNOWN_OWNER）。

本批 7/7；累计登记 20/456，尚未登记V4 436 张。失败：无。
<!-- CANVAS-V4-BATCH-03-END -->


## Canvas V4 节点定位增量｜2026-12-09 R04
<!-- CANVAS-V4-BATCH-04 -->

来源 main `34a54e5651bb4b6ef19102d62b57adf21381dead`；继承 R01 校验与只读边界。工单原文引用不是归属裁决。跨路径同主题画布保留独立身份，未证覆盖时不合并。

### `AI问题解决Canvas/121_Agency_Control.canvas`
- blob `1a20a3a0a3652be1b46ebc58a8f2888d812e4275`；15节点/15边；重复ID 0；悬空边 0。
- V4 IDs：`root`、`factors`、`gate`、`auto`、`review`、`stop`、`packet`、`integration`、`human`、`production`、`validation`、`social_d`、`social_d_absorb`、`social_d_adapt`、`social_d_research`。
- 原文工单引用：root→674-121。

### `AI问题解决Canvas/AI问题解决总图_L1.canvas`
- blob `0073e98eea9bef75ff070f9227679ebb836eff06`；20节点/29边；重复ID 0；悬空边 0。
- V4 IDs：`root`、`A`、`B`、`C`、`D`、`E`、`F`、`G`、`H`、`I`、`J`、`PAPER`、`PAPER_STATUS`、`MY_DIRECTION`、`MY_SIX_ROOT`、`C_L2`、`F_L2`、`USER_TO_SOCIETY`、`USER_TO_SOCIETY_STATUS`、`USER_SOCIETY_ROOT`。
- 原文工单引用：C→674-119/674-120；D→674-121；E→674-122；PAPER_STATUS→674-118/674-119/674-120/674-121/674-122/674-123；USER_TO_SOCIETY_STATUS→674-278；USER_SOCIETY_ROOT→674-278。

### `AI问题解决Canvas/C_控制与对齐_L2.canvas`
- blob `760fdf7a58fff556a1db07d6d18ed936c69984f0`；11节点/12边；重复ID 0；悬空边 0。
- V4 IDs：`root`、`intent`、`constraint`、`preserve`、`known`、`boundary`、`paper`、`social_c`、`social_c_absorb`、`social_c_adapt`、`social_c_research`。
- 原文工单引用：intent→674-119；constraint→674-120。

### `AI问题解决Canvas/E_评价_122_REAL_EVAL.canvas`
- blob `8a48463a4b9e6b26be20ac8eaa2749505de77a62`；9节点/8边；重复ID 0；悬空边 0。
- V4 IDs：`root`、`l1`、`l2`、`l3`、`social_e`、`social_e_absorb`、`social_e_adapt`、`social_e_research`、`experiment`。
- 原文工单引用：root→674-122。

### `AI问题解决Canvas/四主问题_CDEF/C_控制与对齐.canvas`
- blob `99de8e788a21e9e4a96fe1a71a41dbed7240f48d`；4节点/3边；重复ID 0；悬空边 0。
- V4 IDs：`root`、`our`、`social`、`gap`。
- 原文工单引用：无（UNKNOWN_OWNER）。

### `AI问题解决Canvas/四主问题_CDEF/D_121_Agency_Control.canvas`
- blob `c2df27b3fd0224aa2563ef5a6a37c902c095540e`；4节点/3边；重复ID 0；悬空边 0。
- V4 IDs：`root`、`our`、`social`、`gap`。
- 原文工单引用：无（UNKNOWN_OWNER）。

### `AI问题解决Canvas/四主问题_CDEF/E_122_REAL_EVAL.canvas`
- blob `37b2239005c74fd9060e849955a5595e88ac285b`；4节点/3边；重复ID 0；悬空边 0。
- V4 IDs：`root`、`our`、`social`、`gap`。
- 原文工单引用：无（UNKNOWN_OWNER）。

本批 7/7；累计登记 27/456，尚未登记V4 429 张。失败：无。
<!-- CANVAS-V4-BATCH-04-END -->


## Canvas V2 默认工单路由与 V4 差集复核｜2026-12-09
<!-- CANVAS-V2-ROUTING-AUDIT-20261209 -->

- 来源：现行 `00-中枢索引/Linear_内部库到22工单路由表_v1.0_20261008.md` v1.1，blob `e948c7310efb35256265a2d09360e417dd448c89`；以精确根路径等值连接本表456条物理登记。此处为派发候选路由，不等于语义父子、逐文件权力或节点责任裁决。实时工单仍由294注册表及Linear核验。
- 15/17 根目录、454/456张具备源表默认路由；2张缺精确根路由保持 UNKNOWN，禁止相似名推断。不得向目录中全部节点强行赋同一个工单。

| V2 精确根目录 | 画布数 | 源表默认权力范围 | 源表默认路由 |
|---|---:|---|---|
| `14-角色库/` | 156 | L2/L5 | 674-282 / 293 / 124 / 173 |
| `09-给674（我）用的库/` | 105 | L5/L6 | 674-116 |
| `黎黎隆项目/` | 84 | L2–L5混合 | 674-76；按域分流 |
| `AI问题解决Canvas/` | 40 | L3/L5 | 674-116 / 276 |
| `05-银矿库/` | 16 | L5 | 674-105 / 106 |
| `15-总思路/` | 15 | L5 | 674-116 |
| `013_AI用素材库/` | 11 | L5 | 674-116 → 293/124/286 |
| `07-Codex大脑库/` | 8 | L1/L3/L4 | 674-77 / 115 / 116 |
| `10-创作/` | 6 | L5 | 674-116 → 124/286 |
| `02_给我用的知识凝结库/` | 4 | L3/L5 | 674-93 / 104 / 105 / 106 |
| `01-十元系统/` | 3 | L2/L3 | 674-93 → 104/105/106 |
| `00-中枢索引/` | 2 | L3 | 674-77 / 674-294 |
| `_收件箱/` | 2 | 未判 | 674-115 → 116/272/293 |
| `02-五大主题/` | 1 | L2/L5混合 | 674-104 / 105 / 106 |
| `16 素材/` | 1 | L5 | 674-116 → 293/124/289 |
| `二手书店的时间信封/` | 1 | UNKNOWN | UNKNOWN（待294） |
| `青山库_十元版/` | 1 | UNKNOWN | UNKNOWN（待294） |

- 断点复核：456个唯一路径，374个不同blob；已登记27张V4的路径/blob均匹配，998个列出的节点ID与登记数量相等，逐画布重复节点ID为0；原登记边556，悬空边0为原批次报告，本次未重新读原始边。精确差集429张/347个不同blob，与已完成27张无blob交集。缓存解析可少做82次，仍分别保留429个路径身份。
- 276原任务 `GOV-20261209-CANVAS-LOCATOR` 已于北京时间17:17登记，17:23复核未见执行回执；不重复派发，不把差集审计当作新增V4。R3/R5默认路由子项已核，语义层/节点绑定待证；R8索引对账子项已核，实机全量验收待证。
<!-- CANVAS-V2-ROUTING-AUDIT-20261209-END -->


## Canvas V4 节点定位增量｜2026-12-09 R05（同blob缓存）
<!-- CANVAS-V4-BATCH-05 -->
冻结 main `f82775b797418ca6679876ce7912dec5acf944e7`；精确路径/blob与原456物理登记复核，读取3个独立blob，按树中同blob展开至9个独立路径；同字节不等于同身份。工单原文引用非正式归属。

### `黎黎隆项目/03_角色/角色库/07_工具/角色总Canvas.backup_20260929_2305.canvas`
- blob `5b125a0637f24da43ddc1ad34a189ba37bd49633`；34节点/29边；重复ID 0；悬空边 0。
- V4 IDs：`1000000000000001`、`1000000000000002`、`1000000000000003`、`1000000000000004`、`1000000000000005`、`2000000000000001`、`2000000000000002`、`2000000000000003`、`2000000000000004`、`2000000000000005`、`2000000000000006`、`2100000000000001`、`2100000000000002`、`2100000000000003`、`2100000000000004`、`2100000000000005`、`2100000000000006`、`2100000000000007`、`2100000000000008`、`2100000000000009`、`2000000000000011`、`2000000000000007`、`2000000000000008`、`2000000000000009`、`2000000000000010`、`3000000000000001`、`3000000000000002`、`3000000000000003`、`3000000000000004`、`3000000000000005`、`3000000000000006`、`3100000000000001`、`3100000000000002`、`3100000000000003`。
- 原文工单引用：无（UNKNOWN_OWNER）。

### `黎黎隆项目/03_角色/角色库/07_工具/角色总Canvas.backup_20260929_2325.canvas`
- blob `5b125a0637f24da43ddc1ad34a189ba37bd49633`；34节点/29边；重复ID 0；悬空边 0。
- V4 IDs：`1000000000000001`、`1000000000000002`、`1000000000000003`、`1000000000000004`、`1000000000000005`、`2000000000000001`、`2000000000000002`、`2000000000000003`、`2000000000000004`、`2000000000000005`、`2000000000000006`、`2100000000000001`、`2100000000000002`、`2100000000000003`、`2100000000000004`、`2100000000000005`、`2100000000000006`、`2100000000000007`、`2100000000000008`、`2100000000000009`、`2000000000000011`、`2000000000000007`、`2000000000000008`、`2000000000000009`、`2000000000000010`、`3000000000000001`、`3000000000000002`、`3000000000000003`、`3000000000000004`、`3000000000000005`、`3000000000000006`、`3100000000000001`、`3100000000000002`、`3100000000000003`。
- 原文工单引用：无（UNKNOWN_OWNER）。

### `黎黎隆项目/03_角色/角色库/07_工具/角色总Canvas.backup_20260929_2332.canvas`
- blob `5b125a0637f24da43ddc1ad34a189ba37bd49633`；34节点/29边；重复ID 0；悬空边 0。
- V4 IDs：`1000000000000001`、`1000000000000002`、`1000000000000003`、`1000000000000004`、`1000000000000005`、`2000000000000001`、`2000000000000002`、`2000000000000003`、`2000000000000004`、`2000000000000005`、`2000000000000006`、`2100000000000001`、`2100000000000002`、`2100000000000003`、`2100000000000004`、`2100000000000005`、`2100000000000006`、`2100000000000007`、`2100000000000008`、`2100000000000009`、`2000000000000011`、`2000000000000007`、`2000000000000008`、`2000000000000009`、`2000000000000010`、`3000000000000001`、`3000000000000002`、`3000000000000003`、`3000000000000004`、`3000000000000005`、`3000000000000006`、`3100000000000001`、`3100000000000002`、`3100000000000003`。
- 原文工单引用：无（UNKNOWN_OWNER）。

### `黎黎隆项目/03_角色/角色库/07_工具/角色总Canvas.backup_20260929_2340.canvas`
- blob `5b125a0637f24da43ddc1ad34a189ba37bd49633`；34节点/29边；重复ID 0；悬空边 0。
- V4 IDs：`1000000000000001`、`1000000000000002`、`1000000000000003`、`1000000000000004`、`1000000000000005`、`2000000000000001`、`2000000000000002`、`2000000000000003`、`2000000000000004`、`2000000000000005`、`2000000000000006`、`2100000000000001`、`2100000000000002`、`2100000000000003`、`2100000000000004`、`2100000000000005`、`2100000000000006`、`2100000000000007`、`2100000000000008`、`2100000000000009`、`2000000000000011`、`2000000000000007`、`2000000000000008`、`2000000000000009`、`2000000000000010`、`3000000000000001`、`3000000000000002`、`3000000000000003`、`3000000000000004`、`3000000000000005`、`3000000000000006`、`3100000000000001`、`3100000000000002`、`3100000000000003`。
- 原文工单引用：无（UNKNOWN_OWNER）。

### `黎黎隆项目/03_角色/角色库/07_工具/黎黎隆_角色风格统一_持续发散.canvas`
- blob `5b125a0637f24da43ddc1ad34a189ba37bd49633`；34节点/29边；重复ID 0；悬空边 0。
- V4 IDs：`1000000000000001`、`1000000000000002`、`1000000000000003`、`1000000000000004`、`1000000000000005`、`2000000000000001`、`2000000000000002`、`2000000000000003`、`2000000000000004`、`2000000000000005`、`2000000000000006`、`2100000000000001`、`2100000000000002`、`2100000000000003`、`2100000000000004`、`2100000000000005`、`2100000000000006`、`2100000000000007`、`2100000000000008`、`2100000000000009`、`2000000000000011`、`2000000000000007`、`2000000000000008`、`2000000000000009`、`2000000000000010`、`3000000000000001`、`3000000000000002`、`3000000000000003`、`3000000000000004`、`3000000000000005`、`3000000000000006`、`3100000000000001`、`3100000000000002`、`3100000000000003`。
- 原文工单引用：无（UNKNOWN_OWNER）。

### `黎黎隆项目/03_角色/角色库/07_工具/角色总Canvas.backup_20260930_1406.canvas`
- blob `0de57afdcf92ee40831b2566b7da989a0d415e11`；298节点/9边；重复ID 0；悬空边 0。
- V4 IDs：`grp_band`、`grp_h3_output_band`、`grp_red4_20260928`、`grp_body_templates_01`、`cc01000000000001`、`yt_obs_grp`、`f0926a041234a001`、`cc01000000000002`、`cc01000000000003`、`cc01000000000004`、`cc01000000000005`、`f0926a041234b000`、`f0926a041234b001`、`f0926a041234b002`、`f0926a041234b003`、`f0926a041234b004`、`f0926a041234b005`、`f0926a041234b006`、`f0926a041234b007`、`f0926a041234b008`、`f0926a041234b009`、`f0926a041234b00a`、`f0926a041234b00b`、`f0926a041234b00c`、`f0926a041234b00d`、`f0926a041234b00e`、`f0926a041234b00f`、`f0926a041234b010`、`f0926a041234b011`、`f0926a041234b012`、`f0926a041234b013`、`f0926a041234b014`、`cyan_s_S10`、`cyan_s_S17`、`black_m_CH002`、`white_s_S02`、`white_ch_NPC01`、`white_s_S03`、`white_60_H08`、`white_60_H20`、`white_ch_CH012`、`white_s_S01`、`cyan_ch_CH008`、`cyan_ch_CH004`、`black_m_H17`、`black_m_H19`、`cyan_s_S16`、`white_ch_h`、`white_s_h`、`black_m_H23`、`black_m_N19`、`black_m_N27`、`cyan_city_H06`、`cyan_border_H11`、`cyan_city_h`、`cyan_city_H02`、`cyan_border_H13`、`cyan_border_h`、`white_60_h`、`white_60_H01`、`white_h`、`cyan_city_N07`、`cyan_ch_h`、`cyan_s_h`、`cyan_h`、`black_h`、`black_m_h`、`core`、`tool_h`、`tool3`、`tool4`、`cyan_city_N09`、`md_sums_h`、`md_sum_2`、`f0926a041234a002`、`f0926a041234a003`、`f0926a041234a004`、`f0926a041234a005`、`f0926a041234a006`、`f0926a041234a007`、`md_sum_0`、`tool1`、`tool2`、`md_sum_1`、`md_white_0`、`cyan_city_N06`、`md_cyan_0`、`md_black_0`、`white_60_H18`、`white_60_H12`、`white_60_H14`、`white_60_N15`、`white_s_S15`、`white_60_H16`、`white_60_H21`、`white_s_S05`、`white_s_S07`、`white_60_H28`、`white_60_H27`、`cyan_city_H04`、`cyan_city_N05`、`cyan_city_H09`、`cyan_city_N03`、`cyan_city_N10`、`cyan_border_N29`、`cyan_city_N11`、`cyan_city_N13`、`cyan_city_H03`、`cyan_city_H15`、`cyan_border_N21`、`cyan_city_H07`、`cyan_border_N16`、`cyan_border_N24`、`cyan_city_N02`、`white_s_S13`、`white_s_S14`、`white_s_S18`、`cyan_city_N04`、`cyan_s_S04`、`cyan_s_S19`、`cyan_ch_CH009`、`cyan_ch_CH011`、`cyan_s_S08`、`a8056ee83ed10755`、`07d3660e96329bbd`、`9d87b0e13e0cabe5`、`md_red_0`、`md_pink_0`、`red_o4_CH001`、`red_o4_CH005`、`red_o4_CH013`、`md_red_1`、`md_pink_1`、`md_red_2`、`pink_60_N08`、`pink_60_H24`、`pink_60_H30`、`7ac6846c16e629d1`、`red_o3_h`、`red_o2_h`、`red_60_h`、`red_o4_h`、`pink_60_N20`、`yt_obs_h`、`yt_obs_set`、`yt_obs_s02`、`yt_obs_imgA`、`yt_obs_imgB`、`red_o2_CH007`、`red_o2_ZY04`、`red_o4_ZY02`、`red_h`、`pink_ch_CH006`、`pink_ch_CH003`、`pink_ch_h`、`pink_h`、`pink_ch_CH014`、`pink_ch_CH014_img`、`band_S06_lbl`、`band_S06_avatar`、`band_S06_hb`、`band_S06_grid`、`band_S09_lbl`、`band_S09_hb`、`band_S11_hb`、`band_S11_grid`、`band_S12_hb`、`band_S12_grid`、`red_60_H25`、`pink_60_N25`、`pink_60_N18`、`red_o4_S09`、`pink_ch_CH010`、`pink_60_H22`、`band_H25_lbl`、`band_H25_hb`、`band_H25_grid`、`band_S09_grid`、`red_60_H05`、`pink_60_H10`、`band_H05_lbl`、`band_H05_hb`、`band_H05_grid`、`band_N30_lbl`、`band_N30_hb`、`band_N30_grid`、`band_hdr`、`pink_60_h`、`pink_60_N22`、`pink_60_N28`、`tool5`、`yt_obs_vidA`、`yt_obs_vidB`、`red4_lbl_H05`、`red4_lbl_H25`、`red4_lbl_N26`、`red4_lbl_N14`、`red4_lbl_N17`、`red4_lbl_H29`、`red4_lbl_N01`、`red4_lbl_S09`、`red4_lbl_S11`、`red4_lbl_S12`、`red4_H26`、`red4_H29`、`red4_lbl_N30`、`red4_S12`、`red4_idx`、`red4_N26`、`red4_N30`、`red4_S06`、`red4_lbl_H26`、`red4_lbl_S06`、`red4_N01`、`red4_N14`、`red4_N17`、`body_templates_01_rule`、`5a8c48e25e60c023`、`body_templates_01_title`、`red4_h`、`red4_S09`、`red4_S11`、`red4_H05`、`red4_H25`、`c9cab6814e1bc480`、`body_templates_01_notes`、`body_templates_01_scope`、`body_templates_01_img`、`red_o3_S12`、`red_o4_S11`、`band_N17_lbl`、`band_N17_hb`、`band_N17_grid`、`red_60_N26`、`red_60_N30`、`red_60_N17`、`red_60_N14`、`band_N01_lbl`、`band_N01_hb`、`band_N01_grid`、`band_N26_lbl`、`band_N26_hb`、`band_N26_grid`、`red_60_H26`、`red_60_H29`、`red_60_N01`、`band_H26_lbl`、`band_H26_hb`、`band_N14_lbl`、`band_N14_hb`、`band_N14_grid`、`band_S11_lbl`、`band_S12_lbl`、`band_H26_grid`、`band_H29_lbl`、`band_H29_hb`、`band_H29_grid`、`grp_red_h3_task_20260930`、`red_h3_task_title_20260930`、`red_h3_audit_20260930`、`red_h3_hourly_task_20260930`、`red_h3_hour01_prompts_20260930`、`h3vid_label`、`h3vid_wo309_1`、`h3vid_wo204_1`、`h3vid_wo205_2`、`h3vid_wo206_3`、`h3vid_wo207_4`、`h3vid_wo310_2`、`h3vid_wo203_0`、`h3vid_wo303_0`、`h3vid_wo304_0`、`h3vid_wo305_0`、`h3vid_wo306_0`、`h3vid_wo307_0`、`h3vid_wo308_0`、`h3vid_wo311_0`、`h3vid_wo313_0`、`h3vid_wo314_0`、`h3vid_wo316_0`、`h3vid_wo315_0`、`h3vid_wo212_9`、`h3vid_wo213_10`、`h3vid_wo210_7`、`h3vid_wo211_8`、`h3vid_wo214_11`、`h3vid_wo301_12`、`h3vid_wo208_5`、`md_sum_3`、`md_sum_4`、`h3vid_wo209_6`、`h3vid_wo302_13`、`md_sum_5`、`h3vid_wo318_1`、`h3vid_wo312_1`、`h3vid_wo319_2`、`h3vid_wo317_0`、`h3vid_wo320_3`。
- 原文工单引用：无（UNKNOWN_OWNER）。

### `黎黎隆项目/03_角色/角色库/07_工具/角色总Canvas.backup_20260930_1407.canvas`
- blob `0de57afdcf92ee40831b2566b7da989a0d415e11`；298节点/9边；重复ID 0；悬空边 0。
- V4 IDs：`grp_band`、`grp_h3_output_band`、`grp_red4_20260928`、`grp_body_templates_01`、`cc01000000000001`、`yt_obs_grp`、`f0926a041234a001`、`cc01000000000002`、`cc01000000000003`、`cc01000000000004`、`cc01000000000005`、`f0926a041234b000`、`f0926a041234b001`、`f0926a041234b002`、`f0926a041234b003`、`f0926a041234b004`、`f0926a041234b005`、`f0926a041234b006`、`f0926a041234b007`、`f0926a041234b008`、`f0926a041234b009`、`f0926a041234b00a`、`f0926a041234b00b`、`f0926a041234b00c`、`f0926a041234b00d`、`f0926a041234b00e`、`f0926a041234b00f`、`f0926a041234b010`、`f0926a041234b011`、`f0926a041234b012`、`f0926a041234b013`、`f0926a041234b014`、`cyan_s_S10`、`cyan_s_S17`、`black_m_CH002`、`white_s_S02`、`white_ch_NPC01`、`white_s_S03`、`white_60_H08`、`white_60_H20`、`white_ch_CH012`、`white_s_S01`、`cyan_ch_CH008`、`cyan_ch_CH004`、`black_m_H17`、`black_m_H19`、`cyan_s_S16`、`white_ch_h`、`white_s_h`、`black_m_H23`、`black_m_N19`、`black_m_N27`、`cyan_city_H06`、`cyan_border_H11`、`cyan_city_h`、`cyan_city_H02`、`cyan_border_H13`、`cyan_border_h`、`white_60_h`、`white_60_H01`、`white_h`、`cyan_city_N07`、`cyan_ch_h`、`cyan_s_h`、`cyan_h`、`black_h`、`black_m_h`、`core`、`tool_h`、`tool3`、`tool4`、`cyan_city_N09`、`md_sums_h`、`md_sum_2`、`f0926a041234a002`、`f0926a041234a003`、`f0926a041234a004`、`f0926a041234a005`、`f0926a041234a006`、`f0926a041234a007`、`md_sum_0`、`tool1`、`tool2`、`md_sum_1`、`md_white_0`、`cyan_city_N06`、`md_cyan_0`、`md_black_0`、`white_60_H18`、`white_60_H12`、`white_60_H14`、`white_60_N15`、`white_s_S15`、`white_60_H16`、`white_60_H21`、`white_s_S05`、`white_s_S07`、`white_60_H28`、`white_60_H27`、`cyan_city_H04`、`cyan_city_N05`、`cyan_city_H09`、`cyan_city_N03`、`cyan_city_N10`、`cyan_border_N29`、`cyan_city_N11`、`cyan_city_N13`、`cyan_city_H03`、`cyan_city_H15`、`cyan_border_N21`、`cyan_city_H07`、`cyan_border_N16`、`cyan_border_N24`、`cyan_city_N02`、`white_s_S13`、`white_s_S14`、`white_s_S18`、`cyan_city_N04`、`cyan_s_S04`、`cyan_s_S19`、`cyan_ch_CH009`、`cyan_ch_CH011`、`cyan_s_S08`、`a8056ee83ed10755`、`07d3660e96329bbd`、`9d87b0e13e0cabe5`、`md_red_0`、`md_pink_0`、`red_o4_CH001`、`red_o4_CH005`、`red_o4_CH013`、`md_red_1`、`md_pink_1`、`md_red_2`、`pink_60_N08`、`pink_60_H24`、`pink_60_H30`、`7ac6846c16e629d1`、`red_o3_h`、`red_o2_h`、`red_60_h`、`red_o4_h`、`pink_60_N20`、`yt_obs_h`、`yt_obs_set`、`yt_obs_s02`、`yt_obs_imgA`、`yt_obs_imgB`、`red_o2_CH007`、`red_o2_ZY04`、`red_o4_ZY02`、`red_h`、`pink_ch_CH006`、`pink_ch_CH003`、`pink_ch_h`、`pink_h`、`pink_ch_CH014`、`pink_ch_CH014_img`、`band_S06_lbl`、`band_S06_avatar`、`band_S06_hb`、`band_S06_grid`、`band_S09_lbl`、`band_S09_hb`、`band_S11_hb`、`band_S11_grid`、`band_S12_hb`、`band_S12_grid`、`red_60_H25`、`pink_60_N25`、`pink_60_N18`、`red_o4_S09`、`pink_ch_CH010`、`pink_60_H22`、`band_H25_lbl`、`band_H25_hb`、`band_H25_grid`、`band_S09_grid`、`red_60_H05`、`pink_60_H10`、`band_H05_lbl`、`band_H05_hb`、`band_H05_grid`、`band_N30_lbl`、`band_N30_hb`、`band_N30_grid`、`band_hdr`、`pink_60_h`、`pink_60_N22`、`pink_60_N28`、`tool5`、`yt_obs_vidA`、`yt_obs_vidB`、`red4_lbl_H05`、`red4_lbl_H25`、`red4_lbl_N26`、`red4_lbl_N14`、`red4_lbl_N17`、`red4_lbl_H29`、`red4_lbl_N01`、`red4_lbl_S09`、`red4_lbl_S11`、`red4_lbl_S12`、`red4_H26`、`red4_H29`、`red4_lbl_N30`、`red4_S12`、`red4_idx`、`red4_N26`、`red4_N30`、`red4_S06`、`red4_lbl_H26`、`red4_lbl_S06`、`red4_N01`、`red4_N14`、`red4_N17`、`body_templates_01_rule`、`5a8c48e25e60c023`、`body_templates_01_title`、`red4_h`、`red4_S09`、`red4_S11`、`red4_H05`、`red4_H25`、`c9cab6814e1bc480`、`body_templates_01_notes`、`body_templates_01_scope`、`body_templates_01_img`、`red_o3_S12`、`red_o4_S11`、`band_N17_lbl`、`band_N17_hb`、`band_N17_grid`、`red_60_N26`、`red_60_N30`、`red_60_N17`、`red_60_N14`、`band_N01_lbl`、`band_N01_hb`、`band_N01_grid`、`band_N26_lbl`、`band_N26_hb`、`band_N26_grid`、`red_60_H26`、`red_60_H29`、`red_60_N01`、`band_H26_lbl`、`band_H26_hb`、`band_N14_lbl`、`band_N14_hb`、`band_N14_grid`、`band_S11_lbl`、`band_S12_lbl`、`band_H26_grid`、`band_H29_lbl`、`band_H29_hb`、`band_H29_grid`、`grp_red_h3_task_20260930`、`red_h3_task_title_20260930`、`red_h3_audit_20260930`、`red_h3_hourly_task_20260930`、`red_h3_hour01_prompts_20260930`、`h3vid_label`、`h3vid_wo309_1`、`h3vid_wo204_1`、`h3vid_wo205_2`、`h3vid_wo206_3`、`h3vid_wo207_4`、`h3vid_wo310_2`、`h3vid_wo203_0`、`h3vid_wo303_0`、`h3vid_wo304_0`、`h3vid_wo305_0`、`h3vid_wo306_0`、`h3vid_wo307_0`、`h3vid_wo308_0`、`h3vid_wo311_0`、`h3vid_wo313_0`、`h3vid_wo314_0`、`h3vid_wo316_0`、`h3vid_wo315_0`、`h3vid_wo212_9`、`h3vid_wo213_10`、`h3vid_wo210_7`、`h3vid_wo211_8`、`h3vid_wo214_11`、`h3vid_wo301_12`、`h3vid_wo208_5`、`md_sum_3`、`md_sum_4`、`h3vid_wo209_6`、`h3vid_wo302_13`、`md_sum_5`、`h3vid_wo318_1`、`h3vid_wo312_1`、`h3vid_wo319_2`、`h3vid_wo317_0`、`h3vid_wo320_3`。
- 原文工单引用：无（UNKNOWN_OWNER）。

### `黎黎隆项目/03_角色/角色库/07_工具/角色总Canvas.backup_before_relayout.canvas`
- blob `0de57afdcf92ee40831b2566b7da989a0d415e11`；298节点/9边；重复ID 0；悬空边 0。
- V4 IDs：`grp_band`、`grp_h3_output_band`、`grp_red4_20260928`、`grp_body_templates_01`、`cc01000000000001`、`yt_obs_grp`、`f0926a041234a001`、`cc01000000000002`、`cc01000000000003`、`cc01000000000004`、`cc01000000000005`、`f0926a041234b000`、`f0926a041234b001`、`f0926a041234b002`、`f0926a041234b003`、`f0926a041234b004`、`f0926a041234b005`、`f0926a041234b006`、`f0926a041234b007`、`f0926a041234b008`、`f0926a041234b009`、`f0926a041234b00a`、`f0926a041234b00b`、`f0926a041234b00c`、`f0926a041234b00d`、`f0926a041234b00e`、`f0926a041234b00f`、`f0926a041234b010`、`f0926a041234b011`、`f0926a041234b012`、`f0926a041234b013`、`f0926a041234b014`、`cyan_s_S10`、`cyan_s_S17`、`black_m_CH002`、`white_s_S02`、`white_ch_NPC01`、`white_s_S03`、`white_60_H08`、`white_60_H20`、`white_ch_CH012`、`white_s_S01`、`cyan_ch_CH008`、`cyan_ch_CH004`、`black_m_H17`、`black_m_H19`、`cyan_s_S16`、`white_ch_h`、`white_s_h`、`black_m_H23`、`black_m_N19`、`black_m_N27`、`cyan_city_H06`、`cyan_border_H11`、`cyan_city_h`、`cyan_city_H02`、`cyan_border_H13`、`cyan_border_h`、`white_60_h`、`white_60_H01`、`white_h`、`cyan_city_N07`、`cyan_ch_h`、`cyan_s_h`、`cyan_h`、`black_h`、`black_m_h`、`core`、`tool_h`、`tool3`、`tool4`、`cyan_city_N09`、`md_sums_h`、`md_sum_2`、`f0926a041234a002`、`f0926a041234a003`、`f0926a041234a004`、`f0926a041234a005`、`f0926a041234a006`、`f0926a041234a007`、`md_sum_0`、`tool1`、`tool2`、`md_sum_1`、`md_white_0`、`cyan_city_N06`、`md_cyan_0`、`md_black_0`、`white_60_H18`、`white_60_H12`、`white_60_H14`、`white_60_N15`、`white_s_S15`、`white_60_H16`、`white_60_H21`、`white_s_S05`、`white_s_S07`、`white_60_H28`、`white_60_H27`、`cyan_city_H04`、`cyan_city_N05`、`cyan_city_H09`、`cyan_city_N03`、`cyan_city_N10`、`cyan_border_N29`、`cyan_city_N11`、`cyan_city_N13`、`cyan_city_H03`、`cyan_city_H15`、`cyan_border_N21`、`cyan_city_H07`、`cyan_border_N16`、`cyan_border_N24`、`cyan_city_N02`、`white_s_S13`、`white_s_S14`、`white_s_S18`、`cyan_city_N04`、`cyan_s_S04`、`cyan_s_S19`、`cyan_ch_CH009`、`cyan_ch_CH011`、`cyan_s_S08`、`a8056ee83ed10755`、`07d3660e96329bbd`、`9d87b0e13e0cabe5`、`md_red_0`、`md_pink_0`、`red_o4_CH001`、`red_o4_CH005`、`red_o4_CH013`、`md_red_1`、`md_pink_1`、`md_red_2`、`pink_60_N08`、`pink_60_H24`、`pink_60_H30`、`7ac6846c16e629d1`、`red_o3_h`、`red_o2_h`、`red_60_h`、`red_o4_h`、`pink_60_N20`、`yt_obs_h`、`yt_obs_set`、`yt_obs_s02`、`yt_obs_imgA`、`yt_obs_imgB`、`red_o2_CH007`、`red_o2_ZY04`、`red_o4_ZY02`、`red_h`、`pink_ch_CH006`、`pink_ch_CH003`、`pink_ch_h`、`pink_h`、`pink_ch_CH014`、`pink_ch_CH014_img`、`band_S06_lbl`、`band_S06_avatar`、`band_S06_hb`、`band_S06_grid`、`band_S09_lbl`、`band_S09_hb`、`band_S11_hb`、`band_S11_grid`、`band_S12_hb`、`band_S12_grid`、`red_60_H25`、`pink_60_N25`、`pink_60_N18`、`red_o4_S09`、`pink_ch_CH010`、`pink_60_H22`、`band_H25_lbl`、`band_H25_hb`、`band_H25_grid`、`band_S09_grid`、`red_60_H05`、`pink_60_H10`、`band_H05_lbl`、`band_H05_hb`、`band_H05_grid`、`band_N30_lbl`、`band_N30_hb`、`band_N30_grid`、`band_hdr`、`pink_60_h`、`pink_60_N22`、`pink_60_N28`、`tool5`、`yt_obs_vidA`、`yt_obs_vidB`、`red4_lbl_H05`、`red4_lbl_H25`、`red4_lbl_N26`、`red4_lbl_N14`、`red4_lbl_N17`、`red4_lbl_H29`、`red4_lbl_N01`、`red4_lbl_S09`、`red4_lbl_S11`、`red4_lbl_S12`、`red4_H26`、`red4_H29`、`red4_lbl_N30`、`red4_S12`、`red4_idx`、`red4_N26`、`red4_N30`、`red4_S06`、`red4_lbl_H26`、`red4_lbl_S06`、`red4_N01`、`red4_N14`、`red4_N17`、`body_templates_01_rule`、`5a8c48e25e60c023`、`body_templates_01_title`、`red4_h`、`red4_S09`、`red4_S11`、`red4_H05`、`red4_H25`、`c9cab6814e1bc480`、`body_templates_01_notes`、`body_templates_01_scope`、`body_templates_01_img`、`red_o3_S12`、`red_o4_S11`、`band_N17_lbl`、`band_N17_hb`、`band_N17_grid`、`red_60_N26`、`red_60_N30`、`red_60_N17`、`red_60_N14`、`band_N01_lbl`、`band_N01_hb`、`band_N01_grid`、`band_N26_lbl`、`band_N26_hb`、`band_N26_grid`、`red_60_H26`、`red_60_H29`、`red_60_N01`、`band_H26_lbl`、`band_H26_hb`、`band_N14_lbl`、`band_N14_hb`、`band_N14_grid`、`band_S11_lbl`、`band_S12_lbl`、`band_H26_grid`、`band_H29_lbl`、`band_H29_hb`、`band_H29_grid`、`grp_red_h3_task_20260930`、`red_h3_task_title_20260930`、`red_h3_audit_20260930`、`red_h3_hourly_task_20260930`、`red_h3_hour01_prompts_20260930`、`h3vid_label`、`h3vid_wo309_1`、`h3vid_wo204_1`、`h3vid_wo205_2`、`h3vid_wo206_3`、`h3vid_wo207_4`、`h3vid_wo310_2`、`h3vid_wo203_0`、`h3vid_wo303_0`、`h3vid_wo304_0`、`h3vid_wo305_0`、`h3vid_wo306_0`、`h3vid_wo307_0`、`h3vid_wo308_0`、`h3vid_wo311_0`、`h3vid_wo313_0`、`h3vid_wo314_0`、`h3vid_wo316_0`、`h3vid_wo315_0`、`h3vid_wo212_9`、`h3vid_wo213_10`、`h3vid_wo210_7`、`h3vid_wo211_8`、`h3vid_wo214_11`、`h3vid_wo301_12`、`h3vid_wo208_5`、`md_sum_3`、`md_sum_4`、`h3vid_wo209_6`、`h3vid_wo302_13`、`md_sum_5`、`h3vid_wo318_1`、`h3vid_wo312_1`、`h3vid_wo319_2`、`h3vid_wo317_0`、`h3vid_wo320_3`。
- 原文工单引用：无（UNKNOWN_OWNER）。

### `07-Codex大脑库/_brain-map/sub-待删减.canvas`
- blob `e6b38b42f54f67a72683b9f47db35c934db847d8`；3节点/2边；重复ID 0；悬空边 0。
- V4 IDs：`e1`、`e2`、`e3`。
- 原文工单引用：无（UNKNOWN_OWNER）。

本批 9 张，新增1067节点/174边；累计36/456，2065节点/730边；实际删除0。
<!-- CANVAS-V4-BATCH-05-END -->

## Canvas R2 重复整规与清理审计｜2026-12-09
<!-- CANVAS-CLEANUP-R01-20261209 -->
用户已授权清理无用及重复Canvas；仅本轮Canvas范围，不扩展其他文件。冻结树 `f82775b797418ca6679876ce7912dec5acf944e7`：456路径/374不同blob；64组同blob涉及146张，理论可少82张，非删除数。下表仅同字节归组，不裁决正本、不合并路径、不迁移目录。

| blob | 路径（全部） | 裁决 |
|---|---|---|
| `548fe07cdf3051a6eb3d97fd324feb898b7677a9` | `14-角色库/01_发型/刘海98种/00_总索引.canvas`；`14-角色库/刘海98种/00_总索引.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `a4b232d6e51867de0469bc54db9618091ca32d16` | `14-角色库/01_发型/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/00_总索引.canvas`；`14-角色库/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/00_总索引.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `c99bc55be736cfd8a569c2c1713b1bdacb674365` | `14-角色库/01_发型/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/01_十元分布统计与映射纠偏.canvas`；`14-角色库/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/01_十元分布统计与映射纠偏.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `55e345a19b04c064535e33603d115fb45dbcb6f8` | `14-角色库/01_发型/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/98种流行女性刘海.canvas`；`14-角色库/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/98种流行女性刘海.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `b5374ece2ab01f7d7bc7650fd750dc13a8952fd1` | `14-角色库/01_发型/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次06_斜扫刘海_待合并.canvas`；`14-角色库/01_发型/刘海98种/批次06_斜扫刘海_待合并.canvas`；`14-角色库/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次06_斜扫刘海_待合并.canvas`；`14-角色库/刘海98种/批次06_斜扫刘海_待合并.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `5049ae50c0752f08c6eb0fccf78a8b5a3e36092f` | `14-角色库/01_发型/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次07_中分与长刘海.canvas`；`14-角色库/01_发型/刘海98种/批次07_中分与长刘海.canvas`；`14-角色库/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次07_中分与长刘海.canvas`；`14-角色库/刘海98种/批次07_中分与长刘海.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `44de5a60baf9dc5d2c027d8ab34f43d9a6502f8f` | `14-角色库/01_发型/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次08_Baby与Micro刘海.canvas`；`14-角色库/01_发型/刘海98种/批次08_Baby与Micro刘海.canvas`；`14-角色库/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次08_Baby与Micro刘海.canvas`；`14-角色库/刘海98种/批次08_Baby与Micro刘海.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `37067c8110dff53e1ee33e90cf843a7b59de988a` | `14-角色库/01_发型/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次09_碎剪与羽化刘海.canvas`；`14-角色库/01_发型/刘海98种/批次09_碎剪与羽化刘海.canvas`；`14-角色库/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次09_碎剪与羽化刘海.canvas`；`14-角色库/刘海98种/批次09_碎剪与羽化刘海.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `6e2f33ec3d0cb8159ad5ae62113c1b8974a0f83f` | `14-角色库/01_发型/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次10_法式与Birkin刘海.canvas`；`14-角色库/01_发型/刘海98种/批次10_法式与Birkin刘海.canvas`；`14-角色库/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次10_法式与Birkin刘海.canvas`；`14-角色库/刘海98种/批次10_法式与Birkin刘海.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `561c99ef3214405af9cd74eae20352eaf1e06f28` | `14-角色库/01_发型/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次11_宽版与几何切割刘海.canvas`；`14-角色库/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次11_宽版与几何切割刘海.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `515bba80a6d42a69b36c7c901bf77b3f0095e1ea` | `14-角色库/01_发型/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次12_框脸与长侧束刘海.canvas`；`14-角色库/01_发型/刘海98种/批次12_框脸与长侧束刘海.canvas`；`14-角色库/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次12_框脸与长侧束刘海.canvas`；`14-角色库/刘海98种/批次12_框脸与长侧束刘海.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `39185002316e9d8741ce09696f94096acfcc66a6` | `14-角色库/01_发型/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次13_卷曲与纹理刘海.canvas`；`14-角色库/01_发型/刘海98种/批次13_卷曲与纹理刘海.canvas`；`14-角色库/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次13_卷曲与纹理刘海.canvas`；`14-角色库/刘海98种/批次13_卷曲与纹理刘海.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `0deac217351fcc9c9ce4abfb58d320d7170eb132` | `14-角色库/01_发型/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次14_复古与造型型刘海.canvas`；`14-角色库/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次14_复古与造型型刘海.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `da721a5c0d7aadf8ce0f5da5e46e36d3063020e3` | `14-角色库/01_发型/刘海98种/02_五行十元重组/00_五行总索引.canvas`；`14-角色库/刘海98种/02_五行十元重组/00_五行总索引.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `c300fb734e055e9ae1c0902bc859ecd6b1df8246` | `14-角色库/01_发型/刘海98种/02_五行十元重组/01_十元相近相远总图.canvas`；`14-角色库/刘海98种/02_五行十元重组/01_十元相近相远总图.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `812a539940d3f3f3ed592a39308c4363172a0fc7` | `14-角色库/01_发型/刘海98种/02_五行十元重组/五行库/土/土_n-x并z.canvas`；`14-角色库/刘海98种/02_五行十元重组/五行库/土/土_n-x并z.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `89b945c4835484c773ddc20f058050f09e4b0b5a` | `14-角色库/01_发型/刘海98种/02_五行十元重组/五行库/木/木_zx-nx.canvas`；`14-角色库/刘海98种/02_五行十元重组/五行库/木/木_zx-nx.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `ce622b2398bcc7a5e25919328f276c797bf33109` | `14-角色库/01_发型/刘海98种/02_五行十元重组/五行库/水/水_xz-nz.canvas`；`14-角色库/刘海98种/02_五行十元重组/五行库/水/水_xz-nz.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `16e51f59b0da684b131ce26cda9fdc36c0ee1278` | `14-角色库/01_发型/刘海98种/02_五行十元重组/五行库/火/火_zn-x.canvas`；`14-角色库/刘海98种/02_五行十元重组/五行库/火/火_zn-x.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `8f3b84e4fc6c4ff9c41ee01602df6b9d67dd02f7` | `14-角色库/01_发型/刘海98种/02_五行十元重组/五行库/金/金_xn-z.canvas`；`14-角色库/刘海98种/02_五行十元重组/五行库/金/金_xn-z.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `4ea1e4cd48d304908a59ebdf127be42142884be5` | `14-角色库/01_发型/刘海98种/98种流行女性刘海.canvas`；`14-角色库/刘海98种/98种流行女性刘海.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `e405fff80fc734b253ce73d013b4e573c93748db` | `14-角色库/01_发型/刘海98种/批次11_宽版与几何切割刘海.canvas`；`14-角色库/刘海98种/批次11_宽版与几何切割刘海.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `a37f4e0f9433987c7b676b1c05fe855d61d1d4ff` | `14-角色库/01_发型/刘海98种/批次14_复古与造型型刘海.canvas`；`14-角色库/刘海98种/批次14_复古与造型型刘海.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `f55118a6882163cd32273855b1c81f912ae4ff4b` | `14-角色库/02_服装/现代服装/00_总索引.canvas`；`14-角色库/现代服装/00_总索引.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `7dc575c4726de432bda1e4007ad7cb8a2d066ea3` | `14-角色库/02_服装/现代服装/批次01_十元现代基础服装.canvas`；`14-角色库/现代服装/批次01_十元现代基础服装.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `480892dc341ef49be073df0348599a5044f3a9db` | `14-角色库/02_服装/现代服装库/00_现代服装库总索引.canvas`；`14-角色库/现代服装库/00_现代服装库总索引.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `2ef72fdcb90f1679a36559a11c1c187e1665ca81` | `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库.canvas`；`14-角色库/现代服装库/06_现代名牌服装真实图片URL库.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `36a0b7fb866fcc87b365ae15e97d7a1741780b4f` | `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/00_真实图片总索引.canvas`；`14-角色库/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/00_真实图片总索引.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `dfc7339b2bb39cc2a18d11009545019d0070c1be` | `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/01_Chanel_Spring_2026_Ready-to-Wear.canvas`；`14-角色库/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/01_Chanel_Spring_2026_Ready-to-Wear.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `59a5cd3e5b968ea57b8ecce6c7764e331a0ddf5b` | `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/02_Prada_Spring_2026_Ready-to-Wear.canvas`；`14-角色库/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/02_Prada_Spring_2026_Ready-to-Wear.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `1678bb1cc085987bc13d47ced0b4b3500f7be663` | `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/03_Prada_Fall_2026_Ready-to-Wear.canvas`；`14-角色库/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/03_Prada_Fall_2026_Ready-to-Wear.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `d249baf0221d69037e4f47fe341eb14dc98b6290` | `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/04_Miu_Miu_Spring_2026_Ready-to-Wear.canvas`；`14-角色库/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/04_Miu_Miu_Spring_2026_Ready-to-Wear.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `3120355ed88b31f806375c6895ac9e9adc2e2c26` | `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/05_Loewe_Spring_2026_Ready-to-Wear.canvas`；`14-角色库/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/05_Loewe_Spring_2026_Ready-to-Wear.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `ba418108ba61a26dae8fc02f7e3393dbb592011c` | `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/06_Loewe_Fall_2026_Ready-to-Wear.canvas`；`14-角色库/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/06_Loewe_Fall_2026_Ready-to-Wear.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `929a9217248dbc1314a10039c6e80f323214c1aa` | `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/07_Saint_Laurent_Spring_2026_Ready-to-Wear.canvas`；`14-角色库/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/07_Saint_Laurent_Spring_2026_Ready-to-Wear.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `8edb455869064d376cf78fb9f365962d2fef8782` | `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/08_Saint_Laurent_Fall_2026_Ready-to-Wear.canvas`；`14-角色库/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/08_Saint_Laurent_Fall_2026_Ready-to-Wear.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `c9638e09a63c179790e88b47645f0b2b9955a138` | `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/09_Balenciaga_Spring_2026_Ready-to-Wear.canvas`；`14-角色库/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/09_Balenciaga_Spring_2026_Ready-to-Wear.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `eb628cad33f46e41a5e88a08edf7bad2da990ee4` | `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/10_Versace_Spring_2026_Ready-to-Wear.canvas`；`14-角色库/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/10_Versace_Spring_2026_Ready-to-Wear.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `ed1635f0b5a84dc053c26e254510fbd6e6cc932d` | `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/11_Gucci_Spring_2026_Ready-to-Wear.canvas`；`14-角色库/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/11_Gucci_Spring_2026_Ready-to-Wear.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `0b41ebe9c5850f5c77a43b870e027d32a826e0d2` | `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/12_Victoria_Beckham_Spring_2026_Ready-to-Wear.canvas`；`14-角色库/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/12_Victoria_Beckham_Spring_2026_Ready-to-Wear.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `2fa0f802ef448bb360878ccb6567f6914599c16e` | `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/13_Emilio_Pucci_Spring_2026_Ready-to-Wear.canvas`；`14-角色库/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/13_Emilio_Pucci_Spring_2026_Ready-to-Wear.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `0fb0366ec2a9cc0b3d8a9730a0c32a2ec7a37e61` | `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/14_Giorgio_Armani_Spring_2026_Ready-to-Wear.canvas`；`14-角色库/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/14_Giorgio_Armani_Spring_2026_Ready-to-Wear.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `45d5e209ce77dfd5acac1cd4a03e264aea7276e2` | `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/15_Tom_Ford_Spring_2026_Ready-to-Wear.canvas`；`14-角色库/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/15_Tom_Ford_Spring_2026_Ready-to-Wear.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `3e0b1fae5968dc0d29cf509d02e88087a1c9c34b` | `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/16_Bottega_Veneta_Fall_2026_Ready-to-Wear.canvas`；`14-角色库/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/16_Bottega_Veneta_Fall_2026_Ready-to-Wear.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `17740e7a65563e8af3e70fb10fdd728435b90548` | `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/17_Fendi_Spring_2026_Ready-to-Wear.canvas`；`14-角色库/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/17_Fendi_Spring_2026_Ready-to-Wear.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `2bc1e40e4fe2d0231fbbf628e8dbd4e75b9c088d` | `14-角色库/02_服装/现代服装库/06_第一大轮_总索引.canvas`；`14-角色库/现代服装库/06_第一大轮_总索引.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `1420d2075587f2853583fbf57b551c81f2782742` | `14-角色库/02_服装/现代服装库/06_第一大轮_第1组_01-05.canvas`；`14-角色库/现代服装库/06_第一大轮_第1组_01-05.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `bd7f42ffbd30f4254f4bf72a63be0958ca275ba4` | `14-角色库/02_服装/现代服装库/06_第一大轮_第2组_06-10.canvas`；`14-角色库/现代服装库/06_第一大轮_第2组_06-10.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `07cc5cb9dd413792ada8cc21baa6900024bb39b3` | `14-角色库/02_服装/现代服装库/06_第一大轮_第3组_11-15.canvas`；`14-角色库/现代服装库/06_第一大轮_第3组_11-15.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `23165e2a3a554201d7acb616890dae3e685706e7` | `14-角色库/02_服装/现代服装库/06_第一大轮_第4组_16-20.canvas`；`14-角色库/现代服装库/06_第一大轮_第4组_16-20.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `23a5aa0f8d494a77958d18e53baec516adf009d8` | `14-角色库/02_服装/现代服装库/06_第一大轮_第5组_21-25.canvas`；`14-角色库/现代服装库/06_第一大轮_第5组_21-25.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `aac8bb0a3a3710d3a08149f3755d1321ea3eabec` | `14-角色库/02_服装/现代服装库/07_第二大轮_总索引.canvas`；`14-角色库/现代服装库/07_第二大轮_总索引.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `7deec4109a7ea9ac7f0e2efaba342f4d8d9b289d` | `14-角色库/02_服装/现代服装库/07_第二大轮_第1组_26-30.canvas`；`14-角色库/现代服装库/07_第二大轮_第1组_26-30.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `b0637209603212861eb7592c62cfbb42d723e964` | `14-角色库/02_服装/现代服装库/07_第二大轮_第2组_31-35.canvas`；`14-角色库/现代服装库/07_第二大轮_第2组_31-35.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `5b5be248152e6d280d103cf969529f9b9f001af4` | `14-角色库/02_服装/现代服装库/07_第二大轮_第3组_36-40.canvas`；`14-角色库/现代服装库/07_第二大轮_第3组_36-40.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `d3fba1d6bc5ac90fff4ffccd052b9192a809e5c6` | `14-角色库/02_服装/现代服装库/07_第二大轮_第4组_41-45.canvas`；`14-角色库/现代服装库/07_第二大轮_第4组_41-45.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `10a7b932520bdd256ce10ee7855ef7ecdf85c918` | `14-角色库/02_服装/现代服装库/07_第二大轮_第5组_46-50.canvas`；`14-角色库/现代服装库/07_第二大轮_第5组_46-50.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `b1315a263c44c5f81daf76b8af7c4b3ddad91f03` | `14-角色库/02_服装/现代服装库/08_第四大轮_第2组_81-85.canvas`；`14-角色库/现代服装库/08_第四大轮_第2组_81-85.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `a106c89d1a237a0aedb0349c022cb8f2c60da4fb` | `14-角色库/02_服装/现代服装库/08_第四大轮_第3组_86-90.canvas`；`14-角色库/现代服装库/08_第四大轮_第3组_86-90.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `4854ac614ecedb3818f8e47f8ded6b5de8d004fb` | `14-角色库/02_服装/现代服装库/08_第四大轮_第4组_91-95.canvas`；`14-角色库/现代服装库/08_第四大轮_第4组_91-95.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `e068755ccee5f6d19a02ee41f77e955608a801fb` | `14-角色库/02_服装/现代服装库/08_第四大轮_第5组_96-98.canvas`；`14-角色库/现代服装库/08_第四大轮_第5组_96-98.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `5b125a0637f24da43ddc1ad34a189ba37bd49633` | `黎黎隆项目/03_角色/角色库/07_工具/角色总Canvas.backup_20260929_2305.canvas`；`黎黎隆项目/03_角色/角色库/07_工具/角色总Canvas.backup_20260929_2325.canvas`；`黎黎隆项目/03_角色/角色库/07_工具/角色总Canvas.backup_20260929_2332.canvas`；`黎黎隆项目/03_角色/角色库/07_工具/角色总Canvas.backup_20260929_2340.canvas`；`黎黎隆项目/03_角色/角色库/07_工具/黎黎隆_角色风格统一_持续发散.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `0de57afdcf92ee40831b2566b7da989a0d415e11` | `黎黎隆项目/03_角色/角色库/07_工具/角色总Canvas.backup_20260930_1406.canvas`；`黎黎隆项目/03_角色/角色库/07_工具/角色总Canvas.backup_20260930_1407.canvas`；`黎黎隆项目/03_角色/角色库/07_工具/角色总Canvas.backup_before_relayout.canvas` | WAIT_REFERENCE_AND_AUTHORITY |
| `b1c33b9ec8910419b79268b670c71eaa55893003` | `黎黎隆项目/04_场景/03_白骨营地/黎黎隆_场景参考_I04_骨骼空港_image-well测试_v1.0.canvas`；`黎黎隆项目/99_归档/场景垃圾桶_20260928/黎黎隆_场景参考_I04_骨骼空港_image-well测试_v1.0.canvas` | WAIT_REFERENCE_AND_AUTHORITY |

首批优先候选（同目录避免相对链接变义）：5b125a组4个时间戳备份 vs 同字节非backup持续发散图；0de57a组2个时间戳备份 vs 同字节backup_before_relayout保留候选。实读两blob分别34节点/29边与298节点/9边；不能按旧或大就删。sub-待删减 实读3节点2边，含待验证、待深拆、待降权任务，不是空图，不删。全树无小于150字节Canvas，这不能证明没有空图。GitHub代码检索索引返回旧commit；本端不能完成冻结树全文件反向引用扫描，本机Git网络不可达；不得将搜索未命中当无引用。删除门：最新main复核目标和保留项同blob或独有证据已归档、全量Markdown/Canvas/JSON/脚本引用与相对引用解析、正式正本身份、历史保留政策、可回滚commit、引用转向或零有效引用；全部通过才逐批删除并同步总表/差量审计。原Canvas删除0；64组待逐组裁决；不修改理论、不删非Canvas。
<!-- CANVAS-CLEANUP-R01-20261209-END -->


## Canvas V4 节点定位增量｜2026-12-09 R06-A01
<!-- CANVAS-V4-BATCH-06A-01 -->
冻结 main `4a5c18e3a561cf1fc9ec9c811875b733bae75db1`；本批读取7个唯一blob，成功7/7；按路径逐项登记，原始节点与边不修改。工单号仅为文本线索。

### `013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_64题材完全节点化总览.canvas`
- blob `f1298325f9c5ec8439dc94e8a48632b3d61f897a`；36节点/18边；类型 text:10,file:18,group:8；重复ID 0；悬空边 0。
- V4 IDs：`root`、`protocol`、`backup`、`A_group`、`A_canvas`、`A_md`、`A_list`、`B_group`、`B_canvas`、`B_md`、`B_list`、`C_group`、`C_canvas`、`C_md`、`C_list`、`D_group`、`D_canvas`、`D_md`、`D_list`、`E_group`、`E_canvas`、`E_md`、`E_list`、`F_group`、`F_canvas`、`F_md`、`F_list`、`G_group`、`G_canvas`、`G_md`、`G_list`、`H_group`、`H_canvas`、`H_md`、`H_list`、`coverage`。
- 工单号候选：无（非归属裁决）。

### `013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_A_恋爱与关系.canvas`
- blob `5aa20d7aa9e4307332be4086caf4db859c4a00cf`；106节点/89边；类型 group:8,text:97,file:1；重复ID 0；悬空边 0。
- V4 IDs：`A0g`、`A1g`、`A2g`、`A3g`、`A4g`、`A5g`、`A6g`、`A7g`、`Ar`、`Am`、`A04`、`A05`、`A08`、`A09`、`A0a`、`A0b`、`A23`、`A25`、`A26`、`A27`、`A01`、`A02`、`A03`、`A06`、`A07`、`A20`、`A21`、`A22`、`A00`、`A24`、`A32`、`A35`、`A36`、`A39`、`A3a`、`A3b`、`A15`、`A19`、`A1a`、`A30`、`A31`、`A33`、`A34`、`A37`、`A38`、`A10`、`A11`、`A12`、`A13`、`A14`、`A16`、`A17`、`A18`、`A1b`、`A48`、`A4a`、`A4b`、`A61`、`A62`、`A63`、`A65`、`A66`、`A67`、`A41`、`A45`、`A46`、`A49`、`A60`、`A64`、`A68`、`A69`、`A6a`、`A6b`、`A28`、`A29`、`A2a`、`A2b`、`A40`、`A42`、`A43`、`A44`、`A47`、`A70`、`A71`、`A72`、`A73`、`A74`、`A75`、`A76`、`A77`、`A78`、`A52`、`A53`、`A55`、`A56`、`A59`、`A5a`、`A5b`、`A79`、`A7a`、`A7b`、`A50`、`A51`、`A54`、`A57`、`A58`。
- 工单号候选：无（非归属裁决）。

### `013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_B_身份阶级与社会位置.canvas`
- blob `ebdfdd0c1b170d3a3fe75fd005a913a57c220fbf`；107节点/0边；类型 text:98,file:1,group:8；重复ID 0；悬空边 0。
- V4 IDs：`Br`、`Bm`、`Bnote`、`B0g`、`B00`、`B01`、`B02`、`B03`、`B04`、`B05`、`B06`、`B07`、`B08`、`B09`、`B0a`、`B0b`、`B1g`、`B10`、`B11`、`B12`、`B13`、`B14`、`B15`、`B16`、`B17`、`B18`、`B19`、`B1a`、`B1b`、`B2g`、`B20`、`B21`、`B22`、`B23`、`B24`、`B25`、`B26`、`B27`、`B28`、`B29`、`B2a`、`B2b`、`B3g`、`B30`、`B31`、`B32`、`B33`、`B34`、`B35`、`B36`、`B37`、`B38`、`B39`、`B3a`、`B3b`、`B4g`、`B40`、`B41`、`B42`、`B43`、`B44`、`B45`、`B46`、`B47`、`B48`、`B49`、`B4a`、`B4b`、`B5g`、`B50`、`B51`、`B52`、`B53`、`B54`、`B55`、`B56`、`B57`、`B58`、`B59`、`B5a`、`B5b`、`B6g`、`B60`、`B61`、`B62`、`B63`、`B64`、`B65`、`B66`、`B67`、`B68`、`B69`、`B6a`、`B6b`、`B7g`、`B70`、`B71`、`B72`、`B73`、`B74`、`B75`、`B76`、`B77`、`B78`、`B79`、`B7a`、`B7b`。
- 工单号候选：无（非归属裁决）。

### `013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_B_身份阶级与社会位置_视觉总览.canvas`
- blob `d10ff3f3e223a31089ced45c61cc75411c48fe70`；18节点/12边；类型 text:16,file:2；重复ID 0；悬空边 0。
- V4 IDs：`hdr`、`md`、`detail`、`wood`、`fire`、`earth`、`metal`、`water`、`b01`、`b02`、`b03`、`b04`、`b05`、`b06`、`b07`、`b08`、`rule`、`cross`。
- 工单号候选：无（非归属裁决）。

### `013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_C_命运改写与信息优势.canvas`
- blob `3425dbebdda6c66898a1113054fc5007a1ea4108`；106节点/89边；类型 text:97,file:1,group:8；重复ID 0；悬空边 0。
- V4 IDs：`Cr`、`Cm`、`C0g`、`C00`、`C01`、`C02`、`C03`、`C04`、`C05`、`C06`、`C07`、`C08`、`C09`、`C0a`、`C0b`、`C1g`、`C10`、`C11`、`C12`、`C13`、`C14`、`C15`、`C16`、`C17`、`C18`、`C19`、`C1a`、`C1b`、`C2g`、`C20`、`C21`、`C22`、`C23`、`C24`、`C25`、`C26`、`C27`、`C28`、`C29`、`C2a`、`C2b`、`C3g`、`C30`、`C31`、`C32`、`C33`、`C34`、`C35`、`C36`、`C37`、`C38`、`C39`、`C3a`、`C3b`、`C4g`、`C40`、`C41`、`C42`、`C43`、`C44`、`C45`、`C46`、`C47`、`C48`、`C49`、`C4a`、`C4b`、`C5g`、`C50`、`C51`、`C52`、`C53`、`C54`、`C55`、`C56`、`C57`、`C58`、`C59`、`C5a`、`C5b`、`C6g`、`C60`、`C61`、`C62`、`C63`、`C64`、`C65`、`C66`、`C67`、`C68`、`C69`、`C6a`、`C6b`、`C7g`、`C70`、`C71`、`C72`、`C73`、`C74`、`C75`、`C76`、`C77`、`C78`、`C79`、`C7a`、`C7b`。
- 工单号候选：无（非归属裁决）。

### `013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_D_能力成长战斗与竞争.canvas`
- blob `372accb571d9bcecc48a9c81f1df39706fbe6c9d`；106节点/89边；类型 text:97,file:1,group:8；重复ID 0；悬空边 0。
- V4 IDs：`Dr`、`Dm`、`D0g`、`D00`、`D01`、`D02`、`D03`、`D04`、`D05`、`D06`、`D07`、`D08`、`D09`、`D0a`、`D0b`、`D1g`、`D10`、`D11`、`D12`、`D13`、`D14`、`D15`、`D16`、`D17`、`D18`、`D19`、`D1a`、`D1b`、`D2g`、`D20`、`D21`、`D22`、`D23`、`D24`、`D25`、`D26`、`D27`、`D28`、`D29`、`D2a`、`D2b`、`D3g`、`D30`、`D31`、`D32`、`D33`、`D34`、`D35`、`D36`、`D37`、`D38`、`D39`、`D3a`、`D3b`、`D4g`、`D40`、`D41`、`D42`、`D43`、`D44`、`D45`、`D46`、`D47`、`D48`、`D49`、`D4a`、`D4b`、`D5g`、`D50`、`D51`、`D52`、`D53`、`D54`、`D55`、`D56`、`D57`、`D58`、`D59`、`D5a`、`D5b`、`D6g`、`D60`、`D61`、`D62`、`D63`、`D64`、`D65`、`D66`、`D67`、`D68`、`D69`、`D6a`、`D6b`、`D7g`、`D70`、`D71`、`D72`、`D73`、`D74`、`D75`、`D76`、`D77`、`D78`、`D79`、`D7a`、`D7b`。
- 工单号候选：无（非归属裁决）。

### `013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_E_悬疑犯罪与危险.canvas`
- blob `69d32591ff80451ecff7867f021866343ac33e04`；106节点/89边；类型 text:97,file:1,group:8；重复ID 0；悬空边 0。
- V4 IDs：`Er`、`Em`、`E0g`、`E00`、`E01`、`E02`、`E03`、`E04`、`E05`、`E06`、`E07`、`E08`、`E09`、`E0a`、`E0b`、`E1g`、`E10`、`E11`、`E12`、`E13`、`E14`、`E15`、`E16`、`E17`、`E18`、`E19`、`E1a`、`E1b`、`E2g`、`E20`、`E21`、`E22`、`E23`、`E24`、`E25`、`E26`、`E27`、`E28`、`E29`、`E2a`、`E2b`、`E3g`、`E30`、`E31`、`E32`、`E33`、`E34`、`E35`、`E36`、`E37`、`E38`、`E39`、`E3a`、`E3b`、`E4g`、`E40`、`E41`、`E42`、`E43`、`E44`、`E45`、`E46`、`E47`、`E48`、`E49`、`E4a`、`E4b`、`E5g`、`E50`、`E51`、`E52`、`E53`、`E54`、`E55`、`E56`、`E57`、`E58`、`E59`、`E5a`、`E5b`、`E6g`、`E60`、`E61`、`E62`、`E63`、`E64`、`E65`、`E66`、`E67`、`E68`、`E69`、`E6a`、`E6b`、`E7g`、`E70`、`E71`、`E72`、`E73`、`E74`、`E75`、`E76`、`E77`、`E78`、`E79`、`E7a`、`E7b`。
- 工单号候选：无（非归属裁决）。

本批新增7个唯一blob，585节点/386边；重复ID 0；悬空边 0。
<!-- CANVAS-V4-BATCH-06A-01-END -->


## Canvas V4 节点定位增量｜2026-12-09 R06-A02
<!-- CANVAS-V4-BATCH-06A-02 -->
冻结 Canvas 源树 `4a5c18e3a561cf1fc9ec9c811875b733bae75db1`；本批读取7个唯一blob，成功7/7；原始Canvas只读。工单号仅为文本线索。

### `013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_F_家庭日常与疗愈.canvas`
- blob `321cdc66df5b38b46d9008f2cd0079e99c14a8e9`；106节点/89边；类型 text:97,file:1,group:8；重复ID 0；悬空边 0。
- V4 IDs：`Fr`、`Fm`、`F0g`、`F00`、`F01`、`F02`、`F03`、`F04`、`F05`、`F06`、`F07`、`F08`、`F09`、`F0a`、`F0b`、`F1g`、`F10`、`F11`、`F12`、`F13`、`F14`、`F15`、`F16`、`F17`、`F18`、`F19`、`F1a`、`F1b`、`F2g`、`F20`、`F21`、`F22`、`F23`、`F24`、`F25`、`F26`、`F27`、`F28`、`F29`、`F2a`、`F2b`、`F3g`、`F30`、`F31`、`F32`、`F33`、`F34`、`F35`、`F36`、`F37`、`F38`、`F39`、`F3a`、`F3b`、`F4g`、`F40`、`F41`、`F42`、`F43`、`F44`、`F45`、`F46`、`F47`、`F48`、`F49`、`F4a`、`F4b`、`F5g`、`F50`、`F51`、`F52`、`F53`、`F54`、`F55`、`F56`、`F57`、`F58`、`F59`、`F5a`、`F5b`、`F6g`、`F60`、`F61`、`F62`、`F63`、`F64`、`F65`、`F66`、`F67`、`F68`、`F69`、`F6a`、`F6b`、`F7g`、`F70`、`F71`、`F72`、`F73`、`F74`、`F75`、`F76`、`F77`、`F78`、`F79`、`F7a`、`F7b`。
- 工单号候选：无（非归属裁决）。

### `013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_G_执念控制与危险关系.canvas`
- blob `e12eb5182e6d25ba5f44571da8ea9a2c8c3ead4f`；106节点/89边；类型 text:97,file:1,group:8；重复ID 0；悬空边 0。
- V4 IDs：`Gr`、`Gm`、`G0g`、`G00`、`G01`、`G02`、`G03`、`G04`、`G05`、`G06`、`G07`、`G08`、`G09`、`G0a`、`G0b`、`G1g`、`G10`、`G11`、`G12`、`G13`、`G14`、`G15`、`G16`、`G17`、`G18`、`G19`、`G1a`、`G1b`、`G2g`、`G20`、`G21`、`G22`、`G23`、`G24`、`G25`、`G26`、`G27`、`G28`、`G29`、`G2a`、`G2b`、`G3g`、`G30`、`G31`、`G32`、`G33`、`G34`、`G35`、`G36`、`G37`、`G38`、`G39`、`G3a`、`G3b`、`G4g`、`G40`、`G41`、`G42`、`G43`、`G44`、`G45`、`G46`、`G47`、`G48`、`G49`、`G4a`、`G4b`、`G5g`、`G50`、`G51`、`G52`、`G53`、`G54`、`G55`、`G56`、`G57`、`G58`、`G59`、`G5a`、`G5b`、`G6g`、`G60`、`G61`、`G62`、`G63`、`G64`、`G65`、`G66`、`G67`、`G68`、`G69`、`G6a`、`G6b`、`G7g`、`G70`、`G71`、`G72`、`G73`、`G74`、`G75`、`G76`、`G77`、`G78`、`G79`、`G7a`、`G7b`。
- 工单号候选：无（非归属裁决）。

### `013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_H_职业现实与行业.canvas`
- blob `a969273adfb2c632c5b4fe3e36cc6a0f382fe8c3`；106节点/89边；类型 text:97,file:1,group:8；重复ID 0；悬空边 0。
- V4 IDs：`Hr`、`Hm`、`H0g`、`H00`、`H01`、`H02`、`H03`、`H04`、`H05`、`H06`、`H07`、`H08`、`H09`、`H0a`、`H0b`、`H1g`、`H10`、`H11`、`H12`、`H13`、`H14`、`H15`、`H16`、`H17`、`H18`、`H19`、`H1a`、`H1b`、`H2g`、`H20`、`H21`、`H22`、`H23`、`H24`、`H25`、`H26`、`H27`、`H28`、`H29`、`H2a`、`H2b`、`H3g`、`H30`、`H31`、`H32`、`H33`、`H34`、`H35`、`H36`、`H37`、`H38`、`H39`、`H3a`、`H3b`、`H4g`、`H40`、`H41`、`H42`、`H43`、`H44`、`H45`、`H46`、`H47`、`H48`、`H49`、`H4a`、`H4b`、`H5g`、`H50`、`H51`、`H52`、`H53`、`H54`、`H55`、`H56`、`H57`、`H58`、`H59`、`H5a`、`H5b`、`H6g`、`H60`、`H61`、`H62`、`H63`、`H64`、`H65`、`H66`、`H67`、`H68`、`H69`、`H6a`、`H6b`、`H7g`、`H70`、`H71`、`H72`、`H73`、`H74`、`H75`、`H76`、`H77`、`H78`、`H79`、`H7a`、`H7b`。
- 工单号候选：无（非归属裁决）。

### `013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/韩漫题材对象行为库_十元分析总览.canvas`
- blob `727ce599107c46aed8c69f223692a707bc728be3`；61节点/60边；类型 group:4,text:30,file:27；重复ID 0；悬空边 0。
- V4 IDs：`g1`、`g2`、`g3`、`g4`、`root`、`index`、`index_a`、`genre`、`genre_a`、`subject`、`subject_a`、`relation`、`relation_a`、`objects`、`objects_a`、`actions`、`actions_a`、`chains`、`chains_a`、`rewards`、`rewards_a`、`generator`、`generator_a`、`platform`、`platform_a`、`speech`、`speech_a`、`state`、`state_a`、`rules`、`rules_a`、`table`、`table_a`、`subrel`、`subrel_a`、`actdyn`、`actdyn_a`、`interface`、`interface_a`、`deep`、`deep_a`、`fusion`、`fusion_a`、`themes`、`themes_a`、`relations`、`relations_a`、`length`、`length_a`、`ethics`、`ethics_a`、`audit_old`、`audit_old_a`、`audit_new`、`audit_new_a`、`template`、`template_a`、`templateA`、`templateA_a`、`gate`、`maint`。
- 工单号候选：无（非归属裁决）。

### `02-五大主题/电影主题研究/五维主题感受词库_V1.canvas`
- blob `49de72c0ed6d9cb4659b1d2390de83943f1a3624`；9节点/8边；类型 text:8,file:1；重复ID 0；悬空边 0。
- V4 IDs：`intro`、`dimension0`、`dimension1`、`dimension2`、`dimension3`、`dimension4`、`topology`、`method`、`file`。
- 工单号候选：无（非归属裁决）。

### `05-银矿库/五大主题仓库/01-命运 xz+nz/命运主题电影可视化.canvas`
- blob `66d0db31a845110d4e55ef76bcaf3e4f13edf0d7`；17节点/15边；类型 group:1,text:9,file:7；重复ID 0；悬空边 0。
- V4 IDs：`FATE_GROUP`、`FATE_HUB`、`FATE_REL_HEAD`、`FATE_FILM_HEAD`、`FATE_RESEARCH`、`FATE_INDEX`、`FATE_FOOT`、`FATE_REL_0`、`FATE_REL_1`、`FATE_REL_2`、`FATE_REL_3`、`FATE_REL_4`、`FATE_FILM_C3`、`FATE_FILM_C6`、`FATE_FILM_C8`、`FATE_FILM_C19`、`FATE_FILM_C21`。
- 工单号候选：无（非归属裁决）。

### `05-银矿库/五大主题仓库/02-时间 xn+z/时间主题电影分析.canvas`
- blob `23a7412bebb352ff275160fdbaa4b662c9fe8d58`；216节点/77边；类型 group:12,text:196,file:8；重复ID 0；悬空边 0。
- V4 IDs：`G_rule`、`rule_h`、`rule_c`、`rule_m`、`rule_d`、`rule_l`、`G_films`、`films_h`、`hubA`、`f5`、`f7`、`f9`、`f19`、`hubB`、`f6`、`f10`、`f16`、`f18`、`hubC`、`f11`、`f12`、`f13`、`f14`、`hubD`、`f2`、`f3`、`f4`、`f15`、`hubE`、`f1`、`f8`、`f17`、`f20`、`G_audit`、`audit_h`、`audit_2`、`audit_3`、`audit_4`、`audit_5`、`G_R2`、`r2_title`、`r2_deep_0`、`r2_deep_1`、`r2_deep_2`、`r2_deep_3`、`r2_deep_4`、`r2_deep_5`、`G_R2_FILMS`、`r2_explain`、`r2_film_0`、`r2_film_1`、`r2_film_2`、`r2_film_3`、`r2_film_4`、`r2_film_5`、`r2_film_6`、`r2_film_7`、`r2_film_8`、`r2_film_9`、`r2_film_10`、`r2_film_11`、`r2_film_12`、`r2_film_13`、`r2_film_14`、`r2_film_15`、`r2_film_16`、`r2_film_17`、`r2_film_18`、`r2_film_19`、`r2_film_20`、`r2_film_21`、`r2_film_22`、`r2_film_23`、`r2_film_24`、`G_R2_VER`、`r2_gate_a`、`r2_gate_b`、`Pianist_R1_group`、`Pianist_R1_head`、`Pianist_R1_P-01`、`Pianist_R1_P-02`、`Pianist_R1_P-03`、`Pianist_R1_P-04`、`Pianist_R1_P-05`、`Pianist_R1_P-06`、`Pianist_R1_P-07`、`Pianist_R1_P-08`、`Pianist_R3_title`、`Pianist_R3_A`、`Pianist_R3_B`、`Pianist_R3_C`、`Pianist_R3_Roles`、`Pianist_R3_Variables`、`Pianist_R3_Craft`、`Pianist_R3_Counter`、`Pianist_R3_Theme`、`Pianist_R3_Evidence`、`Pianist_R3_Fang_Object`、`Pianist_R3_Fang_Themes`、`Pianist_R3_Fang_Relations`、`Pianist_R4_title`、`Pianist_R4_symbols`、`Pianist_R4_themes`、`Pianist_R4_chain`、`Pianist_R4_R01`、`Pianist_R4_R02`、`Pianist_R4_R03`、`Pianist_R4_R04`、`Pianist_R4_R05`、`Pianist_R4_R06`、`Pianist_R4_R07`、`Pianist_R4_R08`、`Pianist_R4_R09`、`Pianist_R4_R10`、`Pianist_R4_R11`、`Pianist_R4_R12`、`Pianist_R4_transfer`、`Pianist_R4_test`、`Pianist_R4_gate`、`G_time_graph_45_20261102`、`topology_time_title_20261102`、`time_graph_f01_20261102`、`time_graph_f02_20261102`、`time_graph_f03_20261102`、`time_graph_f04_20261102`、`time_graph_f05_20261102`、`time_graph_f06_20261102`、`time_graph_f07_20261102`、`time_graph_f08_20261102`、`time_graph_f09_20261102`、`time_graph_f10_20261102`、`time_graph_f11_20261102`、`time_graph_f12_20261102`、`time_graph_f13_20261102`、`time_graph_f14_20261102`、`time_graph_f15_20261102`、`time_graph_f16_20261102`、`time_graph_f17_20261102`、`time_graph_f18_20261102`、`time_graph_f19_20261102`、`time_graph_f20_20261102`、`time_graph_f21_20261102`、`time_graph_f22_20261102`、`time_graph_f23_20261102`、`time_graph_f24_20261102`、`time_graph_f25_20261102`、`time_graph_f26_20261102`、`time_graph_f27_20261102`、`time_graph_f28_20261102`、`time_graph_f29_20261102`、`time_graph_f30_20261102`、`time_graph_f31_20261102`、`time_graph_f32_20261102`、`time_graph_f33_20261102`、`time_graph_f34_20261102`、`time_graph_f35_20261102`、`time_graph_f36_20261102`、`time_graph_f37_20261102`、`time_graph_f38_20261102`、`time_graph_f39_20261102`、`time_graph_f40_20261102`、`time_graph_f41_20261102`、`time_graph_f42_20261102`、`time_graph_f43_20261102`、`time_graph_f44_20261102`、`time_graph_f45_20261102`、`time_graph_summary_20261102`、`TIME_MAIN_MD_FAN_GROUP_20261105`、`TIME_MAIN_MD_FAN_HUB_20261105`、`TIME_MAIN_FILE_C05_20261105`、`TIME_MAIN_FILE_C09_20261105`、`TIME_MAIN_FILE_C10_20261105`、`TIME_MAIN_FILE_C14_20261105`、`TIME_MAIN_FILE_C17_20261105`、`TIME_MAIN_FILE_C02_20261105`、`TIME_MAIN_FILE_C01_20261105`、`TIME_CAUSE_100_GROUP`、`TIME_CAUSE_100_HUB`、`TIME_CAUSE_100_LEFT`、`TIME_CAUSE_100_RIGHT`、`TIME_CAUSE_100_DATA`、`TIME_CAUSE_100_MECHANISM`、`TIME_CAUSE_100_EVIDENCE`、`TIME_CAUSE_100_BACK`、`TIME_CAUSE_FIVE_CLASS_20261105_HUB`、`TIME_CAUSE_FIVE_CLASS_20261105_TYPE_A`、`TIME_CAUSE_FIVE_CLASS_20261105_TYPE_B`、`TIME_CAUSE_FIVE_CLASS_20261105_TYPE_C`、`TIME_CAUSE_FIVE_CLASS_20261105_PENALTY`、`TIME_CAUSE_FIVE_CLASS_20261105_RIVER`、`TIME_CAUSE_FIVE_CLASS_20261105_LOVE`、`TIME_CAUSE_FIVE_CLASS_20261105_GATE`、`TIME_CAUSE_FIVE_CLASS_20261105_SOURCE`、`TIME_CAUSE_FIVE_CLASS_20261105_BEFORE`、`TIME_CAUSE_FIVE_CLASS_20261105_ROLES`、`TIME_CAUSE_FIVE_CLASS_20261105_ORIGINAL`、`TIME_CAUSE_FIVE_CLASS_20261105_VERDICT`、`TIME_CAUSE_FIVE_CLASS_20261105_REFS`、`TIME_CAUSE_FIVE_CLASS_20261105_TEST`、`TIME_CAUSE_FIVE_CLASS_20261105_STOP`、`DUAL_SELF_RESTRAINT_PRIORITY_20261105_GROUP`、`DUAL_SELF_RESTRAINT_PRIORITY_20261105_HEADER`、`DUAL_SELF_RESTRAINT_PRIORITY_20261105_MAP`、`DUAL_SELF_RESTRAINT_PRIORITY_20261105_PALM`、`DUAL_SELF_RESTRAINT_PRIORITY_20261105_CHECK`、`PRIORITY_DUALLOOP_20261105_TOP`、`PRIORITY_DUALLOOP_20261105_PALM`、`PRIORITY_DUALLOOP_20261105_MAP`、`PRIORITY_DUALLOOP_20261105_CHECK`、`ROLE_FIRST_TENYUAN_20261105_G`、`ROLE_FIRST_TENYUAN_20261105_H`、`ROLE_FIRST_TENYUAN_20261105_F`、`ROLE_FIRST_TENYUAN_20261105_M`、`ROLE_FIRST_TENYUAN_20261105_L`、`ROLE_FIRST_TENYUAN_20261105_R`、`ROLE_FIRST_TENYUAN_20261105_C`。
- 工单号候选：无（非归属裁决）。

本批新增7个唯一blob，621节点/427边；重复ID 0；悬空边 0。
<!-- CANVAS-V4-BATCH-06A-02-END -->


## Canvas V4 节点定位增量｜2026-12-09 R06-A03
<!-- CANVAS-V4-BATCH-06A-03 -->
冻结 Canvas 源树 `4a5c18e3a561cf1fc9ec9c811875b733bae75db1`；本批读取7个唯一blob，成功7/7；原始Canvas只读。工单号仅为文本线索。

### `05-银矿库/五大主题仓库/03-因果 zx+nx/因果主题电影可视化.canvas`
- blob `0c7b935e73f3f5b813f2b0b696ea41c84b0f96bd`；12节点/10边；类型 group:1,text:8,file:3；重复ID 0；悬空边 0。
- V4 IDs：`CAUSE_GROUP`、`CAUSE_HUB`、`CAUSE_REL_HEAD`、`CAUSE_FILM_HEAD`、`CAUSE_RESEARCH`、`CAUSE_INDEX`、`CAUSE_FOOT`、`CAUSE_REL_0`、`CAUSE_REL_1`、`CAUSE_REL_2`、`CAUSE_REL_3`、`CAUSE_FILM_C23`。
- 工单号候选：无（非归属裁决）。

### `05-银矿库/五大主题仓库/04-本体 zn+x/本体主题电影可视化.canvas`
- blob `e8fe8d8babc4a7ad8aa2be9057af8e70f8fa169b`；17节点/15边；类型 group:1,text:9,file:7；重复ID 0；悬空边 0。
- V4 IDs：`ONTOLOGY_GROUP`、`ONTOLOGY_HUB`、`ONTOLOGY_REL_HEAD`、`ONTOLOGY_FILM_HEAD`、`ONTOLOGY_RESEARCH`、`ONTOLOGY_INDEX`、`ONTOLOGY_FOOT`、`ONTOLOGY_REL_0`、`ONTOLOGY_REL_1`、`ONTOLOGY_REL_2`、`ONTOLOGY_REL_3`、`ONTOLOGY_REL_4`、`ONTOLOGY_FILM_C13`、`ONTOLOGY_FILM_C15`、`ONTOLOGY_FILM_C18`、`ONTOLOGY_FILM_C20`、`ONTOLOGY_FILM_C22`。
- 工单号候选：无（非归属裁决）。

### `05-银矿库/五大主题仓库/05-空间 x并z+n/空间主题电影可视化.canvas`
- blob `c1362025e1f48424876fa53f27049ed8d7deab99`；16节点/14边；类型 group:1,text:9,file:6；重复ID 0；悬空边 0。
- V4 IDs：`SPACE_GROUP`、`SPACE_HUB`、`SPACE_REL_HEAD`、`SPACE_FILM_HEAD`、`SPACE_RESEARCH`、`SPACE_INDEX`、`SPACE_FOOT`、`SPACE_REL_0`、`SPACE_REL_1`、`SPACE_REL_2`、`SPACE_REL_3`、`SPACE_REL_4`、`SPACE_FILM_C7`、`SPACE_FILM_C11`、`SPACE_FILM_C12`、`SPACE_FILM_C16`。
- 工单号候选：无（非归属裁决）。

### `05-银矿库/角色库/发型库总表/女性发型库_总索引.canvas`
- blob `95b21b9eeb90ec85443d96f5e071ea6251aa566e`；25节点/23边；类型 text:11,file:14；重复ID 0；悬空边 0。
- V4 IDs：`title`、`master`、`master-card`、`bangs`、`bangs-card`、`batch01`、`batch01-card`、`batch02`、`batch02-card`、`batch03`、`batch03-card`、`batch04`、`batch04-manifest`、`batch04-card`、`batch06`、`batch06-manifest`、`batch06-card`、`batch07`、`batch07-manifest`、`batch07-card`、`status`、`r1-source-pool`、`r1-source-manifest`、`r1-source-card`、`r2-manifest`。
- 工单号候选：无（非归属裁决）。

### `05-银矿库/角色库/发型库总表/女性发型库总表.canvas`
- blob `997c71db1521206af3050a7f325be6b0b1e56018`；25节点/15边；类型 group:8,text:16,file:1；重复ID 0；悬空边 0。
- V4 IDs：`group_bangs`、`group_ponytail`、`group_short`、`group_curl`、`group_hime`、`group_twintail`、`group_wolf`、`group_audit`、`title_female_hair_master`、`file_bangs98`、`card_bangs_master`、`img_ponytail`、`card_ponytail`、`8bea4fd636078e4e`、`img_short`、`card_short`、`img_hime`、`card_hime`、`img_twintail`、`card_twintail`、`img_wolf`、`card_wolf`、`img_curl`、`card_curl`、`card_audit`。
- 工单号候选：无（非归属裁决）。

### `05-银矿库/角色库/发型库总表/女性发型库总表_主要类型真实参考批次02.canvas`
- blob `ac43845b62e4a9ab9ccd14a01bba3955e459a927`；42节点/9边；类型 group:8,text:34；重复ID 0；悬空边 0。
- V4 IDs：`group_bun_batch02`、`group_braid_batch02`、`group_halfup_batch02`、`group_updo_batch02`、`group_long_batch02`、`group_specialcut_batch02`、`group_undercut_batch02`、`group_natural_batch02`、`title_batch02`、`img_bun_1_batch02`、`img_bun_2_batch02`、`img_bun_3_batch02`、`summary_bun_batch02`、`img_halfup_1_batch02`、`img_halfup_2_batch02`、`summary_halfup_batch02`、`img_braid_1_batch02`、`img_braid_2_batch02`、`img_braid_3_batch02`、`summary_braid_batch02`、`img_halfup_3_batch02`、`img_updo_1_batch02`、`img_updo_2_batch02`、`img_updo_3_batch02`、`summary_updo_batch02`、`img_long_1_batch02`、`img_long_2_batch02`、`img_long_3_batch02`、`summary_long_batch02`、`img_specialcut_1_batch02`、`img_specialcut_2_batch02`、`img_specialcut_3_batch02`、`summary_specialcut_batch02`、`img_undercut_1_batch02`、`img_undercut_2_batch02`、`img_undercut_3_batch02`、`summary_undercut_batch02`、`img_natural_1_batch02`、`coverage_batch02`、`img_natural_2_batch02`、`summary_natural_batch02`、`img_natural_3_batch02`。
- 工单号候选：无（非归属裁决）。

### `05-银矿库/角色库/发型库总表/女性发型库总表_偏好方向批次07_长款Hush轻狼尾.canvas`
- blob `8ab7d95f67a3d41c4d6434fc2e8db5f57898f62b`；10节点/4边；类型 text:6,file:4；重复ID 0；悬空边 0。
- V4 IDs：`title`、`definition`、`ref-01`、`card-01`、`ref-02`、`card-02`、`ref-03`、`card-03`、`ref-04`、`card-04`。
- 工单号候选：无（非归属裁决）。

本批新增7个唯一blob，147节点/90边；重复ID 0；悬空边 0。
<!-- CANVAS-V4-BATCH-06A-03-END -->


## Canvas V4 节点定位增量｜2026-12-09 R06-A04
<!-- CANVAS-V4-BATCH-06A-04 -->
冻结 Canvas 源树 `4a5c18e3a561cf1fc9ec9c811875b733bae75db1`；本批读取7个唯一blob，成功7/7；原始Canvas只读。工单号仅为文本线索。

### `05-银矿库/角色库/发型库总表/女性发型库总表_定向配图批次06.canvas`
- blob `97886f9a0833f18c9ea677b94fc7214ee99e92e0`；19节点/6边；类型 text:13,file:6；重复ID 0；悬空边 0。
- V4 IDs：`title`、`ref-01`、`src-01`、`card-01`、`ref-02`、`src-02`、`card-02`、`ref-03`、`src-03`、`card-03`、`ref-04`、`src-04`、`card-04`、`ref-05`、`src-05`、`card-05`、`ref-06`、`src-06`、`card-06`。
- 工单号候选：无（非归属裁决）。

### `05-银矿库/角色库/发型库总表/女性发型库总表_本地配图证据批次03.canvas`
- blob `eaf440737374a111a99763a45e7e9c24e4959cd8`；29节点/9边；类型 text:20,file:9；重复ID 0；悬空边 0。
- V4 IDs：`title`、`ref-01`、`src-01`、`card-01`、`ref-02`、`src-02`、`card-02`、`ref-03`、`src-03`、`card-03`、`ref-04`、`src-04`、`card-04`、`ref-05`、`src-05`、`card-05`、`ref-06`、`src-06`、`card-06`、`ref-07`、`src-07`、`card-07`、`ref-08`、`src-08`、`card-08`、`ref-09`、`src-09`、`card-09`、`coverage`。
- 工单号候选：无（非归属裁决）。

### `05-银矿库/角色库/发型库总表/女性发型库总表_本地配图证据批次04.canvas`
- blob `2aae3242844d45c68302775b415a6f47a8b94aea`；34节点/11边；类型 text:23,file:11；重复ID 0；悬空边 0。
- V4 IDs：`title`、`ref-01`、`src-01`、`card-01`、`ref-02`、`src-02`、`card-02`、`ref-03`、`src-03`、`card-03`、`ref-04`、`src-04`、`card-04`、`ref-05`、`src-05`、`card-05`、`ref-06`、`src-06`、`card-06`、`ref-07`、`src-07`、`card-07`、`ref-08`、`src-08`、`card-08`、`ref-09`、`src-09`、`card-09`、`ref-10`、`src-10`、`card-10`、`ref-11`、`src-11`、`card-11`。
- 工单号候选：无（非归属裁决）。

### `05-银矿库/角色库/发型库总表/女性发型库总表_真实网络参考子型批次01.canvas`
- blob `8da6dc5c7b49e68c8e3587deb9b0cabcbb40617c`；36节点/7边；类型 group:6,text:25,file:5；重复ID 0；悬空边 0。
- V4 IDs：`group_ponytail_batch01`、`group_short_batch01`、`group_curl_batch01`、`group_hime_batch01`、`group_twintail_batch01`、`group_wolf_batch01`、`title_real_subtypes_batch01`、`img_ponytail_1_batch01`、`img_ponytail_2_batch01`、`img_ponytail_3_batch01`、`summary_ponytail_batch01`、`img_short_1_batch01`、`img_short_2_batch01`、`summary_short_batch01`、`img_short_3_batch01`、`img_curl_1_batch01`、`img_curl_2_batch01`、`img_curl_3_batch01`、`summary_curl_batch01`、`img_hime_1_batch01`、`img_hime_2_batch01`、`img_hime_3_batch01`、`summary_hime_batch01`、`img_twintail_2_batch01`、`img_twintail_3_batch01`、`summary_twintail_batch01`、`audit_batch01`、`790c1e6b51ececc2`、`9771ca863841f4b5`、`66b197c22aa3cf77`、`048cac891b8a7464`、`img_wolf_1_batch01`、`img_wolf_2_batch01`、`summary_wolf_batch01`、`img_wolf_3_batch01`、`da213ab21eaba15e`。
- 工单号候选：无（非归属裁决）。

### `05-银矿库/角色库/发型库总表/高质量中国女性发型人像图源池.canvas`
- blob `bb5d2e8b9fe1033c80aa64e89434f2b1768429cb`；28节点/12边；类型 text:14,group:2,file:12；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group-hime`、`group-layer`、`ref-01`、`card-01`、`ref-02`、`card-02`、`ref-03`、`card-03`、`ref-04`、`card-04`、`ref-05`、`card-05`、`ref-07`、`card-07`、`ref-08`、`card-08`、`ref-10`、`card-10`、`ref-11`、`card-11`、`ref-13`、`card-13`、`ref-14`、`card-14`、`ref-15`、`card-15`、`audit`。
- 工单号候选：无（非归属裁决）。

### `05-银矿库/角色库的/比例风格库/角色比例风格谱系.canvas`
- blob `fc09bfad0d4926f52b20ed7101e03038888acffa`；54节点/0边；类型 group:15,text:21,link:16,file:2；重复ID 0；悬空边 0。
- V4 IDs：`g1`、`g2`、`g3`、`g4`、`g5`、`g6`、`g7`、`g8`、`g9`、`g10`、`g11`、`g12`、`header`、`t1`、`t2`、`t3`、`t7`、`l1`、`l2`、`t4`、`l7`、`t10`、`l10`、`l4`、`fbad84d24b6d87ff`、`t5`、`l5`、`t8`、`l8`、`t11`、`l11`、`summary`、`fc5fdee582ec8b50`、`l3`、`t6`、`l6`、`t9`、`l9`、`t12`、`l12`、`ratio-ref-original-group`、`ratio-ref-original-title`、`ratio-reference-candidates`、`ratio-reference-intro`、`ratio-src-01`、`ratio-note-01`、`ratio-src-02`、`ratio-note-02`、`ratio-src-03`、`ratio-note-03`、`ratio-src-04`、`ratio-note-04`、`ratio-ref-workflow`、`ratio-ref-workflow-card`。
- 工单号候选：无（非归属裁决）。

### `05-银矿库/设计语法库_书籍封面/书籍封面设计语法.canvas`
- blob `98cc47d5d9a64be70216abd7ac4e0248dc6d92fa`；28节点/28边；类型 text:28；重复ID 0；悬空边 0。
- V4 IDs：`root`、`branch1`、`branch3`、`branch4`、`whitespace_less`、`whitespace_more`、`colorfill`、`birth`、`pair`、`table`、`focus`、`dotrepeat`、`facesplit`、`dotdisperse`、`dottext`、`point`、`face`、`line`、`linesplit`、`spaceshape`、`facetheme`、`volume`、`mixmode`、`picmode`、`highrate`、`lowrate`、`textmode`、`branch2`。
- 工单号候选：无（非归属裁决）。

本批新增7个唯一blob，228节点/73边；重复ID 0；悬空边 0。
<!-- CANVAS-V4-BATCH-06A-04-END -->


## Canvas V4 节点定位增量｜2026-12-09 R06-A05
<!-- CANVAS-V4-BATCH-06A-05 -->
冻结 Canvas 源树 `4a5c18e3a561cf1fc9ec9c811875b733bae75db1`；本批读取7个唯一blob，成功7/7；原始Canvas只读。工单号仅为文本线索。

### `07-Codex大脑库/Hirayasumi_is-a漫画名词素材库_试作.canvas`
- blob `4c5a6855720ed3c28e89d9f564b5c6e868d36484`；150节点/149边；类型 text:149,file:1；重复ID 0；悬空边 0。
- V4 IDs：`root`、`definition`、`legend`、`source_file`、`person_h`、`person_0`、`person_1`、`person_2`、`person_3`、`person_4`、`person_5`、`person_6`、`person_7`、`person_8`、`person_9`、`relation_h`、`relation_0`、`relation_1`、`relation_2`、`relation_3`、`relation_4`、`relation_5`、`relation_6`、`relation_7`、`relation_8`、`relation_9`、`space_h`、`space_0`、`space_1`、`space_2`、`space_3`、`space_4`、`space_5`、`space_6`、`space_7`、`space_8`、`space_9`、`space_10`、`space_11`、`scene_h`、`scene_0`、`scene_1`、`scene_2`、`scene_3`、`scene_4`、`scene_5`、`scene_6`、`scene_7`、`scene_8`、`scene_9`、`scene_10`、`scene_11`、`clothing_h`、`clothing_0`、`clothing_1`、`clothing_2`、`clothing_3`、`clothing_4`、`clothing_5`、`clothing_6`、`clothing_7`、`clothing_8`、`clothing_9`、`prop_h`、`prop_0`、`prop_1`、`prop_2`、`prop_3`、`prop_4`、`prop_5`、`prop_6`、`prop_7`、`prop_8`、`prop_9`、`prop_10`、`prop_11`、`component_h`、`component_0`、`component_1`、`component_2`、`component_3`、`component_4`、`component_5`、`component_6`、`component_7`、`component_8`、`component_9`、`component_10`、`motif_h`、`motif_0`、`motif_1`、`motif_2`、`motif_3`、`motif_4`、`motif_5`、`motif_6`、`motif_7`、`motif_8`、`motif_9`、`motif_10`、`motif_11`、`visual_h`、`visual_0`、`visual_1`、`visual_2`、`visual_3`、`visual_4`、`visual_5`、`visual_6`、`visual_7`、`visual_8`、`visual_9`、`visual_10`、`visual_11`、`shot_h`、`shot_0`、`shot_1`、`shot_2`、`shot_3`、`shot_4`、`shot_5`、`shot_6`、`shot_7`、`shot_8`、`shot_9`、`shot_10`、`shot_11`、`tenyuan_h`、`tenyuan_main`、`tenyuan_second`、`tenyuan_motion`、`exclude`、`test`、`query_h`、`query_cn`、`query_jp`、`query_en`、`creation_h`、`creation_illust`、`creation_storyboard`、`creation_character`、`creation_env`、`boundary`、`source_note`、`story_h`、`story_layers`、`story_formula`、`story_seed`、`story_chapters`、`story_usage`。
- 工单号候选：无（非归属裁决）。

### `07-Codex大脑库/_brain-map/sub-F12素材.canvas`
- blob `c9a809bf55af70cda8ab369d5e5731ae756f96c0`；5节点/3边；类型 text:4,file:1；重复ID 0；悬空边 0。
- V4 IDs：`c1`、`c2`、`c4`、`c5`、`c3`。
- 工单号候选：无（非归属裁决）。

### `07-Codex大脑库/_brain-map/sub-五大主题.canvas`
- blob `e317f4d9e60c92b19f10b825795c988fb396d208`；6节点/2边；类型 text:5,file:1；重复ID 0；悬空边 0。
- V4 IDs：`b1`、`b2`、`b3`、`b4`、`b5`、`b6`。
- 工单号候选：无（非归属裁决）。

### `07-Codex大脑库/_brain-map/sub-十元语义.canvas`
- blob `752b67cfb6bfb5b2425d54d910a120f03089590a`；5节点/2边；类型 text:4,file:1；重复ID 0；悬空边 0。
- V4 IDs：`a1`、`a2`、`a3`、`a4`、`a5`。
- 工单号候选：无（非归属裁决）。

### `07-Codex大脑库/_brain-map/sub-母型.canvas`
- blob `a4e1a10c8c1b7e8908b8bf1bec9936ca0f8266f8`；6节点/2边；类型 text:5,file:1；重复ID 0；悬空边 0。
- V4 IDs：`d1`、`d4`、`d5`、`d6`、`d3`、`d2`。
- 工单号候选：无（非归属裁决）。

### `07-Codex大脑库/_brain-map/ten-yuan-root.canvas`
- blob `36f437c44966704600f16462e40fa8cfb71ebc20`；5节点/4边；类型 file:5；重复ID 0；悬空边 0。
- V4 IDs：`n1`、`n2`、`n3`、`n4`、`n5`。
- 工单号候选：无（非归属裁决）。

### `07-Codex大脑库/skills/vision-scale/通用视野系统.canvas`
- blob `2c8c17564f4300c6d85be6439ca97ac05288cd9e`；31节点/17边；类型 group:4,text:27；重复ID 0；悬空边 0。
- V4 IDs：`g-b`、`sv-hierarchy-map`、`g-a`、`sv-center-order`、`a0`、`a1`、`a2`、`a3`、`a4`、`b0`、`b1`、`b2`、`sv-center-primary`、`sv-center-secondary`、`b3`、`b4`、`b5`、`46fdc61302c1c352`、`7686dd83e226ef89`、`aef3ca5766f913f6`、`99f4f99eec1378aa`、`ce7ad68022dbe5a5`、`a686e9e27cb00903`、`cae0f83b15316c86`、`9524e9dc83c8dd7f`、`4caa5eca24750b1c`、`17c7c203793c00c7`、`3800681c97496878`、`d550be22db36ea7f`、`4f777b2fb28f7025`、`sv-hierarchy-text-tree-20261204`。
- 工单号候选：674-27、674-294、674-148（非归属裁决）。

本批成功7/7，208节点/179边；重复ID 0；悬空边 0。
<!-- CANVAS-V4-BATCH-06A-05-END -->


## Canvas V4 节点定位增量｜2026-12-09 R06-A06
<!-- CANVAS-V4-BATCH-06A-06 -->
冻结 Canvas 源树 `4a5c18e3a561cf1fc9ec9c811875b733bae75db1`；本批读取7个唯一blob，成功7/7；原始Canvas只读。工单号仅为文本线索。

### `09-给674（我）用的库/09-方法论与工作流/AI合作.canvas`
- blob `de74db48c0857b4e5a477d090097b09bde272886`；7节点/0边；类型 text:7；重复ID 0；悬空边 0。
- V4 IDs：`0c44828a451eaa25`、`fff79508b9bc2cc7`、`95015303f0979de7`、`d760e16ed224ea1e`、`5c616d70357dd9a5`、`b3a841bcf24f6f19`、`fb5efe8d79e7b062`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/09-方法论与工作流/学Codex发散树.canvas`
- blob `343bd54a25de113d9f9413c52cea75578fd78347`；17节点/16边；类型 group:4,text:12,file:1；重复ID 0；悬空边 0。
- V4 IDs：`grp3`、`grp1`、`grp2`、`grp4`、`g3_1`、`g3_3`、`g3_2n`、`root`、`g1_1`、`g1_2`、`g1_3`、`g4_1`、`g4_2`、`g2_1`、`g2_2`、`g2_3`、`g2_4`。
- 工单号候选：674-342（非归属裁决）。

### `09-给674（我）用的库/09-方法论与工作流/学Codex发散树_03_子代理.canvas`
- blob `62eba512a65729d422f1310679d1f97fcbce3d42`；3节点/2边；类型 text:3；重复ID 0；悬空边 0。
- V4 IDs：`ag_root`、`ag_how`、`ag_flow`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/assets/未命名/未命名 1/AI_Almost_Anything_Knowledge_Map.canvas`
- blob `d7522836e3d69780b33c896b697abbaeac31f835`；14节点/7边；类型 text:11,file:3；重复ID 0；悬空边 0。
- V4 IDs：`multimodal`、`foundation`、`generation`、`detail_md`、`glossary`、`center`、`348781129590825d`、`research`、`data`、`search_map`、`mapping`、`read_order`、`agent`、`architecture`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/assets/未命名/未命名/赛博朋克美学.canvas`
- blob `54ef70edc67697edaa6d075058f4f0b6bdd72793`；8节点/5边；类型 text:1,file:7；重复ID 0；悬空边 0。
- V4 IDs：`topic`、`concepts`、`works`、`visuals`、`refs`、`questions`、`images`、`local_image_demo`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/npr.canvas`
- blob `84c2526ba7c1ee016f854121e0e77d99174c61e3`；9节点/2边；类型 text:8,file:1；重复ID 0；悬空边 0。
- V4 IDs：`adf57317760b36d4`、`4169d38a2b5c30e8`、`360ff79235719d06`、`d5af3dae6d214885`、`60c767c617c168cf`、`9323a19f544bf380`、`a9890b133d62c430`、`ca782164ee998a7b`、`f9bcfe75c948822b`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/三元理论/五行十元/三元.canvas`
- blob `9da0e4938ebcf97aab7eaebf8b9c4bd7f9a9a981`；21节点/15边；类型 text:15,file:6；重复ID 0；悬空边 0。
- V4 IDs：`aeda7c21ebd274ce`、`7337d606ca53c39d`、`a29eed421ad66192`、`3151b8dcea3d57aa`、`c1f99b46184508ee`、`e2f581200b3f5b0e`、`6c8b1eb92b4ff117`、`28ce29e81498efbb`、`ed4834d9aa4a2dbd`、`92f8a6bdbeb44f75`、`cea1bd6f0d5d7ca4`、`b8914c11bc39a01b`、`1f1d678e33ba4318`、`a71e6694e20bdb5d`、`0e32b23740862645`、`e742c29f284d4240`、`9c2144c02bed431d`、`f51770b4276ee541`、`8a2eb43fae067620`、`538173b7503ed057`、`fa9d5f72d7953aa7`。
- 工单号候选：无（非归属裁决）。

本批成功7/7，79节点/47边；重复ID 0；悬空边 0。
<!-- CANVAS-V4-BATCH-06A-06-END -->


## Canvas V4 节点定位增量｜2026-12-09 R06-A07
<!-- CANVAS-V4-BATCH-06A-07 -->
冻结 Canvas 源树 `4a5c18e3a561cf1fc9ec9c811875b733bae75db1`；本批读取7个唯一blob，成功7/7；原始Canvas只读。工单号仅为文本线索。

### `09-给674（我）用的库/三库试验/三库试验总览.canvas`
- blob `e662671bbf1c5762be192cd51576d42330a63fda`；9节点/12边；类型 file:9；重复ID 0；悬空边 0。
- V4 IDs：`root`、`fantasy_recipe`、`fantasy_nouns`、`fantasy_draw`、`portal_recipe`、`portal_nouns`、`portal_draw`、`behavior`、`analysis`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/旅游攻略/北滘半日游_文艺与小店.canvas`
- blob `8ef1ed4284dd3740a91b98931e8a5750ca82f992`；13节点/12边；类型 text:13；重复ID 0；悬空边 0。
- V4 IDs：`center`、`route-a`、`hem`、`huideri`、`dessert-a`、`route-b`、`heyuan`、`dessert-b`、`optional`、`decision`、`transport`、`budget`、`links`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/旅游攻略/北滘半日游人格讨论/北滘半日游_双人格十轮讨论.canvas`
- blob `844265e588e205ef8f5addc0b3b83ffae050bb46`；16节点/15边；类型 text:16；重复ID 0；悬空边 0。
- V4 IDs：`center`、`a`、`b`、`r1`、`r2`、`r3`、`r4`、`r5`、`r6`、`r7`、`r8`、`r9`、`r10`、`final`、`rule`、`source`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/乌托邦仙境_is-a名词素材库.canvas`
- blob `65a556ae922419f04235b0bee307bef00d88d886`；92节点/90边；类型 text:92；重复ID 0；悬空边 0。
- V4 IDs：`n1`、`n2`、`n3`、`n4`、`n5`、`n6`、`n7`、`n8`、`n9`、`n10`、`n11`、`n12`、`n13`、`n14`、`n15`、`n16`、`n17`、`n18`、`n19`、`n20`、`n21`、`n22`、`n23`、`n24`、`n25`、`n26`、`n27`、`n28`、`n29`、`n30`、`n31`、`n32`、`n33`、`n34`、`n35`、`n36`、`n37`、`n38`、`n39`、`n40`、`n41`、`n42`、`n43`、`n44`、`n45`、`n46`、`n47`、`n48`、`n49`、`n50`、`n51`、`n52`、`n53`、`n54`、`n55`、`n56`、`n57`、`n58`、`n59`、`n60`、`n61`、`n62`、`n63`、`n64`、`n65`、`n66`、`n67`、`n68`、`n69`、`n70`、`n71`、`n72`、`n73`、`n74`、`n75`、`n76`、`n77`、`n78`、`n79`、`n80`、`n81`、`n82`、`n83`、`n84`、`n85`、`n86`、`n87`、`n88`、`n89`、`n90`、`n91`、`n92`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/亡灵诅咒_is-a名词素材库.canvas`
- blob `b5554ab1add082f099121649e45a8fbc990074b5`；94节点/92边；类型 text:94；重复ID 0；悬空边 0。
- V4 IDs：`n1`、`n2`、`n3`、`n4`、`n5`、`n6`、`n7`、`n8`、`n9`、`n10`、`n11`、`n12`、`n13`、`n14`、`n15`、`n16`、`n17`、`n18`、`n19`、`n20`、`n21`、`n22`、`n23`、`n24`、`n25`、`n26`、`n27`、`n28`、`n29`、`n30`、`n31`、`n32`、`n33`、`n34`、`n35`、`n36`、`n37`、`n38`、`n39`、`n40`、`n41`、`n42`、`n43`、`n44`、`n45`、`n46`、`n47`、`n48`、`n49`、`n50`、`n51`、`n52`、`n56`、`n57`、`n58`、`n59`、`n60`、`n61`、`n62`、`n63`、`n64`、`n65`、`n66`、`n67`、`n68`、`n69`、`n70`、`n71`、`n72`、`n73`、`n74`、`n75`、`n76`、`n77`、`n78`、`n79`、`n80`、`n81`、`n82`、`n83`、`n84`、`n85`、`n86`、`n87`、`n88`、`n89`、`n90`、`n91`、`n92`、`n93`、`n94`、`n55`、`n54`、`n53`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/哥特奇幻_is-a名词素材库 1.canvas`
- blob `1061a9cf21f7920d2a3712429f4257ca2165b83b`；188节点/166边；类型 text:187,file:1；重复ID 0；悬空边 0。
- V4 IDs：`root`、`def`、`arch_c0_h`、`arch_c0_0`、`arch_c0_1`、`arch_c0_2`、`arch_c0_3`、`arch_c0_4`、`arch_c0_5`、`arch_c0_6`、`arch_c0_7`、`arch_c0_m`、`arch_c1_h`、`arch_c1_0`、`arch_c1_1`、`arch_c1_2`、`arch_c1_3`、`arch_c1_4`、`arch_c1_5`、`arch_c1_m`、`arch_c2_h`、`arch_c2_0`、`arch_c2_1`、`arch_c2_2`、`arch_c2_3`、`arch_c2_4`、`arch_c2_5`、`arch_c2_6`、`arch_c2_7`、`arch_c2_m`、`arch_c3_h`、`arch_c3_0`、`arch_c3_1`、`arch_c3_2`、`arch_c3_3`、`arch_c3_4`、`arch_c3_5`、`arch_c3_6`、`arch_c3_7`、`arch_c3_m`、`scene_c0_h`、`scene_c0_0`、`scene_c0_1`、`scene_c0_2`、`scene_c0_3`、`scene_c0_4`、`scene_c0_5`、`scene_c0_m`、`scene_c1_h`、`scene_c1_0`、`scene_c1_1`、`scene_c1_2`、`scene_c1_3`、`scene_c1_4`、`scene_c1_5`、`scene_c1_m`、`scene_c2_h`、`scene_c2_0`、`scene_c2_1`、`scene_c2_2`、`scene_c2_3`、`scene_c2_4`、`scene_c2_5`、`scene_c2_m`、`scene_c3_h`、`scene_c3_0`、`scene_c3_1`、`scene_c3_2`、`scene_c3_3`、`scene_c3_4`、`scene_c3_5`、`scene_c3_m`、`scene_c4_h`、`scene_c4_0`、`scene_c4_1`、`scene_c4_2`、`scene_c4_3`、`scene_c4_4`、`scene_c4_5`、`scene_c4_m`、`component_c0_h`、`component_c0_0`、`component_c0_1`、`component_c0_2`、`component_c0_3`、`component_c0_4`、`component_c0_5`、`component_c0_6`、`component_c0_7`、`component_c0_8`、`component_c0_9`、`component_c0_m`、`component_c1_h`、`component_c1_0`、`component_c1_1`、`component_c1_2`、`component_c1_3`、`component_c1_4`、`component_c1_5`、`component_c1_6`、`component_c1_7`、`component_c1_8`、`component_c1_9`、`component_c1_m`、`motifelem_c0_h`、`motifelem_c0_0`、`motifelem_c0_1`、`motifelem_c0_2`、`motifelem_c0_3`、`motifelem_c0_4`、`motifelem_c0_5`、`motifelem_c0_6`、`motifelem_c0_7`、`motifelem_c0_m`、`motifelem_c1_h`、`motifelem_c1_0`、`motifelem_c1_1`、`motifelem_c1_2`、`motifelem_c1_3`、`motifelem_c1_4`、`motifelem_c1_5`、`motifelem_c1_m`、`motifelem_c2_h`、`motifelem_c2_0`、`motifelem_c2_1`、`motifelem_c2_2`、`motifelem_c2_3`、`motifelem_c2_4`、`motifelem_c2_5`、`motifelem_c2_6`、`motifelem_c2_7`、`motifelem_c2_m`、`motifelem_c3_h`、`motifelem_c3_0`、`motifelem_c3_1`、`motifelem_c3_2`、`motifelem_c3_3`、`motifelem_c3_4`、`motifelem_c3_5`、`motifelem_c3_6`、`motifelem_c3_7`、`motifelem_c3_m`、`prompt_header`、`prompt_en`、`prompt_cn`、`tenyuan_header`、`tenyuan_table`、`note`、`clothing_c3_7`、`clothing_c3_8`、`clothing_c3_9`、`clothing_c3_m`、`clothing_c3_1`、`clothing_c3_2`、`clothing_c3_3`、`clothing_c3_4`、`clothing_c3_5`、`clothing_c3_6`、`clothing_c3_h`、`clothing_c3_0`、`clothing_c1_1`、`clothing_c1_2`、`clothing_c1_3`、`clothing_c1_4`、`clothing_c1_m`、`clothing_c2_1`、`clothing_c2_2`、`clothing_c2_3`、`clothing_c2_m`、`clothing_c0_5`、`clothing_c0_6`、`clothing_c0_7`、`clothing_c0_8`、`clothing_c0_9`、`clothing_c0_10`、`clothing_c0_11`、`clothing_c0_m`、`clothing_c0_1`、`clothing_c0_2`、`clothing_c0_3`、`clothing_c0_4`、`clothing_c0_0`、`clothing_c1_h`、`clothing_c1_0`、`clothing_c2_h`、`clothing_c2_0`、`clothing_c0_h`、`d1d28ee6e6c791ec`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/哥特奇幻_is-a名词素材库.canvas`
- blob `1d4714f0cb6580f466a8449e7b6a4b3f5c9e1533`；194节点/176边；类型 text:192,file:2；重复ID 0；悬空边 0。
- V4 IDs：`root`、`def`、`clothing_c0_h`、`clothing_c0_0`、`clothing_c0_1`、`clothing_c0_2`、`clothing_c0_3`、`clothing_c0_4`、`clothing_c0_5`、`clothing_c0_6`、`clothing_c0_7`、`clothing_c0_8`、`clothing_c0_9`、`clothing_c0_10`、`clothing_c0_11`、`clothing_c0_m`、`clothing_c1_h`、`clothing_c1_0`、`clothing_c1_1`、`clothing_c1_2`、`clothing_c1_3`、`clothing_c1_4`、`clothing_c1_m`、`clothing_c2_h`、`clothing_c2_0`、`clothing_c2_1`、`clothing_c2_2`、`clothing_c2_3`、`clothing_c2_m`、`clothing_c3_h`、`clothing_c3_0`、`clothing_c3_1`、`clothing_c3_2`、`clothing_c3_3`、`clothing_c3_4`、`clothing_c3_5`、`clothing_c3_6`、`clothing_c3_7`、`clothing_c3_8`、`clothing_c3_9`、`clothing_c3_m`、`arch_c0_h`、`arch_c0_0`、`arch_c0_1`、`arch_c0_2`、`arch_c0_3`、`arch_c0_4`、`arch_c0_5`、`arch_c0_6`、`arch_c0_7`、`arch_c0_m`、`arch_c1_h`、`arch_c1_0`、`arch_c1_1`、`arch_c1_2`、`arch_c1_3`、`arch_c1_4`、`arch_c1_5`、`arch_c1_m`、`arch_c2_h`、`arch_c2_0`、`arch_c2_1`、`arch_c2_2`、`arch_c2_3`、`arch_c2_4`、`arch_c2_5`、`arch_c2_6`、`arch_c2_7`、`arch_c2_m`、`arch_c3_h`、`arch_c3_0`、`arch_c3_1`、`arch_c3_2`、`arch_c3_3`、`arch_c3_4`、`arch_c3_5`、`arch_c3_6`、`arch_c3_7`、`arch_c3_m`、`scene_c0_h`、`scene_c0_0`、`scene_c0_1`、`scene_c0_2`、`scene_c0_3`、`scene_c0_4`、`scene_c0_5`、`scene_c0_m`、`scene_c1_h`、`scene_c1_0`、`scene_c1_1`、`scene_c1_2`、`scene_c1_3`、`scene_c1_4`、`scene_c1_5`、`scene_c1_m`、`scene_c2_h`、`scene_c2_0`、`scene_c2_1`、`scene_c2_2`、`scene_c2_3`、`scene_c2_4`、`scene_c2_5`、`scene_c2_m`、`scene_c3_h`、`scene_c3_0`、`scene_c3_1`、`scene_c3_2`、`scene_c3_3`、`scene_c3_4`、`scene_c3_5`、`scene_c3_m`、`scene_c4_h`、`scene_c4_0`、`scene_c4_1`、`scene_c4_2`、`scene_c4_3`、`scene_c4_4`、`scene_c4_5`、`scene_c4_m`、`component_c0_h`、`component_c0_0`、`component_c0_1`、`component_c0_2`、`component_c0_3`、`component_c0_4`、`component_c0_5`、`component_c0_6`、`component_c0_7`、`component_c0_8`、`component_c0_9`、`component_c0_m`、`component_c1_h`、`component_c1_0`、`component_c1_1`、`component_c1_2`、`component_c1_3`、`component_c1_4`、`component_c1_5`、`component_c1_6`、`component_c1_7`、`component_c1_8`、`component_c1_9`、`component_c1_m`、`motifelem_c0_h`、`motifelem_c0_0`、`motifelem_c0_1`、`motifelem_c0_2`、`motifelem_c0_3`、`motifelem_c0_4`、`motifelem_c0_5`、`motifelem_c0_6`、`motifelem_c0_7`、`motifelem_c0_m`、`motifelem_c1_h`、`motifelem_c1_0`、`motifelem_c1_1`、`motifelem_c1_2`、`motifelem_c1_3`、`motifelem_c1_4`、`motifelem_c1_5`、`motifelem_c1_m`、`motifelem_c2_h`、`motifelem_c2_0`、`motifelem_c2_1`、`motifelem_c2_2`、`motifelem_c2_3`、`motifelem_c2_4`、`motifelem_c2_5`、`motifelem_c2_6`、`motifelem_c2_7`、`motifelem_c2_m`、`motifelem_c3_h`、`motifelem_c3_0`、`motifelem_c3_1`、`motifelem_c3_2`、`motifelem_c3_3`、`motifelem_c3_4`、`motifelem_c3_5`、`motifelem_c3_6`、`motifelem_c3_7`、`motifelem_c3_m`、`prompt_header`、`prompt_en`、`prompt_cn`、`tenyuan_header`、`tenyuan_table`、`note`、`clothing_master`、`arch_master`、`scene_master`、`component_master`、`motifelem_master`、`e1e3773622ca4b5d`、`img_clothing_c0_0`。
- 工单号候选：无（非归属裁决）。

本批成功7/7，606节点/563边；重复ID 0；悬空边 0。
<!-- CANVAS-V4-BATCH-06A-07-END -->


## Canvas V4 节点定位增量｜2026-12-09 R06-A08
<!-- CANVAS-V4-BATCH-06A-08 -->
冻结 Canvas 源树 `4a5c18e3a561cf1fc9ec9c811875b733bae75db1`；本批读取7个唯一blob，成功7/7；原始Canvas只读。工单号仅为文本线索。

### `09-给674（我）用的库/概念库/天使神域_is-a名词素材库.canvas`
- blob `93a590a2460ac60e1f4d41255cfcfedc0e89402c`；95节点/93边；类型 text:95；重复ID 0；悬空边 0。
- V4 IDs：`n1`、`n2`、`n3`、`n4`、`n5`、`n6`、`n7`、`n8`、`n9`、`n10`、`n11`、`n12`、`n13`、`n14`、`n15`、`n16`、`n17`、`n18`、`n19`、`n20`、`n21`、`n22`、`n23`、`n24`、`n25`、`n26`、`n27`、`n28`、`n29`、`n30`、`n31`、`n32`、`n33`、`n34`、`n35`、`n36`、`n37`、`n38`、`n39`、`n40`、`n41`、`n42`、`n43`、`n44`、`n45`、`n46`、`n47`、`n48`、`n49`、`n50`、`n51`、`n52`、`n53`、`n54`、`n55`、`n56`、`n57`、`n58`、`n59`、`n60`、`n61`、`n62`、`n63`、`n64`、`n65`、`n66`、`n67`、`n68`、`n69`、`n70`、`n71`、`n72`、`n73`、`n74`、`n75`、`n76`、`n77`、`n78`、`n79`、`n80`、`n81`、`n82`、`n83`、`n84`、`n85`、`n86`、`n87`、`n88`、`n89`、`n90`、`n91`、`n92`、`n93`、`n94`、`n95`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/奇幻子类型谱系.canvas`
- blob `92f2b00e14bc5a988e0bbe83752e9cacf7a89afa`；37节点/37边；类型 text:37；重复ID 0；悬空边 0。
- V4 IDs：`light_title`、`light_1`、`light_2`、`light_3`、`light_4`、`light_5`、`light_6`、`mid_title`、`mid_1`、`mid_2`、`mid_3`、`mid_4`、`mid_5`、`mid_6`、`mid_7`、`dark_title`、`dark_1`、`dark_2`、`dark_3`、`dark_4`、`dark_5`、`dark_6`、`dark_7`、`more_1`、`seal_info`、`more_title`、`title`、`env_index_note`、`mechpunk_title`、`mechpunk_case`、`mechpunk_core`、`mechpunk_object`、`mechpunk_visual`、`mechpunk_palette`、`mechpunk_theme`、`mechpunk_check`、`mechpunk_formula`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/01_龙与魔法/龙与魔法_全链总图.canvas`
- blob `4b2ed1914c0c89dc181179d59f27ce836b0690d1`；23节点/22边；类型 text:23；重复ID 0；悬空边 0。
- V4 IDs：`center`、`g0`、`g0c0`、`g0c1`、`g0c2`、`g0c3`、`g0c4`、`g1`、`g1c0`、`g1c1`、`g1c2`、`g1c3`、`g1c4`、`g2`、`g2c0`、`g2c1`、`g2c2`、`g2c3`、`g2c4`、`g3c0`、`g3c1`、`g3c2`、`g3`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/02_精灵森林/精灵森林_全链总图.canvas`
- blob `3a9b1a4f17dcd7c0fd588425af447d9c241b3c26`；23节点/22边；类型 text:23；重复ID 0；悬空边 0。
- V4 IDs：`center`、`g0`、`g0c0`、`g0c1`、`g0c2`、`g0c3`、`g0c4`、`g1`、`g1c0`、`g1c1`、`g1c2`、`g1c3`、`g1c4`、`g2`、`g2c0`、`g2c1`、`g2c2`、`g2c3`、`g2c4`、`g3`、`g3c0`、`g3c1`、`g3c2`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/03_自然之灵/自然之灵_全链总图.canvas`
- blob `db82f8786db5fa4169761f838e98c659f95f55b2`；23节点/22边；类型 text:23；重复ID 0；悬空边 0。
- V4 IDs：`center`、`g0`、`g0c0`、`g0c1`、`g0c2`、`g0c3`、`g0c4`、`g1`、`g1c0`、`g1c1`、`g1c2`、`g1c3`、`g1c4`、`g2`、`g2c0`、`g2c1`、`g2c2`、`g2c3`、`g2c4`、`g3`、`g3c0`、`g3c1`、`g3c2`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/04_天使神域/天使神域_全链总图.canvas`
- blob `b370d3da8169357db1aa00016a68e9731977e843`；23节点/22边；类型 text:23；重复ID 0；悬空边 0。
- V4 IDs：`center`、`g0`、`g0c0`、`g0c1`、`g0c2`、`g0c3`、`g0c4`、`g1`、`g1c0`、`g1c1`、`g1c2`、`g1c3`、`g1c4`、`g2`、`g2c0`、`g2c1`、`g2c2`、`g2c3`、`g2c4`、`g3`、`g3c0`、`g3c1`、`g3c2`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/05_远古创世/远古创世_全链总图.canvas`
- blob `ec92ea7d2322b8930ae5622b416445517adc43f3`；23节点/22边；类型 text:23；重复ID 0；悬空边 0。
- V4 IDs：`center`、`g0`、`g0c0`、`g0c1`、`g0c2`、`g0c3`、`g0c4`、`g1`、`g1c0`、`g1c1`、`g1c2`、`g1c3`、`g1c4`、`g2`、`g2c0`、`g2c1`、`g2c2`、`g2c3`、`g2c4`、`g3`、`g3c0`、`g3c1`、`g3c2`。
- 工单号候选：无（非归属裁决）。

本批成功7/7，247节点/240边；重复ID 0；悬空边 0。
<!-- CANVAS-V4-BATCH-06A-08-END -->


## Canvas V4 节点定位增量｜2026-12-09 R06-A09
<!-- CANVAS-V4-BATCH-06A-09 -->
冻结 Canvas 源树 `4a5c18e3a561cf1fc9ec9c811875b733bae75db1`；本批读取7个唯一blob，成功7/7；原始Canvas只读。工单号仅为文本线索。

### `09-给674（我）用的库/概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/06_乌托邦仙境/乌托邦仙境_全链总图.canvas`
- blob `1962625d9e7e6fb928ead8b472cef8fdcafd7611`；23节点/22边；类型 text:23；重复ID 0；悬空边 0。
- V4 IDs：`center`、`g0`、`g0c0`、`g0c1`、`g0c2`、`g0c3`、`g0c4`、`g1`、`g1c0`、`g1c1`、`g1c2`、`g1c3`、`g1c4`、`g2`、`g2c0`、`g2c1`、`g2c2`、`g2c3`、`g2c4`、`g3`、`g3c0`、`g3c1`、`g3c2`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/07_矮人地底/矮人地底_全链总图.canvas`
- blob `920ffa265855a5458ab2ae670730894dbbe20957`；23节点/22边；类型 text:23；重复ID 0；悬空边 0。
- V4 IDs：`center`、`g0`、`g0c0`、`g0c1`、`g0c2`、`g0c3`、`g0c4`、`g1`、`g1c0`、`g1c1`、`g1c2`、`g1c3`、`g1c4`、`g2`、`g2c0`、`g2c1`、`g2c2`、`g2c3`、`g2c4`、`g3`、`g3c0`、`g3c1`、`g3c2`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/08_秘术学院/秘术学院_全链总图.canvas`
- blob `817d68c587edd65631db8131a9714bd595968767`；23节点/22边；类型 text:23；重复ID 0；悬空边 0。
- V4 IDs：`center`、`g0`、`g0c0`、`g0c1`、`g0c2`、`g0c3`、`g0c4`、`g1`、`g1c0`、`g1c1`、`g1c2`、`g1c3`、`g1c4`、`g2`、`g2c0`、`g2c1`、`g2c2`、`g2c3`、`g2c4`、`g3`、`g3c0`、`g3c1`、`g3c2`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/09_海盗航海/海盗航海_全链总图.canvas`
- blob `217dd0ace1642576f668fe50e4b64bcae1c3ade3`；23节点/22边；类型 text:23；重复ID 0；悬空边 0。
- V4 IDs：`center`、`g0`、`g0c0`、`g0c1`、`g0c2`、`g0c3`、`g0c4`、`g1`、`g1c0`、`g1c1`、`g1c2`、`g1c3`、`g1c4`、`g2`、`g2c0`、`g2c1`、`g2c2`、`g2c3`、`g2c4`、`g3`、`g3c0`、`g3c1`、`g3c2`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/10_时间遗迹/时间遗迹_全链总图.canvas`
- blob `7d460830d03162ac6b9c1dbb6ec2993dab6c7e49`；23节点/22边；类型 text:23；重复ID 0；悬空边 0。
- V4 IDs：`center`、`g0`、`g0c0`、`g0c1`、`g0c2`、`g0c3`、`g0c4`、`g1`、`g1c0`、`g1c1`、`g1c2`、`g1c3`、`g1c4`、`g2`、`g2c0`、`g2c1`、`g2c2`、`g2c3`、`g2c4`、`g3`、`g3c0`、`g3c1`、`g3c2`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/11_骑士王国/骑士王国_全链总图.canvas`
- blob `fcda111471a5ec4a6f15cab66bbeef44e7f89f18`；23节点/22边；类型 text:23；重复ID 0；悬空边 0。
- V4 IDs：`center`、`g0`、`g0c0`、`g0c1`、`g0c2`、`g0c3`、`g0c4`、`g1`、`g1c0`、`g1c1`、`g1c2`、`g1c3`、`g1c4`、`g2`、`g2c0`、`g2c1`、`g2c2`、`g2c3`、`g2c4`、`g3`、`g3c0`、`g3c1`、`g3c2`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/12_游牧流浪/游牧流浪_全链总图.canvas`
- blob `1403896a7af28697f6f540cc290ac192133e7eff`；23节点/22边；类型 text:23；重复ID 0；悬空边 0。
- V4 IDs：`center`、`g0`、`g0c0`、`g0c1`、`g0c2`、`g0c3`、`g0c4`、`g1`、`g1c0`、`g1c1`、`g1c2`、`g1c3`、`g1c4`、`g2`、`g2c0`、`g2c1`、`g2c2`、`g2c3`、`g2c4`、`g3`、`g3c0`、`g3c1`、`g3c2`。
- 工单号候选：无（非归属裁决）。

本批成功7/7，161节点/154边；重复ID 0；悬空边 0。
<!-- CANVAS-V4-BATCH-06A-09-END -->


## Canvas V4 节点定位增量｜2026-12-09 R06-A10
<!-- CANVAS-V4-BATCH-06A-10 -->
冻结 Canvas 源树 `4a5c18e3a561cf1fc9ec9c811875b733bae75db1`；本批读取7个唯一blob，成功7/7；原始Canvas只读。工单号仅为文本线索。

### `09-给674（我）用的库/概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/13_巨人山脉/巨人山脉_全链总图.canvas`
- blob `87d3070210ec83ffd6d42a8d869aa3ea117a66fc`；23节点/22边；类型 text:23；重复ID 0；悬空边 0。
- V4 IDs：`center`、`g0`、`g0c0`、`g0c1`、`g0c2`、`g0c3`、`g0c4`、`g1`、`g1c0`、`g1c1`、`g1c2`、`g1c3`、`g1c4`、`g2`、`g2c0`、`g2c1`、`g2c2`、`g2c3`、`g2c4`、`g3`、`g3c0`、`g3c1`、`g3c2`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/14_深渊混沌/深渊混沌_全链总图.canvas`
- blob `c0eeb615599ff355dd0ffe8144ac97cd4716abb1`；23节点/22边；类型 text:23；重复ID 0；悬空边 0。
- V4 IDs：`center`、`g0`、`g0c0`、`g0c1`、`g0c2`、`g0c3`、`g0c4`、`g1`、`g1c0`、`g1c1`、`g1c2`、`g1c3`、`g1c4`、`g2`、`g2c0`、`g2c1`、`g2c2`、`g2c3`、`g2c4`、`g3`、`g3c0`、`g3c1`、`g3c2`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/15_血源诅咒/血源诅咒_全链总图.canvas`
- blob `600b13c7e04bc01b46b07c48dd121bc482eec154`；23节点/22边；类型 text:23；重复ID 0；悬空边 0。
- V4 IDs：`center`、`g0`、`g0c0`、`g0c1`、`g0c2`、`g0c3`、`g0c4`、`g1`、`g1c0`、`g1c1`、`g1c2`、`g1c3`、`g1c4`、`g2`、`g2c0`、`g2c1`、`g2c2`、`g2c3`、`g2c4`、`g3`、`g3c0`、`g3c1`、`g3c2`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/16_魂系/魂系_全链总图.canvas`
- blob `0d7c3351676dde1b0e90c3b2811fbe6f889ed382`；23节点/22边；类型 text:23；重复ID 0；悬空边 0。
- V4 IDs：`center`、`g0`、`g0c0`、`g0c1`、`g0c2`、`g0c3`、`g0c4`、`g1`、`g1c0`、`g1c1`、`g1c2`、`g1c3`、`g1c4`、`g2`、`g2c0`、`g2c1`、`g2c2`、`g2c3`、`g2c4`、`g3`、`g3c0`、`g3c1`、`g3c2`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/17_洛夫克拉夫特/洛夫克拉夫特_全链总图.canvas`
- blob `90800b068a11a1a21beae29f2bdfa9607101a0b8`；23节点/22边；类型 text:23；重复ID 0；悬空边 0。
- V4 IDs：`center`、`g0`、`g0c0`、`g0c1`、`g0c2`、`g0c3`、`g0c4`、`g1`、`g1c0`、`g1c1`、`g1c2`、`g1c3`、`g1c4`、`g2`、`g2c0`、`g2c1`、`g2c2`、`g2c3`、`g2c4`、`g3`、`g3c0`、`g3c1`、`g3c2`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/18_末世废土/末世废土_全链总图.canvas`
- blob `df0146cf5ccb51fdeb5b5c08e1b0d3cc4a28b2ff`；23节点/22边；类型 text:23；重复ID 0；悬空边 0。
- V4 IDs：`center`、`g0`、`g0c0`、`g0c1`、`g0c2`、`g0c3`、`g0c4`、`g1`、`g1c0`、`g1c1`、`g1c2`、`g1c3`、`g1c4`、`g2`、`g2c0`、`g2c1`、`g2c2`、`g2c3`、`g2c4`、`g3`、`g3c0`、`g3c1`、`g3c2`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/19_亡灵诅咒/亡灵诅咒_全链总图.canvas`
- blob `32fb1998765d380ffc3024bb193344e60edd682c`；23节点/22边；类型 text:23；重复ID 0；悬空边 0。
- V4 IDs：`center`、`g0`、`g0c0`、`g0c1`、`g0c2`、`g0c3`、`g0c4`、`g1`、`g1c0`、`g1c1`、`g1c2`、`g1c3`、`g1c4`、`g2`、`g2c0`、`g2c1`、`g2c2`、`g2c3`、`g2c4`、`g3`、`g3c0`、`g3c1`、`g3c2`。
- 工单号候选：无（非归属裁决）。

本批成功7/7，161节点/154边；重复ID 0；悬空边 0。
<!-- CANVAS-V4-BATCH-06A-10-END -->


## Canvas V4 节点定位增量｜2026-12-09 R06-A11
<!-- CANVAS-V4-BATCH-06A-11 -->
冻结 Canvas 源树 `4a5c18e3a561cf1fc9ec9c811875b733bae75db1`；本批读取7个唯一blob，成功7/7；原始Canvas只读。工单号仅为文本线索。

### `09-给674（我）用的库/概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/20_哥特奇幻/哥特奇幻_全链总图.canvas`
- blob `f6b6570968f93754ff72277d9a895b0f30e5865a`；23节点/22边；类型 text:23；重复ID 0；悬空边 0。
- V4 IDs：`center`、`g0`、`g0c0`、`g0c1`、`g0c2`、`g0c3`、`g0c4`、`g1`、`g1c0`、`g1c1`、`g1c2`、`g1c3`、`g1c4`、`g2`、`g2c0`、`g2c1`、`g2c2`、`g2c3`、`g2c4`、`g3`、`g3c0`、`g3c1`、`g3c2`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/奇幻环境/20个奇幻子类型全链横向挖_v2/_奇幻20风格全链横向挖总图.canvas`
- blob `e4e5733973341c68649357232dae4208a913060c`；24节点/23边；类型 text:24；重复ID 0；悬空边 0。
- V4 IDs：`center`、`g0`、`g0c0`、`g0c1`、`g0c2`、`g0c3`、`g0c4`、`g0c5`、`g1`、`g1c0`、`g1c1`、`g1c2`、`g1c3`、`g1c4`、`g1c5`、`g1c6`、`g2`、`g2c0`、`g2c1`、`g2c2`、`g2c3`、`g2c4`、`g2c5`、`g2c6`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/奇幻环境分类树_十元映射.canvas`
- blob `70462521ce6e718d91a93b0cc523eb2134a5766a`；32节点/33边；类型 text:32；重复ID 0；悬空边 0。
- V4 IDs：`top_艺术`、`top_视觉艺术`、`top_概念设计`、`concept_角色设计`、`concept_生物设计`、`fantasy_精灵/森林`、`concept_道具/武器`、`env_城市/聚落`、`fantasy_矮人/地底`、`fantasy_亡灵/诅咒`、`concept_UI/UX设计`、`env_main`、`concept_关键帧/海报`、`env_幻想/异界`、`env_秘境/圣所`、`fantasy_深渊/混沌`、`fantasy_秘术/学院`、`0e5eec00e5c437c5`、`deep_concept`、`deep_env`、`deep_fantasy`、`deep_dark`、`deep_art`、`dark_洛夫克拉夫特`、`dark_末世废土`、`dark_魂系`、`dark_哥特奇幻`、`dark_血源诅咒`、`dark_main`、`fantasy_main`、`env_自然环境`、`env_废墟/遗迹`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/巨人山脉_is-a名词素材库.canvas`
- blob `e17334459068520996072e049e970b01cd318e8b`；92节点/90边；类型 text:92；重复ID 0；悬空边 0。
- V4 IDs：`n1`、`n2`、`n3`、`n4`、`n5`、`n6`、`n7`、`n8`、`n9`、`n10`、`n11`、`n12`、`n13`、`n14`、`n15`、`n16`、`n17`、`n18`、`n19`、`n20`、`n21`、`n22`、`n23`、`n24`、`n25`、`n26`、`n27`、`n28`、`n29`、`n30`、`n31`、`n32`、`n33`、`n34`、`n35`、`n36`、`n37`、`n38`、`n39`、`n40`、`n41`、`n42`、`n43`、`n44`、`n45`、`n46`、`n47`、`n48`、`n49`、`n50`、`n51`、`n52`、`n53`、`n54`、`n55`、`n56`、`n57`、`n58`、`n59`、`n60`、`n61`、`n62`、`n63`、`n64`、`n65`、`n66`、`n67`、`n68`、`n69`、`n70`、`n71`、`n72`、`n73`、`n74`、`n75`、`n76`、`n77`、`n78`、`n79`、`n80`、`n81`、`n82`、`n83`、`n84`、`n85`、`n86`、`n87`、`n88`、`n89`、`n90`、`n91`、`n92`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/时间遗迹_is-a名词素材库.canvas`
- blob `f1c637338d0e725c05d371631baec6cf76adeb7c`；98节点/95边；类型 text:97,group:1；重复ID 0；悬空边 0。
- V4 IDs：`n1`、`n2`、`n3`、`n4`、`n5`、`n6`、`n7`、`n8`、`n9`、`n10`、`n11`、`n12`、`n13`、`n14`、`n15`、`n16`、`n17`、`n18`、`n19`、`n20`、`n21`、`n22`、`n23`、`n24`、`n25`、`n26`、`n27`、`n28`、`n29`、`n30`、`n31`、`n32`、`n33`、`n34`、`n35`、`n36`、`n37`、`n38`、`n39`、`n40`、`n41`、`n42`、`n43`、`n44`、`n45`、`n46`、`n47`、`n48`、`n49`、`n50`、`n51`、`n52`、`n53`、`n55`、`n56`、`n57`、`n58`、`n59`、`n60`、`n61`、`n62`、`n63`、`n64`、`n65`、`n66`、`n67`、`n68`、`n69`、`n70`、`n71`、`n72`、`n73`、`n74`、`n75`、`n76`、`n77`、`n78`、`n79`、`n80`、`n81`、`n82`、`n83`、`n84`、`n85`、`n86`、`n87`、`n88`、`n89`、`n90`、`n91`、`n92`、`n54`、`grp_time_ruins_scene_refs_b01`、`ref_time_ruins_scene_n38`、`ref_time_ruins_scene_n39`、`ref_time_ruins_scene_n40`、`ref_time_ruins_scene_n41`、`ref_time_ruins_scene_n42`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/末世废土_is-a名词素材库.canvas`
- blob `6c45331dcf8588ac373654f79f739d91736bae55`；92节点/90边；类型 text:92；重复ID 0；悬空边 0。
- V4 IDs：`n1`、`n2`、`n3`、`n4`、`n5`、`n6`、`n7`、`n8`、`n9`、`n10`、`n11`、`n12`、`n13`、`n14`、`n15`、`n16`、`n17`、`n18`、`n19`、`n20`、`n21`、`n22`、`n23`、`n24`、`n25`、`n26`、`n27`、`n28`、`n29`、`n30`、`n31`、`n32`、`n33`、`n34`、`n35`、`n36`、`n37`、`n38`、`n39`、`n40`、`n41`、`n42`、`n43`、`n44`、`n45`、`n46`、`n47`、`n48`、`n49`、`n50`、`n51`、`n52`、`n53`、`n54`、`n55`、`n56`、`n57`、`n58`、`n59`、`n60`、`n61`、`n62`、`n63`、`n64`、`n65`、`n66`、`n67`、`n68`、`n69`、`n70`、`n71`、`n72`、`n73`、`n74`、`n75`、`n76`、`n77`、`n78`、`n79`、`n80`、`n81`、`n82`、`n83`、`n84`、`n85`、`n86`、`n87`、`n88`、`n89`、`n90`、`n91`、`n92`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/民国_is-a名词素材库.canvas`
- blob `df320aa77930a2eb301a22fbebc376bfa75e5f2e`；258节点/322边；类型 text:235,file:23；重复ID 0；悬空边 0。
- V4 IDs：`root`、`def`、`cm`、`am`、`sm`、`com`、`mm`、`ph`、`pe`、`pc`、`tyh`、`tyt`、`note`、`hcm0`、`icm0_0`、`icm0_1`、`icm0_2`、`icm0_3`、`icm0_4`、`icm0_5`、`icm0_6`、`icm0_7`、`icm0_8`、`icm0_9`、`mcm0`、`hcm1`、`icm1_0`、`icm1_1`、`icm1_2`、`icm1_3`、`icm1_4`、`icm1_5`、`icm1_6`、`icm1_7`、`icm1_8`、`icm1_9`、`mcm1`、`hcm2`、`icm2_0`、`icm2_1`、`icm2_2`、`icm2_3`、`icm2_4`、`icm2_5`、`icm2_6`、`icm2_7`、`mcm2`、`hcm3`、`icm3_0`、`icm3_1`、`icm3_2`、`icm3_3`、`icm3_4`、`icm3_5`、`icm3_6`、`icm3_7`、`mcm3`、`hcm4`、`icm4_0`、`icm4_1`、`icm4_2`、`icm4_3`、`icm4_4`、`icm4_5`、`icm4_6`、`icm4_7`、`icm4_8`、`icm4_9`、`mcm4`、`hcm5`、`icm5_0`、`icm5_1`、`icm5_2`、`icm5_3`、`icm5_4`、`icm5_5`、`icm5_6`、`icm5_7`、`mcm5`、`ham0`、`iam0_0`、`iam0_1`、`iam0_2`、`iam0_3`、`iam0_4`、`iam0_5`、`iam0_6`、`iam0_7`、`mam0`、`ham1`、`iam1_0`、`iam1_1`、`iam1_2`、`iam1_3`、`iam1_4`、`iam1_5`、`iam1_6`、`iam1_7`、`mam1`、`ham2`、`iam2_0`、`iam2_1`、`iam2_2`、`iam2_3`、`iam2_4`、`iam2_5`、`mam2`、`ham3`、`iam3_0`、`iam3_1`、`iam3_2`、`iam3_3`、`iam3_4`、`iam3_5`、`iam3_6`、`iam3_7`、`mam3`、`ham4`、`iam4_0`、`iam4_1`、`iam4_2`、`iam4_3`、`iam4_4`、`iam4_5`、`mam4`、`hsm0`、`ism0_0`、`ism0_1`、`ism0_2`、`ism0_3`、`ism0_4`、`ism0_5`、`ism0_6`、`ism0_7`、`msm0`、`hsm1`、`ism1_0`、`ism1_1`、`ism1_2`、`ism1_3`、`ism1_4`、`ism1_5`、`ism1_6`、`ism1_7`、`msm1`、`hsm2`、`ism2_0`、`ism2_1`、`ism2_2`、`ism2_3`、`ism2_4`、`ism2_5`、`msm2`、`hsm3`、`ism3_0`、`ism3_1`、`ism3_2`、`ism3_3`、`ism3_4`、`ism3_5`、`ism3_6`、`ism3_7`、`msm3`、`hsm4`、`ism4_0`、`ism4_1`、`ism4_2`、`ism4_3`、`ism4_4`、`ism4_5`、`msm4`、`hcom0`、`icom0_0`、`icom0_1`、`icom0_2`、`icom0_3`、`icom0_4`、`icom0_5`、`icom0_6`、`icom0_7`、`icom0_8`、`icom0_9`、`mcom0`、`hcom1`、`icom1_0`、`icom1_1`、`icom1_2`、`icom1_3`、`icom1_4`、`icom1_5`、`icom1_6`、`icom1_7`、`icom1_8`、`icom1_9`、`mcom1`、`hmm0`、`imm0_0`、`imm0_1`、`imm0_2`、`imm0_3`、`imm0_4`、`imm0_5`、`imm0_6`、`imm0_7`、`mmm0`、`hmm1`、`imm1_0`、`imm1_1`、`imm1_2`、`imm1_3`、`imm1_4`、`imm1_5`、`mmm1`、`hmm2`、`imm2_0`、`imm2_1`、`imm2_2`、`imm2_3`、`imm2_4`、`imm2_5`、`imm2_6`、`imm2_7`、`imm2_8`、`imm2_9`、`mmm2`、`hmm3`、`imm3_0`、`imm3_1`、`imm3_2`、`imm3_3`、`imm3_4`、`imm3_5`、`imm3_6`、`imm3_7`、`mmm3`、`img_minguo_sheet_01`、`img_minguo_sheet_02`、`img_minguo_sheet_03`、`img_minguo_sheet_04`、`img_minguo_sheet_05`、`img_minguo_sheet_06`、`img_minguo_sheet_07`、`img_minguo_sheet_08`、`img_minguo_sheet_09`、`img_minguo_sheet_10`、`img_minguo_sheet_11`、`img_minguo_sheet_12`、`img_minguo_sheet_13`、`img_minguo_sheet_15`、`img_minguo_sheet_16`、`img_minguo_sheet_17`、`img_minguo_sheet_18`、`img_minguo_sheet_19`、`img_minguo_sheet_20`、`img_minguo_sheet_21`、`img_minguo_sheet_22`、`img_minguo_sheet_14`、`img_minguo_sheet_23`。
- 工单号候选：无（非归属裁决）。

本批成功7/7，619节点/675边；重复ID 0；悬空边 0。
<!-- CANVAS-V4-BATCH-06A-11-END -->


## Canvas V4 节点定位增量｜2026-12-09 R06-A12
<!-- CANVAS-V4-BATCH-06A-12 -->
冻结 Canvas 源树 `4a5c18e3a561cf1fc9ec9c811875b733bae75db1`；本批读取7个唯一blob，成功7/7；原始Canvas只读。工单号仅为文本线索。

### `09-给674（我）用的库/概念库/洛夫克拉夫特_is-a名词素材库.canvas`
- blob `673bcb954e4820991246ec3027a3252d3b4481c7`；92节点/90边；类型 text:92；重复ID 0；悬空边 0。
- V4 IDs：`n1`、`n2`、`n3`、`n4`、`n5`、`n6`、`n7`、`n8`、`n9`、`n10`、`n11`、`n12`、`n13`、`n14`、`n15`、`n16`、`n17`、`n18`、`n19`、`n20`、`n21`、`n22`、`n23`、`n24`、`n25`、`n26`、`n27`、`n28`、`n29`、`n30`、`n31`、`n32`、`n33`、`n34`、`n35`、`n36`、`n37`、`n38`、`n39`、`n40`、`n41`、`n42`、`n43`、`n44`、`n45`、`n46`、`n47`、`n48`、`n49`、`n50`、`n51`、`n52`、`n53`、`n54`、`n55`、`n56`、`n57`、`n58`、`n59`、`n60`、`n61`、`n62`、`n63`、`n64`、`n65`、`n66`、`n67`、`n68`、`n69`、`n70`、`n71`、`n72`、`n73`、`n74`、`n75`、`n76`、`n77`、`n78`、`n79`、`n80`、`n81`、`n82`、`n83`、`n84`、`n85`、`n86`、`n87`、`n88`、`n89`、`n90`、`n91`、`n92`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/海盗航海_is-a名词素材库.canvas`
- blob `fae12e270caaaae7730d90808993ff34b4daf847`；127节点/125边；类型 text:94,file:33；重复ID 0；悬空边 0。
- V4 IDs：`n1`、`n2`、`n3`、`n4`、`n5`、`n6`、`n7`、`n8`、`n9`、`n10`、`n11`、`n12`、`n13`、`n14`、`n15`、`n16`、`n17`、`n18`、`n19`、`n20`、`n21`、`n22`、`n23`、`n24`、`n25`、`n26`、`n27`、`n28`、`n29`、`n30`、`n31`、`n32`、`n33`、`n34`、`n35`、`n36`、`n37`、`n38`、`n39`、`n40`、`n41`、`n42`、`n43`、`n44`、`n45`、`n46`、`n47`、`n48`、`n49`、`n50`、`n51`、`n52`、`n53`、`n54`、`n55`、`n56`、`n57`、`n58`、`n59`、`n60`、`n61`、`n62`、`n63`、`n64`、`n65`、`n66`、`n67`、`n68`、`n69`、`n70`、`n71`、`n72`、`n73`、`n74`、`n75`、`n76`、`n77`、`n78`、`n79`、`n80`、`n81`、`n82`、`n83`、`n84`、`n85`、`n86`、`n87`、`n88`、`n89`、`n90`、`n91`、`n92`、`n93`、`n94`、`img_n26`、`img_n27`、`img_n28`、`img_n29`、`img_n30`、`img_n33`、`img_n34`、`img_n35`、`img_n36`、`img_n39`、`img_n40`、`img_n41`、`img_n42`、`img_n43`、`img_n45`、`img_n51`、`img_n5`、`img_n6`、`img_n7`、`img_n8`、`img_n9`、`img_n12`、`img_n13`、`img_n14`、`img_n15`、`img_n16`、`img_n19`、`img_n20`、`img_n21`、`img_n22`、`img_n58`、`img_n59`、`img_n31`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/深渊混沌_is-a名词素材库.canvas`
- blob `888dfb49bfc584d80be7af2659a2e5d6c4381e57`；92节点/90边；类型 text:92；重复ID 0；悬空边 0。
- V4 IDs：`n1`、`n2`、`n3`、`n4`、`n5`、`n6`、`n7`、`n8`、`n9`、`n10`、`n11`、`n12`、`n13`、`n14`、`n15`、`n16`、`n17`、`n18`、`n19`、`n20`、`n21`、`n22`、`n23`、`n24`、`n25`、`n26`、`n27`、`n28`、`n29`、`n30`、`n31`、`n32`、`n33`、`n34`、`n35`、`n36`、`n37`、`n38`、`n39`、`n40`、`n41`、`n42`、`n43`、`n44`、`n45`、`n46`、`n47`、`n48`、`n49`、`n50`、`n51`、`n52`、`n53`、`n54`、`n55`、`n56`、`n57`、`n58`、`n59`、`n60`、`n61`、`n62`、`n63`、`n64`、`n65`、`n66`、`n67`、`n68`、`n69`、`n70`、`n71`、`n72`、`n73`、`n74`、`n75`、`n76`、`n77`、`n78`、`n79`、`n80`、`n81`、`n82`、`n83`、`n84`、`n85`、`n86`、`n87`、`n88`、`n89`、`n90`、`n91`、`n92`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/游牧流浪_is-a名词素材库.canvas`
- blob `dfd5b883ec4dd15014b7b2a8847645b769e5c476`；105节点/103边；类型 text:92,file:13；重复ID 0；悬空边 0。
- V4 IDs：`n1`、`n2`、`n3`、`n4`、`n5`、`n6`、`n7`、`n8`、`n9`、`n10`、`n11`、`n12`、`n13`、`n14`、`n15`、`n16`、`n17`、`n18`、`n19`、`n20`、`n21`、`n22`、`n23`、`n24`、`n25`、`n26`、`n27`、`n28`、`n29`、`n30`、`n31`、`n32`、`n33`、`n34`、`n35`、`n36`、`n37`、`n38`、`n39`、`n40`、`n41`、`n42`、`n43`、`n44`、`n45`、`n46`、`n47`、`n48`、`n49`、`n50`、`n51`、`n52`、`n53`、`n54`、`n55`、`n56`、`n57`、`n58`、`n59`、`n60`、`n61`、`n62`、`n63`、`n64`、`n65`、`n66`、`n67`、`n68`、`n69`、`n70`、`n71`、`n72`、`n73`、`n74`、`n75`、`n76`、`n77`、`n78`、`n79`、`n80`、`n81`、`n82`、`n83`、`n84`、`n85`、`n86`、`n87`、`n88`、`n89`、`n90`、`n91`、`n92`、`ref_n25`、`ref_n38`、`ref_n44`、`ref_n12`、`ref_n5`、`ref_n18`、`ref_n32`、`ref_n57`、`ref_n64`、`ref_n71`、`ref_n78`、`ref_n84`、`ref_n6`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/QS_334_R01-R21_全组织去重材料总览_20261115.canvas`
- blob `a11bebe05624f8ac4294bac721e61421fc5ec84a`；33节点/11边；类型 text:31,file:2；重复ID 0；悬空边 0。
- V4 IDs：`head`、`rule`、`r1`、`r2`、`r3`、`r4`、`r5`、`r6`、`r7`、`r8`、`r9`、`r10`、`r11`、`r12`、`r13`、`r14`、`r15`、`r16`、`r17`、`r18`、`r19`、`r20`、`idx`、`r21`、`cat0`、`cat1`、`cat2`、`cat3`、`cat4`、`cat5`、`cat6`、`cat7`、`next`。
- 工单号候选：674-334（非归属裁决）。

### `09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/QS_334_R22_组织包含与关系审核图_20261115.canvas`
- blob `47eeade10f51eac463c1dc1f1448a085f68921d7`；56节点/27边；类型 text:53,file:3；重复ID 0；悬空边 0。
- V4 IDs：`header`、`guide`、`r21`、`r22`、`r22json`、`cat-0`、`QS21-006`、`QS21-007`、`QS21-009`、`QS21-010`、`QS21-095`、`cat-1`、`QS21-011`、`QS22-N004`、`QS21-015`、`QS22-N005`、`QS21-031`、`QS21-100`、`QS22-N001`、`QS21-032`、`QS21-037`、`QS22-N006`、`cat-2`、`QS21-040`、`QS21-041`、`QS21-042`、`QS21-045`、`QS21-052`、`cat-3`、`QS21-048`、`QS21-107`、`QS21-049`、`QS21-102`、`QS21-050`、`QS21-103`、`cat-4`、`QS21-063`、`QS21-064`、`QS21-092`、`QS21-093`、`cat-5`、`QS21-073`、`QS21-084`、`QS21-086`、`QS21-098`、`QS21-074`、`QS21-075`、`cat-6`、`QS21-088`、`QS21-090`、`QS21-077`、`QS21-089`、`QS22-N003`、`QS21-091`、`neg`、`next`。
- 工单号候选：674-334（非归属裁决）。

### `09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/QS_334_R23_世界影响体量W分层总图_20261115.canvas`
- blob `e13bfb4511a9d41a0b6abbe12d895d8269c5748b`；128节点/1边；类型 text:126,file:2；重复ID 0；悬空边 0。
- V4 IDs：`world-ref`、`guide`、`report`、`data`、`band-0`、`QS21-001`、`QS21-002`、`QS21-048`、`band-1`、`QS21-049`、`band-2`、`QS21-006`、`QS21-040`、`QS21-014`、`QS21-012`、`QS21-011`、`QS22-N002`、`QS21-075`、`QS21-041`、`QS21-007`、`QS21-073`、`QS21-013`、`QS21-050`、`QS21-031`、`QS21-042`、`QS21-016`、`QS21-063`、`QS21-045`、`QS21-030`、`QS21-033`、`QS21-023`、`band-3`、`QS21-051`、`QS21-008`、`QS21-020`、`QS21-052`、`QS21-029`、`QS21-034`、`QS21-015`、`QS21-072`、`QS21-076`、`QS21-037`、`QS21-067`、`QS21-017`、`QS21-019`、`QS21-044`、`QS21-089`、`QS22-N001`、`QS21-039`、`QS21-066`、`QS21-043`、`QS21-068`、`QS21-074`、`QS21-056`、`QS21-092`、`QS21-026`、`QS21-069`、`QS21-009`、`QS21-080`、`QS21-077`、`QS21-071`、`QS21-004`、`QS21-032`、`QS21-057`、`QS21-021`、`QS21-003`、`QS21-091`、`QS21-024`、`QS21-027`、`QS21-055`、`QS21-086`、`QS21-090`、`QS22-N003`、`QS21-053`、`QS21-064`、`band-4`、`QS22-N004`、`QS21-047`、`QS21-038`、`QS21-054`、`QS21-010`、`QS21-018`、`QS21-093`、`QS21-088`、`QS21-083`、`QS21-087`、`QS21-059`、`QS21-084`、`QS21-097`、`QS21-095`、`QS21-065`、`QS21-081`、`QS21-094`、`QS21-082`、`band-5`、`QS21-085`、`QS21-096`、`band-6`、`QS21-028`、`QS21-060`、`QS21-058`、`QS21-061`、`QS21-022`、`QS21-005`、`QS21-078`、`QS21-070`、`QS21-025`、`QS21-062`、`band-7`、`QS21-079`、`QS22-N006`、`QS21-035`、`QS21-104`、`QS21-106`、`QS21-102`、`QS21-105`、`QS21-098`、`QS21-100`、`QS22-N005`、`QS21-103`、`QS21-101`、`QS21-108`、`QS21-107`、`QS21-099`、`QS21-036`、`QS21-046`、`note`、`next`。
- 工单号候选：674-334（非归属裁决）。

本批成功7/7，633节点/447边；重复ID 0；悬空边 0。
<!-- CANVAS-V4-BATCH-06A-12-END -->


## Canvas V4 节点定位增量｜2026-12-09 R06-A13
<!-- CANVAS-V4-BATCH-06A-13 -->
冻结 Canvas 源树 `4a5c18e3a561cf1fc9ec9c811875b733bae75db1`；本批读取7个唯一blob，成功7/7；原始Canvas只读。工单号仅为文本线索。

### `09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/QS_334_R24_全组织世界社会体量总树_20261115.canvas`
- blob `9abc177bd442f38c3842a789e3d05b9d5464f182`；128节点/49边；类型 text:126,file:2；重复ID 0；悬空边 0。
- V4 IDs：`WORLD`、`LEGEND`、`FILE_MASTER`、`FILE_DATA`、`CLASS-A`、`QS21-001`、`QS21-002`、`QS21-004`、`QS21-003`、`QS21-005`、`CLASS-B`、`QS21-006`、`QS21-014`、`QS21-012`、`QS21-011`、`QS22-N002`、`QS21-007`、`QS21-013`、`QS21-016`、`QS21-023`、`QS21-008`、`QS21-020`、`QS21-029`、`QS21-015`、`QS21-017`、`QS21-019`、`QS21-026`、`QS21-009`、`QS21-021`、`QS21-024`、`QS21-027`、`QS21-010`、`QS21-018`、`QS21-022`、`QS21-025`、`QS21-028`、`CLASS-C`、`QS21-031`、`QS21-030`、`QS21-033`、`QS21-034`、`QS21-037`、`QS21-039`、`QS21-032`、`QS22-N004`、`QS21-038`、`QS21-035`、`QS21-036`、`QS22-N006`、`CLASS-D`、`QS21-040`、`QS21-041`、`QS21-042`、`QS21-045`、`QS21-044`、`QS21-043`、`QS21-047`、`QS21-046`、`CLASS-E`、`QS21-048`、`QS21-049`、`QS21-050`、`QS21-051`、`QS21-052`、`QS21-056`、`QS21-057`、`QS21-055`、`QS21-053`、`QS21-054`、`QS21-059`、`QS21-058`、`QS21-060`、`QS21-061`、`QS21-062`、`CLASS-F`、`QS21-063`、`QS21-072`、`QS21-067`、`QS22-N001`、`QS21-066`、`QS21-068`、`QS21-069`、`QS21-071`、`QS21-064`、`QS21-065`、`QS21-070`、`CLASS-G`、`QS21-075`、`QS21-073`、`QS21-076`、`QS21-089`、`QS21-074`、`QS21-092`、`QS21-080`、`QS21-077`、`QS21-091`、`QS21-086`、`QS21-090`、`QS22-N003`、`QS21-093`、`QS21-088`、`QS21-083`、`QS21-087`、`QS21-084`、`QS21-097`、`QS21-095`、`QS21-081`、`QS21-094`、`QS21-082`、`QS21-085`、`QS21-096`、`QS21-078`、`QS21-079`、`QS21-098`、`QS21-099`、`CLASS-H`、`QS21-100`、`QS21-101`、`QS21-102`、`QS21-103`、`QS21-104`、`QS21-105`、`QS21-106`、`QS21-107`、`QS21-108`、`QS22-N005`、`AUDIT_STATUS`、`AUDIT_GAPS`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/QS_社会组织与W标记_阶段Canvas_20261114.canvas`
- blob `7c394aa21be21b99a8ce4bdca7e245adab2dbf58`；10节点/8边；类型 text:10；重复ID 0；悬空边 0。
- V4 IDs：`title`、`scope`、`court`、`tian`、`yulin`、`border`、`monks`、`wumiao`、`scene`、`gap`。
- 工单号候选：674-334（非归属裁决）。

### `09-给674（我）用的库/概念库/环境概念设计总库/总索引.canvas`
- blob `e1ecd50ef75026b029134f88d3492e0e288b1ff8`；54节点/53边；类型 text:54；重复ID 0；悬空边 0。
- V4 IDs：`title`、`a1_title`、`a2_title`、`a3_title`、`a4_title`、`a5_title`、`a1_nature`、`a1_arch`、`a1_city`、`a1_path`、`a2_real`、`a2_hist`、`a2_fantasy`、`a2_sci`、`a2_post`、`a2_surreal`、`a2_horror`、`a3_running`、`a3_ruin`、`a3_abandon`、`a3_war`、`a3_plant`、`a3_sunk`、`a3_ice`、`a3_burnt`、`a3_collapse`、`a3_new`、`a4_altar`、`a4_live`、`a4_battle`、`a4_trade`、`a4_escape`、`a4_entrance`、`a4_boss`、`a4_hidden`、`a4_sanctum`、`a5_holy`、`a5_cold`、`a5_danger`、`a5_lonely`、`a5_desolate`、`a5_creepy`、`a5_calm`、`a5_oppress`、`a5_fate`、`a5_warm`、`note`、`source_note`、`a6_social_title`、`a6_social_qingshan`、`a6_social_wumiao`、`a6_social_r01_governance`、`a6_social_r01_society`、`a6_social_r01_progress`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/矮人地底_is-a名词素材库.canvas`
- blob `615340032316f2cb97ead3689c430909faa5bbcd`；94节点/92边；类型 text:94；重复ID 0；悬空边 0。
- V4 IDs：`n1`、`n2`、`n3`、`n4`、`n5`、`n6`、`n7`、`n8`、`n9`、`n10`、`n11`、`n12`、`n13`、`n14`、`n15`、`n16`、`n17`、`n18`、`n19`、`n20`、`n21`、`n22`、`n23`、`n24`、`n25`、`n26`、`n27`、`n28`、`n29`、`n30`、`n31`、`n32`、`n33`、`n34`、`n35`、`n36`、`n37`、`n38`、`n39`、`n40`、`n41`、`n42`、`n43`、`n44`、`n45`、`n46`、`n47`、`n48`、`n49`、`n50`、`n51`、`n52`、`n53`、`n54`、`n55`、`n56`、`n57`、`n58`、`n59`、`n60`、`n61`、`n62`、`n63`、`n64`、`n65`、`n66`、`n67`、`n68`、`n69`、`n70`、`n71`、`n72`、`n73`、`n74`、`n75`、`n76`、`n77`、`n78`、`n79`、`n80`、`n81`、`n82`、`n83`、`n84`、`n85`、`n86`、`n87`、`n88`、`n89`、`n90`、`n91`、`n92`、`n93`、`n94`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/秘术学院_is-a名词素材库.canvas`
- blob `eccd201be9f549c55e45a60dd65771ae56944885`；94节点/92边；类型 text:94；重复ID 0；悬空边 0。
- V4 IDs：`n1`、`n2`、`n3`、`n4`、`n5`、`n6`、`n7`、`n8`、`n9`、`n10`、`n11`、`n12`、`n13`、`n14`、`n15`、`n16`、`n17`、`n18`、`n19`、`n20`、`n21`、`n22`、`n23`、`n24`、`n25`、`n26`、`n27`、`n28`、`n29`、`n30`、`n31`、`n32`、`n33`、`n34`、`n35`、`n36`、`n37`、`n38`、`n39`、`n40`、`n41`、`n42`、`n43`、`n44`、`n45`、`n46`、`n47`、`n48`、`n49`、`n50`、`n51`、`n52`、`n53`、`n54`、`n55`、`n56`、`n57`、`n58`、`n59`、`n60`、`n61`、`n62`、`n63`、`n64`、`n65`、`n66`、`n67`、`n68`、`n69`、`n70`、`n71`、`n72`、`n73`、`n74`、`n75`、`n76`、`n77`、`n78`、`n79`、`n80`、`n81`、`n82`、`n83`、`n84`、`n85`、`n86`、`n87`、`n88`、`n89`、`n90`、`n91`、`n92`、`n93`、`n94`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/精灵森林_is-a名词素材库.canvas`
- blob `47662f5d9c6c97eab0625cd32a2520364ea7d76f`；97节点/95边；类型 text:97；重复ID 0；悬空边 0。
- V4 IDs：`n1`、`n2`、`n3`、`n4`、`n5`、`n6`、`n7`、`n8`、`n9`、`n10`、`n11`、`n12`、`n13`、`n14`、`n15`、`n16`、`n17`、`n18`、`n19`、`n20`、`n21`、`n22`、`n23`、`n24`、`n25`、`n26`、`n27`、`n28`、`n29`、`n30`、`n31`、`n32`、`n33`、`n34`、`n35`、`n36`、`n37`、`n38`、`n39`、`n40`、`n41`、`n42`、`n43`、`n44`、`n45`、`n46`、`n47`、`n48`、`n49`、`n50`、`n51`、`n52`、`n53`、`n54`、`n55`、`n56`、`n57`、`n58`、`n59`、`n60`、`n61`、`n62`、`n63`、`n64`、`n65`、`n66`、`n67`、`n68`、`n69`、`n70`、`n71`、`n72`、`n73`、`n74`、`n75`、`n76`、`n77`、`n78`、`n79`、`n80`、`n81`、`n82`、`n83`、`n84`、`n85`、`n86`、`n87`、`n88`、`n89`、`n90`、`n91`、`n92`、`n93`、`n94`、`n95`、`n96`、`n97`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/自然之灵_is-a名词素材库.canvas`
- blob `6c73d8fd600fadef873c95ae84e9e7f4eabfa0e0`；95节点/93边；类型 text:95；重复ID 0；悬空边 0。
- V4 IDs：`n1`、`n2`、`n3`、`n4`、`n5`、`n6`、`n7`、`n8`、`n9`、`n10`、`n11`、`n12`、`n13`、`n14`、`n15`、`n16`、`n17`、`n18`、`n19`、`n20`、`n21`、`n22`、`n23`、`n24`、`n25`、`n26`、`n27`、`n28`、`n29`、`n30`、`n31`、`n32`、`n33`、`n34`、`n35`、`n36`、`n37`、`n38`、`n39`、`n40`、`n41`、`n43`、`n44`、`n45`、`n46`、`n47`、`n48`、`n49`、`n50`、`n51`、`n52`、`n53`、`n54`、`n55`、`n56`、`n57`、`n58`、`n59`、`n60`、`n61`、`n62`、`n63`、`n64`、`n65`、`n66`、`n67`、`n68`、`n69`、`n70`、`n71`、`n72`、`n73`、`n74`、`n75`、`n76`、`n77`、`n78`、`n79`、`n80`、`n81`、`n82`、`n83`、`n84`、`n85`、`n86`、`n87`、`n88`、`n89`、`n90`、`n91`、`n92`、`n93`、`n94`、`n95`、`n42`。
- 工单号候选：无（非归属裁决）。

本批成功7/7，572节点/482边；重复ID 0；悬空边 0。
<!-- CANVAS-V4-BATCH-06A-13-END -->


## Canvas V4 节点定位增量｜2026-12-09 R06-A14
<!-- CANVAS-V4-BATCH-06A-14 -->
冻结 Canvas 源树 `4a5c18e3a561cf1fc9ec9c811875b733bae75db1`；本批读取7个唯一blob，成功7/7；原始Canvas只读。工单号仅为文本线索。

### `09-给674（我）用的库/概念库/血源诅咒_is-a名词素材库.canvas`
- blob `c701b0ecc281ffbb8c1863737a72660aebf0f498`；93节点/91边；类型 text:93；重复ID 0；悬空边 0。
- V4 IDs：`n1`、`n2`、`n3`、`n4`、`n5`、`n6`、`n7`、`n8`、`n9`、`n10`、`n11`、`n12`、`n13`、`n14`、`n15`、`n16`、`n17`、`n18`、`n19`、`n20`、`n21`、`n22`、`n23`、`n24`、`n25`、`n26`、`n27`、`n28`、`n29`、`n30`、`n31`、`n32`、`n33`、`n34`、`n35`、`n36`、`n37`、`n38`、`n39`、`n40`、`n41`、`n42`、`n43`、`n44`、`n45`、`n46`、`n47`、`n48`、`n49`、`n50`、`n51`、`n52`、`n53`、`n54`、`n55`、`n56`、`n57`、`n58`、`n59`、`n60`、`n61`、`n62`、`n63`、`n64`、`n65`、`n66`、`n67`、`n68`、`n69`、`n70`、`n71`、`n72`、`n73`、`n74`、`n75`、`n76`、`n77`、`n78`、`n79`、`n80`、`n81`、`n82`、`n83`、`n84`、`n85`、`n86`、`n87`、`n88`、`n89`、`n90`、`n91`、`n92`、`n93`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/远古创世_is-a名词素材库.canvas`
- blob `337bcc88163eeba4a33ce71c812060e16f39f2c7`；93节点/91边；类型 text:93；重复ID 0；悬空边 0。
- V4 IDs：`n1`、`n2`、`n3`、`n4`、`n5`、`n6`、`n7`、`n8`、`n9`、`n10`、`n11`、`n12`、`n13`、`n14`、`n15`、`n16`、`n17`、`n18`、`n19`、`n20`、`n21`、`n22`、`n23`、`n24`、`n25`、`n26`、`n27`、`n28`、`n29`、`n30`、`n31`、`n32`、`n33`、`n34`、`n35`、`n36`、`n37`、`n38`、`n39`、`n40`、`n41`、`n42`、`n43`、`n44`、`n45`、`n46`、`n47`、`n48`、`n49`、`n50`、`n51`、`n52`、`n53`、`n54`、`n56`、`n57`、`n58`、`n59`、`n60`、`n61`、`n62`、`n64`、`n65`、`n66`、`n67`、`n68`、`n69`、`n70`、`n71`、`n72`、`n73`、`n74`、`n75`、`n76`、`n77`、`n78`、`n79`、`n80`、`n81`、`n82`、`n83`、`n84`、`n85`、`n86`、`n87`、`n88`、`n89`、`n90`、`n91`、`n92`、`n93`、`n94`、`n55`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/骑士王国_is-a名词素材库.canvas`
- blob `ccb0e54ddd46ec6f8e691292ccc37742866a244e`；93节点/91边；类型 text:93；重复ID 0；悬空边 0。
- V4 IDs：`n1`、`n2`、`n3`、`n4`、`n5`、`n6`、`n7`、`n8`、`n9`、`n10`、`n11`、`n12`、`n13`、`n14`、`n15`、`n16`、`n17`、`n18`、`n19`、`n20`、`n21`、`n22`、`n23`、`n24`、`n25`、`n26`、`n27`、`n28`、`n29`、`n30`、`n31`、`n32`、`n33`、`n34`、`n35`、`n36`、`n37`、`n38`、`n39`、`n40`、`n41`、`n42`、`n43`、`n44`、`n45`、`n46`、`n47`、`n48`、`n49`、`n50`、`n51`、`n52`、`n53`、`n54`、`n55`、`n56`、`n57`、`n58`、`n59`、`n60`、`n61`、`n62`、`n63`、`n64`、`n65`、`n66`、`n67`、`n68`、`n69`、`n70`、`n71`、`n72`、`n73`、`n74`、`n75`、`n76`、`n77`、`n78`、`n79`、`n80`、`n81`、`n82`、`n83`、`n84`、`n85`、`n86`、`n87`、`n88`、`n89`、`n90`、`n91`、`n92`、`n93`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/魂系_is-a名词素材库.canvas`
- blob `42243352357f033cfd3f04030e618b409c7f636e`；94节点/92边；类型 text:94；重复ID 0；悬空边 0。
- V4 IDs：`n1`、`n2`、`n3`、`n4`、`n5`、`n6`、`n7`、`n8`、`n9`、`n10`、`n11`、`n12`、`n13`、`n14`、`n15`、`n16`、`n17`、`n18`、`n19`、`n20`、`n21`、`n22`、`n23`、`n24`、`n25`、`n26`、`n27`、`n28`、`n29`、`n30`、`n31`、`n32`、`n33`、`n34`、`n35`、`n36`、`n37`、`n38`、`n39`、`n40`、`n41`、`n42`、`n43`、`n44`、`n45`、`n46`、`n47`、`n48`、`n49`、`n50`、`n51`、`n52`、`n53`、`n54`、`n55`、`n56`、`n57`、`n58`、`n59`、`n60`、`n61`、`n62`、`n63`、`n64`、`n65`、`n66`、`n67`、`n68`、`n69`、`n70`、`n71`、`n72`、`n73`、`n74`、`n75`、`n76`、`n77`、`n78`、`n79`、`n80`、`n81`、`n82`、`n83`、`n84`、`n85`、`n86`、`n87`、`n88`、`n89`、`n90`、`n91`、`n92`、`n93`、`n94`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_乌托邦仙境.canvas`
- blob `11516f225ad598c3952b61f13b865f62088c5767`；11节点/10边；类型 text:11；重复ID 0；悬空边 0。
- V4 IDs：`root`、`ty_zn`、`ty_xbz`、`ty_xn`、`ty_nx`、`work_0`、`work_1`、`work_2`、`principle`、`trap`、`seal`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_亡灵诅咒.canvas`
- blob `f179615157e3497ab65a02395bb4837f86d29ad1`；11节点/10边；类型 text:11；重复ID 0；悬空边 0。
- V4 IDs：`root`、`ty_nx`、`ty_x`、`ty_nz`、`ty_zn`、`work_0`、`work_1`、`work_2`、`principle`、`trap`、`seal`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_哥特奇幻.canvas`
- blob `9a4a63c176168f303f4e02df1951c51f7ecab9d5`；11节点/10边；类型 text:11；重复ID 0；悬空边 0。
- V4 IDs：`root`、`ty_zn`、`ty_xz`、`ty_n`、`ty_x`、`work_0`、`work_1`、`work_2`、`principle`、`trap`、`seal`。
- 工单号候选：无（非归属裁决）。

本批成功7/7，406节点/395边；重复ID 0；悬空边 0。
<!-- CANVAS-V4-BATCH-06A-14-END -->


## Canvas V4 节点定位增量｜2026-12-09 R06-A15
<!-- CANVAS-V4-BATCH-06A-15 -->
冻结 Canvas 源树 `4a5c18e3a561cf1fc9ec9c811875b733bae75db1`；本批读取7个唯一blob，成功7/7；原始Canvas只读。工单号仅为文本线索。

### `09-给674（我）用的库/概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_天使神域.canvas`
- blob `dee4bac882b46350d468b982cb27ca68fc614250`；11节点/10边；类型 text:11；重复ID 0；悬空边 0。
- V4 IDs：`root`、`ty_zn`、`ty_zx`、`ty_xn`、`ty_xzn`、`work_0`、`work_1`、`work_2`、`principle`、`trap`、`seal`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_巨人山脉.canvas`
- blob `b06b5ce534eadbc3d9b1d877043f3e814b77832e`；11节点/10边；类型 text:11；重复ID 0；悬空边 0。
- V4 IDs：`root`、`ty_n`、`ty_xz`、`ty_nz`、`ty_zn`、`work_0`、`work_1`、`work_2`、`principle`、`trap`、`seal`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_时间遗迹.canvas`
- blob `89038c0fe0a0c9b544cf35b2fc1811f295cfc80a`；11节点/10边；类型 text:11；重复ID 0；悬空边 0。
- V4 IDs：`root`、`ty_xz`、`ty_nz`、`ty_n`、`ty_zn`、`work_0`、`work_1`、`work_2`、`principle`、`trap`、`seal`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_末世废土.canvas`
- blob `a7512550724fa5cc4683f162dddc45f750775d75`；11节点/10边；类型 text:11；重复ID 0；悬空边 0。
- V4 IDs：`root`、`ty_xn`、`ty_x`、`ty_zx`、`ty_xz`、`work_0`、`work_1`、`work_2`、`principle`、`trap`、`seal`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_洛夫克拉夫特.canvas`
- blob `e4b311fddb94c23e67dd1b5e4c8f7ff3eba51f44`；11节点/10边；类型 text:11；重复ID 0；悬空边 0。
- V4 IDs：`root`、`ty_xz`、`ty_x`、`ty_zn`、`ty_nx`、`work_0`、`work_1`、`work_2`、`principle`、`trap`、`seal`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_海盗航海.canvas`
- blob `7b1ea8b1535eeb64478acbec877b0c4ee60b160b`；11节点/10边；类型 text:11；重复ID 0；悬空边 0。
- V4 IDs：`root`、`ty_xz`、`ty_zx`、`ty_n`、`ty_x`、`work_0`、`work_1`、`work_2`、`principle`、`trap`、`seal`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_深渊混沌.canvas`
- blob `18426a085ab7249f9d6f1a44f9e577d671956620`；11节点/10边；类型 text:11；重复ID 0；悬空边 0。
- V4 IDs：`root`、`ty_xz`、`ty_x`、`ty_n`、`ty_xbz`、`work_0`、`work_1`、`work_2`、`principle`、`trap`、`seal`。
- 工单号候选：无（非归属裁决）。

本批成功7/7，77节点/70边；重复ID 0；悬空边 0。
<!-- CANVAS-V4-BATCH-06A-15-END -->


## Canvas V4 节点定位增量｜2026-12-09 R06-A16
<!-- CANVAS-V4-BATCH-06A-16 -->
冻结 Canvas 源树 `4a5c18e3a561cf1fc9ec9c811875b733bae75db1`；本批读取7个唯一blob，成功7/7；原始Canvas只读。工单号仅为文本线索。

### `09-给674（我）用的库/概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_游牧流浪.canvas`
- blob `471380791c42727eec515c3093177ebac9159925`；11节点/10边；类型 text:11；重复ID 0；悬空边 0。
- V4 IDs：`root`、`ty_xz`、`ty_n`、`ty_zn`、`ty_x`、`work_0`、`work_1`、`work_2`、`principle`、`trap`、`seal`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_矮人地底.canvas`
- blob `a81adc42bf76e8e6e36fa17da204dd34e4b47baa`；11节点/10边；类型 text:11；重复ID 0；悬空边 0。
- V4 IDs：`root`、`ty_xn`、`ty_zx`、`ty_n`、`ty_xz`、`work_0`、`work_1`、`work_2`、`principle`、`trap`、`seal`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_秘术学院.canvas`
- blob `7c882d3db2aeb16bb122175e3f23907aa43a9bdc`；11节点/10边；类型 text:11；重复ID 0；悬空边 0。
- V4 IDs：`root`、`ty_xn`、`ty_zn`、`ty_nx`、`ty_xbz`、`work_0`、`work_1`、`work_2`、`principle`、`trap`、`seal`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_精灵森林.canvas`
- blob `b48dbafd54d3d1fb2f1d1ba6894c1d997c8841fc`；11节点/10边；类型 text:11；重复ID 0；悬空边 0。
- V4 IDs：`root`、`zn`、`n`、`nz`、`xz`、`lotr_elf`、`mononoke`、`darksouls_fair`、`principle`、`trap`、`seal`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_自然之灵.canvas`
- blob `12c5a2d46c0e49b2b80f7a3d2db1bdc6a6a4e2bb`；11节点/10边；类型 text:11；重复ID 0；悬空边 0。
- V4 IDs：`root`、`ty_zn`、`ty_nz`、`ty_n`、`ty_xz`、`work_0`、`work_1`、`work_2`、`principle`、`trap`、`seal`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_血源诅咒.canvas`
- blob `3fcd4cb36d5beba3845a7b0d7a7d0e97b802aa46`；11节点/10边；类型 text:11；重复ID 0；悬空边 0。
- V4 IDs：`root`、`ty_x`、`ty_nx`、`ty_zn`、`ty_xz`、`work_0`、`work_1`、`work_2`、`principle`、`trap`、`seal`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_远古创世.canvas`
- blob `9b90b62a754376d5b5b57dfee3618420d22a7930`；11节点/10边；类型 text:11；重复ID 0；悬空边 0。
- V4 IDs：`root`、`ty_zn`、`ty_xz`、`ty_z`、`ty_n`、`work_0`、`work_1`、`work_2`、`principle`、`trap`、`seal`。
- 工单号候选：无（非归属裁决）。

本批成功7/7，77节点/70边；重复ID 0；悬空边 0。
<!-- CANVAS-V4-BATCH-06A-16-END -->


## Canvas V4 节点定位增量｜2026-12-09 R06-A17
<!-- CANVAS-V4-BATCH-06A-17 -->
冻结 Canvas 源树 `4a5c18e3a561cf1fc9ec9c811875b733bae75db1`；本批读取7个唯一blob，成功7/7；原始Canvas只读。工单号仅为文本线索。

### `09-给674（我）用的库/概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_骑士王国.canvas`
- blob `d33153525f3008b13ba3aba7105d51fb7a888735`；11节点/10边；类型 text:11；重复ID 0；悬空边 0。
- V4 IDs：`root`、`ty_zx`、`ty_xn`、`ty_zn`、`ty_nx`、`work_0`、`work_1`、`work_2`、`principle`、`trap`、`seal`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_魂系.canvas`
- blob `401012e3a6a6ee080af527515b0bd255d2ad9391`；11节点/10边；类型 text:11；重复ID 0；悬空边 0。
- V4 IDs：`root`、`ty_xz`、`ty_n`、`ty_zx`、`ty_nz`、`work_0`、`work_1`、`work_2`、`principle`、`trap`、`seal`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/奇幻_龙与魔法.canvas`
- blob `15a3d737ff1a962f1a108c385676f2b32b5b174a`；13节点/12边；类型 text:13；重复ID 0；悬空边 0。
- V4 IDs：`root`、`zn`、`zx`、`x`、`n`、`xz`、`lotr`、`asong`、`witcher`、`darksouls`、`principle`、`trap`、`seal`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/环境_城市聚落.canvas`
- blob `86891c5cc57b8576894dce1ae3fe866633676574`；11节点/10边；类型 text:11；重复ID 0；悬空边 0。
- V4 IDs：`root`、`ty_xn`、`ty_nx`、`ty_zx`、`ty_xbz`、`work_0`、`work_1`、`work_2`、`principle`、`trap`、`seal`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/环境_幻想异界.canvas`
- blob `5006011cbc49e4df4e17bc5657b1cfd695582d35`；11节点/10边；类型 text:11；重复ID 0；悬空边 0。
- V4 IDs：`root`、`ty_xz`、`ty_zn`、`ty_n`、`ty_x`、`work_0`、`work_1`、`work_2`、`principle`、`trap`、`seal`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/环境_废墟遗迹.canvas`
- blob `5b825f6ced5506a5e700946c1ad8065a661abbce`；11节点/10边；类型 text:11；重复ID 0；悬空边 0。
- V4 IDs：`root`、`ty_xz`、`ty_n`、`ty_nz`、`ty_nx`、`work_0`、`work_1`、`work_2`、`principle`、`trap`、`seal`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/环境_秘境圣所.canvas`
- blob `3303e3c9e02f0418bfd094e97e8039b70209dc69`；11节点/10边；类型 text:11；重复ID 0；悬空边 0。
- V4 IDs：`root`、`ty_zn`、`ty_n`、`ty_xz`、`ty_nx`、`work_0`、`work_1`、`work_2`、`principle`、`trap`、`seal`。
- 工单号候选：无（非归属裁决）。

本批成功7/7，79节点/72边；重复ID 0；悬空边 0。
<!-- CANVAS-V4-BATCH-06A-17-END -->


## Canvas V4 节点定位增量｜2026-12-09 R06-A18
<!-- CANVAS-V4-BATCH-06A-18 -->
冻结 Canvas 源树 `4a5c18e3a561cf1fc9ec9c811875b733bae75db1`；本批读取7个唯一blob，成功7/7；原始Canvas只读。工单号仅为文本线索。

### `09-给674（我）用的库/概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/环境_自然环境.canvas`
- blob `9df4fa3b039d1fe5ffb45d4f68396c15328de49e`；11节点/10边；类型 text:11；重复ID 0；悬空边 0。
- V4 IDs：`root`、`ty_n`、`ty_zn`、`ty_nz`、`ty_xz`、`work_0`、`work_1`、`work_2`、`principle`、`trap`、`seal`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/概念库/🏞️ 环境概念设计 n+xn 空间承载+规则/🧙 奇幻环境设计 xz+zn 不可能的体系/环境概念设计_五维分类.canvas`
- blob `a9b2c4373f4b27ed7dec2cd4836f3aee45dbebcb`；13节点/12边；类型 text:13；重复ID 0；悬空边 0。
- V4 IDs：`title`、`dim1`、`dim1_sub`、`dim2`、`dim2_sub`、`dim3`、`dim3_sub`、`dim4`、`dim4_sub`、`dim5`、`dim5_sub`、`note`、`seal`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/漫画理论/韩国漫画大学课程库/04_知识模块/角色心理与行为库_R7运行总览.canvas`
- blob `3bd71b290d209c47a2c77a707c2df2723b7d8235`；26节点/20边；类型 text:22,file:4；重复ID 0；悬空边 0。
- V4 IDs：`hdr`、`mainfile`、`interface`、`table`、`method`、`s0`、`s1`、`s2`、`s3`、`s4`、`s5`、`s6`、`s7`、`psy`、`motive`、`event`、`variable`、`ty`、`graph`、`arc`、`baseline`、`eventcard`、`pressure`、`tencard`、`arccard`、`warn`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/漫画理论/韩国漫画大学课程库/专业课程_R6_C模式运行工作台.canvas`
- blob `c9d105b238503952e4f1ba6cb90ee649b1dce171`；21节点/16边；类型 text:16,file:2,group:3；重复ID 0；悬空边 0。
- V4 IDs：`root`、`main`、`spec`、`selectG`、`chapter`、`object`、`rel`、`trigger`、`runG`、`nodes`、`relation`、`conditions`、`action`、`cost`、`next`、`gate`、`outG`、`output`、`theme`、`proof`、`guard`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/漫画理论/韩国漫画大学课程库/专业课程_R6全量十元知识主工作台.canvas`
- blob `a01734125d9cc070483cd337257f26159bcdedd7`；34节点/15边；类型 text:7,file:22,group:5；重复ID 0；悬空边 0。
- V4 IDs：`root`、`entry`、`spec`、`canon`、`backup`、`readme`、`g1`、`world`、`psy`、`story`、`genre`、`g1note`、`g2`、`obj`、`beh`、`resp`、`chain`、`g2note`、`g3`、`board`、`draw`、`color`、`anim`、`g3note`、`g4`、`hist`、`platform`、`ai`、`industry`、`g4note`、`out`、`accept`、`runtime`、`final`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/漫画理论/韩国漫画大学课程库/韩国漫画大学课程库_十元化总览.canvas`
- blob `e80817b3523db108ba1a8e735141b2337cce3684`；57节点/34边；类型 text:10,file:39,group:8；重复ID 0；悬空边 0。
- V4 IDs：`rootten01`、`index0002`、`tenring01`、`timegrp01`、`timetext1`、`outlineT`、`trainingT`、`platformT`、`matrixT`、`bodygrp01`、`bodytext1`、`psychoB`、`drawB`、`historyB`、`aiB`、`spacegrp1`、`spacetext1`、`worldS`、`boardS`、`colorS`、`animS`、`causegrp1`、`causetext1`、`storyC`、`genreC`、`industryC`、`auditC`、`fategrp01`、`fatetext1`、`schoolcmpF`、`booksF`、`pendingF`、`sourceF`、`schoolgrp2`、`schoolcmp2`、`ck2`、`sj2`、`gj2`、`sc2`、`sm2`、`cj2`、`km2`、`coverS2`、`sourceS2`、`schoolnote`、`evidgrp01`、`evidenceR`、`termsR`、`readmeR`、`booksR`、`pendingR`、`sourceR`、`evidnote`、`chaingrp01`、`chaintext1`、`matrixChain`、`auditChain`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/漫画理论/韩国漫画大学课程库/韩国漫画大学课程库_总览.canvas`
- blob `8301f7aa1da24db017b994da1b918b91709532af`；36节点/32边；类型 text:1,file:32,group:3；重复ID 0；悬空边 0。
- V4 IDs：`root0001`、`index0001`、`outline001`、`matrix0001`、`train00001`、`schoolgrp1`、`schoolcmp1`、`ck000001`、`sj000001`、`gj000001`、`sc000001`、`sm000001`、`cj000001`、`km000001`、`cover0001`、`source001`、`knowgrp01`、`knowread1`、`story001`、`psycho001`、`world001`、`genre001`、`board001`、`draw0001`、`color001`、`anim0001`、`history01`、`ai000001`、`platform1`、`industry1`、`resourceg1`、`books0001`、`pending01`、`evidence1`、`terms0001`、`audit0001`。
- 工单号候选：无（非归属裁决）。

本批成功7/7，198节点/139边；重复ID 0；悬空边 0。
<!-- CANVAS-V4-BATCH-06A-18-END -->


## Canvas V4 节点定位增量｜2026-12-09 R06-A19
<!-- CANVAS-V4-BATCH-06A-19 -->
冻结 Canvas 源树 `4a5c18e3a561cf1fc9ec9c811875b733bae75db1`；本批读取7个唯一blob，成功7/7；原始Canvas只读。工单号仅为文本线索。

### `09-给674（我）用的库/画画理论/个人绘画发展诊断_线稿收束30天计划.canvas`
- blob `fd59cc480beddb10d28e2deee97b87c33f4e9cb0`；50节点/34边；类型 group:1,text:45,file:4；重复ID 0；悬空边 0。
- V4 IDs：`f1977a22e7ae48f1`、`strength_2`、`strength_3`、`problem_2`、`problem_3`、`problem_4`、`6cb3689db9071812`、`f8e13af749399966`、`f5717a72751b850a`、`492eebabd53b9f58`、`title`、`main_note`、`teacher_title`、`teacher_primary`、`teacher_secondary`、`teacher_third`、`teacher_avoid`、`teacher_dm`、`teacher_channels`、`daily_rule`、`strength_1`、`week_1`、`week_2`、`week_3`、`week_4`、`acceptance`、`direction`、`first_action`、`reference_map`、`ac1298028a35b564`、`strength_title`、`problem_title`、`problem_1`、`training_title`、`accept_title`、`601fa6c2b444af1e`、`9f79bfe16bb2e0ce`、`644cd89125ca6e2d`、`a1fee2bff0c0d802`、`dcf66d6d30610be2`、`29b2f3e6b0e16a41`、`ab74a419227202b2`、`38685228fa847e04`、`7792f684a88f8562`、`8ed075b88aa03b52`、`501ff45b42d5a3c3`、`6766c3860ccfa2c2`、`fecb57534a61023d`、`474362f5bf440a80`、`8dc8549fa6a6f377`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/画画理论/分镜知识_五行十元分析.canvas`
- blob `b88e69456337c15e8f90260d96dc875205640d2e`；36节点/37边；类型 text:36；重复ID 0；悬空边 0。
- V4 IDs：`title`、`core`、`dim_time`、`dim_onto`、`dim_space`、`dim_cause`、`dim_fate`、`xn`、`z`、`zn`、`x`、`xhz`、`n`、`zx`、`nx`、`xz`、`nz`、`rule`、`k_func`、`k_scale`、`k_comp`、`k_action`、`k_time`、`k_cut`、`k_sound`、`chain_title`、`chain_a`、`chain_b`、`chain_c`、`chain_d`、`chain_e`、`chain_note`、`template`、`production`、`check`、`summary`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/画画理论/帧数节奏_十元克制映射.canvas`
- blob `830f160c110b61a2e0cc2c46e42f6d78dc2dee3b`；25节点/28边；类型 text:25；重复ID 0；悬空边 0。
- V4 IDs：`title`、`core`、`t1_3`、`t1_3_f`、`t1_3_main`、`t1_3_ex`、`t4_6`、`t4_6_f`、`t4_6_main`、`t4_6_ex`、`t6_10`、`t6_10_f`、`t6_10_main`、`t6_10_ex`、`fps_band`、`fps8`、`fps12`、`fps16`、`fps20`、`fps24`、`fastpath`、`triangle`、`structure30`、`errors`、`seal`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/画画理论/海报构成/海报构成的八项体系.canvas`
- blob `c6977e5fe3265da760900c05f7b28571349050aa`；33节点/31边；类型 text:28,file:5；重复ID 0；悬空边 0。
- V4 IDs：`root`、`xing`、`yi`、`kong`、`wen`、`shi`、`ceng`、`bu1`、`ke1`、`ke2`、`interact`、`sheng1`、`sheng2`、`adv`、`xingyi`、`tonggou`、`zhengfu`、`tuwen`、`seal`、`b71e29da0044475a`、`jiexing`、`449a2a74f2341a4e`、`zhi`、`formula`、`combo2`、`combo1`、`combo3`、`99c6f75aafbbefec`、`ed0e5ad42301283b`、`00f72e14448c1d07`、`f732d4041b46d62b`、`ae3f0b9d51046f0b`、`xu`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/画画理论/版式/B_结构对齐_十元映射与参考图谱.canvas`
- blob `ccc93deae320aa7d28034f6fa877be876b3783a2`；15节点/13边；类型 text:9,file:1,link:5；重复ID 0；悬空边 0。
- V4 IDs：`title`、`note`、`grid`、`edge`、`perspective`、`architecture`、`module`、`grid_ref`、`edge_ref`、`perspective_ref`、`architecture_ref`、`module_ref`、`workflow`、`choose`、`image_style`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/画画理论/版式/字体设计的十元总树.canvas`
- blob `e33c3b7a9d1d6ec61357f4d7d90148094fd441a1`；48节点/25边；类型 text:41,file:7；重复ID 0；悬空边 0。
- V4 IDs：`root`、`seal`、`role`、`type`、`shape`、`size`、`weight`、`spacing`、`direction`、`align`、`process`、`image`、`material`、`risk`、`role_d`、`type_d`、`shape_d`、`size_d`、`weight_d`、`spacing_d`、`direction_d`、`align_d`、`process_d`、`image_d`、`material_d`、`risk_d`、`8b4133caab755436`、`f9b0bb66b7298712`、`2c59351c54799b17`、`0e890f87253da39c`、`92b239251e82a159`、`b6f9f3dda79e3815`、`7d099f5c76a559e7`、`f_hei`、`f_yuan`、`f_song`、`f_fangsong`、`f_kai`、`f_li`、`f_zhuan`、`f_xing`、`f_cao`、`f_weibei`、`f_dengxian`、`f_xiangsu`、`f_shouxie`、`f_meishu`、`f_gote`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/画画理论/版式/对齐的n+xn骨架系统.canvas`
- blob `28811acd67a89172aeeefecd5eca4dae453dd491`；61节点/47边；类型 text:29,file:32；重复ID 0；悬空边 0。
- V4 IDs：`types`、`t7_break`、`t6_edge`、`7b0a816ea167bbca`、`t1_center`、`root`、`t5_bottom`、`t3_right`、`t2_left`、`4d97c0d3be509aef`、`176bc7fe3d3653f9`、`76218ed17eb865ee`、`dc576ce14c584c46`、`aec36fc21f7bc409`、`ff94f4e583815c02`、`fa4fbdfb6485d82a`、`980219623536432e`、`375fc4e8d7ae3dd7`、`d1_weak`、`d2_strong`、`d3_just`、`seal`、`control`、`50279f22cc5b48cc`、`01c353d903343b8c`、`ed01891fa52de1f9`、`8880b617f1851817`、`7bb09fd7a91e65d3`、`9ab835d2b11fd3cf`、`b17139d798faa356`、`t4_top`、`eabb73f89d1ac2c0`、`32e6be08920fa0f3`、`33d7cf973d6869ef`、`a0aad29c5105dc14`、`93b8f9fb510c3ab5`、`ddc7b9d08de7b043`、`e18dbf35f2345673`、`570ace003b210b55`、`c94421e7cb492774`、`ae95c5217c30e2c4`、`2019ce75d9b93c44`、`69c11c56fea9dd61`、`zn_axis`、`x_fake`、`x_destroy`、`xz_break`、`zx_drive`、`nz_soft`、`n_carry`、`xn_rule`、`nx_hide`、`z_visible`、`core`、`66ed6fc20127ca0a`、`6cfd9e6f4c89e119`、`21f42acd3c3afbf3`、`96be7ae1fb3ea2e6`、`cfda1cabb892bce6`、`b8d7af5384bd8d7c`、`276b9ad8049473dd`。
- 工单号候选：无（非归属裁决）。

本批成功7/7，268节点/215边；重复ID 0；悬空边 0。
<!-- CANVAS-V4-BATCH-06A-19-END -->


## Canvas V4 节点定位增量｜2026-12-09 R06-A20
<!-- CANVAS-V4-BATCH-06A-20 -->
冻结 Canvas 源树 `4a5c18e3a561cf1fc9ec9c811875b733bae75db1`；本批读取7个唯一blob，成功7/7；原始Canvas只读。工单号仅为文本线索。

### `09-给674（我）用的库/画画理论/版式/版式设计的十元大全景.canvas`
- blob `f028cfc25fcb2f1c815e4ccb4054cdd2258adf62`；30节点/30边；类型 text:30；重复ID 0；悬空边 0。
- V4 IDs：`root`、`align`、`white`、`contrast`、`hierarchy`、`repeat`、`balance`、`interact`、`style`、`check`、`sheng1`、`sheng2`、`ke1`、`ke2`、`bu1`、`modern`、`gothic`、`swiss`、`archive`、`wabi`、`cyber`、`punk`、`pop`、`check1`、`check2`、`check3`、`check4`、`check5`、`check6`、`seal`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/画画理论/版式/留白的n+nx呼吸系统.canvas`
- blob `38887576d6fffdd7c68ba95b37731b9ce6def1ab`；25节点/24边；类型 text:25；重复ID 0；悬空边 0。
- V4 IDs：`root`、`core`、`types`、`quality`、`n`、`nx`、`z`、`zn`、`xn`、`xz`、`nz`、`x_dark`、`t1`、`t2`、`t3`、`t4`、`t5`、`t6`、`t7`、`c1_ratio`、`c2_less`、`c3_more`、`c4_check`、`template`、`seal`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/画画理论/线稿/线稿收束_找老师与参考图谱.canvas`
- blob `e650683f3fa6454401df7ed15b5016f0dd44b1dc`；20节点/21边；类型 text:19,file:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`note_file`、`teacher_title`、`teacher_1`、`teacher_2`、`teacher_3`、`teacher_keywords`、`teacher_test`、`teacher_dm`、`artist_title`、`inoue`、`yoshida`、`murata`、`terada`、`shinkawa`、`kim`、`four_layers`、`three_questions`、`not_now`、`one_sentence`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/画画理论/绘画基础误区与解决方案.canvas`
- blob `7fca5a448a895853182abf0dd99192f578b72c01`；17节点/16边；类型 text:16,file:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`source_note`、`misconception_title`、`mis_1`、`mis_2`、`mis_3`、`chain_title`、`perspective`、`copy_accuracy`、`analysis`、`sketch`、`composition`、`hair`、`advanced_shape`、`practice_path`、`checklist`、`one_sentence`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/画画理论/镜头时间感.canvas`
- blob `732b29d3cda9a8ceadebf20698a7fa3871495ed2`；20节点/24边；类型 text:20；重复ID 0；悬空边 0。
- V4 IDs：`root`、`core-formula`、`t1_3`、`t1_3_main`、`t1_3_sub`、`t1_3_example`、`t4_6`、`t4_6_main`、`t4_6_sub`、`t4_6_role`、`t6_10`、`t6_10_main`、`t6_10_sub`、`t6_10_xn_trap`、`errors`、`seal`、`balance`、`30s_general`、`xn_music_source`、`triangle`。
- 工单号候选：无（非归属裁决）。

### `09-给674（我）用的库/竞技游戏运营与上分/LOL_高级运营与上分_研究总图.canvas`
- blob `8c71bf5fb64fd50153570542cfd72b98f807ffd1`；26节点/12边；类型 group:9,file:11,text:6；重复ID 0；悬空边 0。
- V4 IDs：`grp-knowledge`、`grp-know-wave`、`grp-know-map`、`node-hub`、`node-r1`、`node-r2`、`node-r3`、`node-r4`、`grp-practice`、`grp-prac-macro`、`grp-prac-review`、`node-focus`、`node-r5`、`node-adv-example`、`node-r6`、`node-template`、`node-role-specific`、`node-pro-evidence`、`grp-wr`、`grp-wr-macro`、`grp-wr-fight`、`node-wr-hub`、`node-wr-specialist`、`node-wr-convert`、`node-wr-team`、`node-wr-test`。
- 工单号候选：674-316（非归属裁决）。

### `09-给674（我）用的库/黎黎隆_问题系统_Canvas_v1 1.canvas`
- blob `d1d8b0316f13696e1d84ef7fa250cd4c334728f7`；22节点/26边；类型 text:22；重复ID 0；悬空边 0。
- V4 IDs：`root`、`qpipe001`、`qpipe008`、`qpipe009`、`qasset001`、`qchar001`、`qchar002`、`qchar003`、`qchar004`、`qchar005`、`qpipe003`、`qpipe004`、`qpipe005`、`qpipe006`、`qpipe007`、`qasset002`、`qasset003`、`qscene001`、`qh3001`、`qshot001`、`lifecycle`、`scale`。
- 工单号候选：无（非归属裁决）。

本批成功7/7，160节点/153边；重复ID 0；悬空边 0。
<!-- CANVAS-V4-BATCH-06A-20-END -->


## Canvas V4 节点定位增量｜2026-12-09 R06-A21
<!-- CANVAS-V4-BATCH-06A-21 -->
冻结 Canvas 源树 `4a5c18e3a561cf1fc9ec9c811875b733bae75db1`；本批读取7个唯一blob，成功7/7；原始Canvas只读。工单号仅为文本线索。

### `10-创作/00_AI漫剧_一级选题总Canvas.canvas`
- blob `c7b43fc1ab2c879ff78bb429b4c9895ffef01dcb`；47节点/39边；类型 text:37,file:6,group:4；重复ID 0；悬空边 0。
- V4 IDs：`root`、`tier_top`、`tier_high`、`tier_l2`、`l2_time_envelope`、`l2_brief`、`s3`、`s3_cast`、`s3_plot`、`s3_reuse`、`s3_file`、`s8`、`s8_cast`、`s8_plot`、`s8_reuse`、`s8_file`、`s9`、`s9_cast`、`s9_plot`、`s9_reuse`、`s9_file`、`s6`、`s6_cast`、`s6_plot`、`s6_reuse`、`s6_file`、`s15`、`s15_cast`、`s15_plot`、`s15_reuse`、`s15_file`、`evidence`、`zone_overview`、`zone_vhigh`、`zone_high`、`zone_l2`、`s3_ten`、`s3_dynamic`、`s8_ten`、`s8_dynamic`、`s9_ten`、`s9_dynamic`、`s6_ten`、`s6_dynamic`、`s15_ten`、`s15_dynamic`、`l2_ten_summary`。
- 工单号候选：674-313（非归属裁决）。

### `10-创作/二手书店的时间信封/00_项目总览.canvas`
- blob `092ec5415f63031194dec1111e7e31311cae53de`；205节点/196边；类型 text:195,file:3,group:7；重复ID 0；悬空边 0。
- V4 IDs：`root`、`story`、`movie`、`prod`、`facts`、`characters`、`plot`、`relation313`、`rule`、`film_dearyou`、`film_dearyou_vertical`、`film_dearyou_horizontal`、`film_loveletter`、`film_loveletter_vertical`、`film_loveletter_horizontal`、`film_ilmare`、`film_ilmare_vertical`、`film_ilmare_horizontal`、`transfer`、`assets`、`shotcard`、`deliver`、`todo`、`links`、`film_method_transfer`、`film_method_proof`、`r1_recovered`、`s1s5`、`r2_question`、`story_official_brief`、`leftbank_overview`、`leftbank_reference`、`leftbank_visual`、`leftbank_boundary`、`work-package-20261023`、`l1_parent_canvas`、`characters_ten_dualtrack`、`9e3204b3dbf556a9`、`110ecca7e4c5d7dc`、`3608cd33ef51ceee`、`76a266b0fc3e5b80`、`f51a9fe44bd1ff2d`、`7bad5a76fda8d41f`、`79e70f4ec3501311`、`72cd75e2ea9bbc63`、`886ec4177bd5bb97`、`c3a8e432d20d699a`、`dad7ea3ebb0a7369`、`2f1852fa0438d967`、`82d28895215d7ad7`、`5f45bcdfa9adc8b9`、`a0435b351ee56cef`、`film_dearyou_ten`、`film_dearyou_ten_proof`、`film_timechild`、`film_timechild_vertical`、`film_timechild_horizontal`、`film_timechild_ten`、`film_timechild_transfer`、`d_routes_group`、`d_core`、`d_route1`、`d_route1_char`、`d_route1_pair`、`d_route1_checkpoint`、`d_route2`、`d_route2_letter`、`d_route2_power`、`d_route2_proof`、`d_meet`、`d_beats`、`d_end`、`d10_group`、`d10_root`、`d10_left`、`d10_right`、`d10_case_01`、`d10_case_02`、`d10_case_03`、`d10_case_04`、`d10_case_05`、`d10_case_06`、`d10_case_07`、`d10_case_08`、`d10_case_09`、`d10_case_10`、`d10_evaluate`、`f_music_social_root`、`f_claire_needs`、`f_lucas_needs`、`f_couple_needs`、`f_music_letter`、`f_sources`、`g_second_sources_20261025`、`h_music_story_strong_causality_20261025`、`web_visual_674313`、`i_paris_group`、`i_paris_history_root`、`i_paris_history_early`、`i_paris_history_late`、`i_paris_local_books`、`i_paris_local_housing`、`i_paris_local_music`、`i_paris_local_environment`、`i_paris_causality`、`i_paris_sources`、`j_music_group`、`j_music_root`、`j_music_r1_early`、`j_music_r1_modern`、`j_music_r2_event`、`j_music_r3_social`、`j_music_r3_stories`、`j_music_r4_relations`、`j_music_r4_candidates`、`j_music_sources`、`d_route1_paris_motive`、`k_paris_70s_group`、`k_70s_root`、`k_70s_women`、`k_70s_barbara`、`k_70s_autonomy`、`k_70s_ircam`、`k_70s_halles`、`k_70s_pompidou`、`k_70s_method`、`k_70s_horizontal`、`k_70s_vertical`、`k_70s_sound`、`k_70s_consistency`、`k_70s_sources`、`k_70s_md_file`、`l_user_3eps_group`、`l_user_3eps_root`、`l_user_ep1`、`l_user_ep2`、`l_user_ep3`、`l_user_3eps_notes`、`l_ai_ep1_draft`、`l_ai_ep2_draft`、`l_ai_ep3_draft`、`l_ai_ep_logic`、`l_ep1_production_overview`、`l_ep1_e01`、`l_ep1_e02`、`l_ep1_e03`、`l_ep1_e04`、`l_ep1_e05`、`l_ep1_e06`、`l_ep1_e07`、`l_ep1_e08`、`l_ep1_e09`、`l_ep1_e10`、`l_ep1_e11`、`l_ep1_e12`、`l_ep1_e13`、`l_ep1_e14`、`l_ep2_tree_root`、`l_ep2_tree_a`、`l_ep2_tree_b`、`l_ep2_tree_c`、`l_ep2_tree_2_1`、`l_ep2_tree_2_1a`、`l_ep2_tree_2_2`、`l_ep2_tree_2_2a`、`l_ep2_tree_2_3`、`l_ep2_tree_2_3a`、`l_ep2_tree_2_4`、`l_ep2_tree_2_4a`、`l_ep2_tree_2_5`、`l_ep2_tree_2_5a`、`l_ep2_tree_2_6`、`l_ep2_tree_2_6a`、`l_ep2_tree_review`、`l_envelope_tree_nav`、`m_direction_b_group`、`m_direction_b_root`、`m_direction_b_claire`、`m_direction_b_lucas`、`m_direction_b_letter`、`m_direction_b_story`、`m_direction_b_paired`、`m_direction_b_horizontal`、`m_direction_b_reference`、`m_seed_10_options`、`m_seed_three_selected`、`m_seed_winner_outline`、`m_seed_winner_diagram`、`m_seed_r2_all`、`m_seed_r2_13th_stitch`、`m_seed_r2_audit`、`m_seed_r2_score`、`m_seed_r2_diagram`、`m_rewrite_music_20261028`、`m_rewrite_romance_steps`、`m_rewrite_music_outline`、`m_rewrite_music_diagram`、`m_rewrite_music_score`、`m_music_layer_1`、`m_music_layer_2`、`m_music_layer_3`、`m_music_layer_4`、`m_music_layer_5`、`m_music_layer_6`、`m_life_v05`。
- 工单号候选：674-313、674-3132026（非归属裁决）。

### `10-创作/二手书店的时间信封/信封发散树.canvas`
- blob `e7770656b19893f26547d5df557f6ea8d99ee17c`；119节点/51边；类型 group:9,file:55,text:55；重复ID 0；悬空边 0。
- V4 IDs：`envelope_master`、`envelope_group_1`、`envelope_group_3`、`envelope_group_2`、`6b02969d65554d3a`、`6600cff033d29c05`、`e425b85f7984ccd3`、`ef2f840987b936e8`、`dc49c022c54df7b9`、`8ae32a591becab3e`、`ed825878ed2f058c`、`e8547e24ff2da619`、`f69b78f9d69d8010`、`2f2731d01b75d71e`、`7a85f4450daafde6`、`c789c4169567847b`、`c2261c2f6edd1896`、`1d12d280d477229a`、`e08ab20f1ab0a61a`、`02b7eb8eb92bf708`、`7bac19c394a8bdfa`、`ec9475da6bce2d94`、`60aa027a8ed97abd`、`cb9c9b9d919dd004`、`22ad59ad21413e51`、`3dd8b6067c8c518c`、`envelope_1_1`、`025dbc2dde62c302`、`7eeeb83d9f409b03`、`f8c45da47f73bb25`、`af5c07d22470319d`、`envelope_3_5a`、`2928ea399b324561`、`envelope_2_4`、`1ccdfa29fa9ad2e3`、`0480f77e3e8bbcf8`、`307c1f1f0913b0c7`、`4fcb3b4900dcca01`、`0d9d66d93d75a854`、`envelope_2_2`、`b6f19dea33d5e86d`、`f4b595b9c4f85128`、`envelope_2_0`、`envelope_root`、`0ce1e907e30f42ed`、`envelope_2_3`、`e7aa4ec8d7f5404f`、`fd21196b8dc25ca5`、`a974a5483330a4c5`、`envelope_3_3a`、`e58bcff016ff4730`、`envelope_3_6a`、`envelope_3_5`、`envelope_3_2a`、`envelope_review`、`envelope_3_1a`、`envelope_3_1`、`envelope_3_2`、`envelope_3_4`、`envelope_3_6`、`envelope_3_0`、`envelope_3_4a`、`0a9e63ca10aa9af2`、`envelope_1_3`、`db1a76250ce3c200`、`8b1bb2fae47dc2c8`、`5d11345a250ecaec`、`6ffe148195824ebe`、`envelope_3_7`、`envelope_3_3`、`3d3e18f011fc4c9a`、`5399285e6b8354a6`、`envelope_2_1`、`envelope_1_2`、`428841f64938c297`、`eb8018dd1d1de5fe`、`53112e56bc46770c`、`v_07`、`f68e5b56ca3d4c40`、`v_01`、`v_02`、`v_05`、`v_06`、`v_12`、`v_11`、`v_04`、`b4075d9f33754c67`、`3437ecbd63344b29`、`0bf238f7bf624d2f`、`ep3_v4_cards_group`、`ep3v4_01`、`ep3v4_02`、`ep3v4_03`、`ep3v4_04`、`ep3v4_05`、`ep3_v4_entry`、`five_letters_direction_root`、`fl_group_ep1`、`fl_header_ep1`、`fl_card_EP1_01`、`fl_card_EP1_02_1`、`fl_card_EP1_02_2`、`fl_card_EP1_03`、`fl_note_ep1`、`fl_group_ep2`、`fl_header_ep2`、`fl_card_EP2_01`、`fl_card_EP2_02`、`fl_card_EP2_03`、`fl_card_EP2_04`、`fl_note_ep2`、`fl_group_ep3`、`fl_header_ep3`、`fl_card_EP3_01`、`fl_card_EP3_02`、`fl_card_EP3_03`、`fl_card_EP3_04`、`fl_card_EP3_05`、`fl_note_ep3`。
- 工单号候选：674-319、674-313、674-320、674-321、674-322、674-323（非归属裁决）。

### `10-创作/二手书店的时间信封/导出/TimeEnvelope_B_Music_Canvas.canvas`
- blob `911c93c8fd00481d193825dbaf0a233dbbb5a39c`；27节点/18边；类型 group:6,text:21；重复ID 0；悬空边 0。
- V4 IDs：`g_all`、`root`、`legend`、`g_start`、`s_lucas`、`s_chaos`、`s_claire`、`g_pair1`、`p1_heading`、`p1_claire`、`p1_lucas`、`p1_result`、`g_pair2`、`p2_heading`、`p2_claire`、`p2_marcel`、`p2_lucas`、`p2_result`、`g_ancestry`、`a_gate`、`a_grandma`、`a_evidence`、`a_lucas`、`g_review`、`r_counter`、`r_uncertain`、`r_status`。
- 工单号候选：无（非归属裁决）。

### `10-创作/二手书店的时间信封/当前工作区_首批/90_历史参考/人物十元主题发散树.canvas`
- blob `a4bccecef877f714616df6c24ee932ed6c6dd42d`；34节点/39边；类型 text:34；重复ID 0；悬空边 0。
- V4 IDs：`root`、`rules`、`facts`、`characters`、`claire`、`lucas`、`marcel`、`grandma`、`relations`、`r1`、`r2`、`r3`、`r4`、`themes`、`t1`、`t2`、`t3`、`t4`、`t5`、`t6`、`gate`、`filmhead`、`film_dearyou`、`film_loveletter`、`film_lakehouse`、`film_compare`、`method`、`film1_vertical`、`film1_horizontal`、`film2_vertical`、`film2_horizontal`、`film3_vertical`、`film3_horizontal`、`transfer`。
- 工单号候选：674-313（非归属裁决）。

### `10-创作/创作模板库/本体类故事库/本体类发散树.canvas`
- blob `0a4643c7e1e97ceeb51ee0e6b4467ae684d46db0`；23节点/22边；类型 text:23；重复ID 0；悬空边 0。
- V4 IDs：`root`、`theory`、`rules`、`pool`、`story-01`、`story-02`、`story-03`、`story-04`、`story-05`、`story-06`、`story-07`、`story-08`、`story-09`、`story-10`、`story-11`、`story-12`、`story-13`、`story-14`、`story-15`、`story-16`、`story-17`、`story-18`、`story-19`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/01_发型/X/X_9种发型.canvas`
- blob `478b0f0d440f35a6de0333bb178d05f83c97f018`；43节点/5边；类型 text:29,group:13,file:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group-main`、`x-definition`、`grid-index`、`bang-grid-image`、`why-x-highest`、`group-nine`、`bang-01`、`bang-02`、`bang-03`、`bang-04`、`bang-05`、`bang-06`、`bang-07`、`bang-08`、`bang-09`、`group-extension`、`extension-overview`、`extension-sheng`、`extension-ke`、`extension-bu`、`map-98-title`、`map-group-x`、`map-group-xn`、`map-group-xbz`、`map-group-n`、`map-group-xz`、`map-x`、`map-xn`、`map-xbz`、`map-n`、`map-xz`、`map-group-nz`、`map-group-zx`、`map-group-zn`、`map-group-z`、`map-group-nx`、`map-nz`、`map-zx`、`map-zn`、`map-z`、`map-nx`、`map-98-audit`。
- 工单号候选：无（非归属裁决）。

本批成功7/7，498节点/370边；重复ID 0；悬空边 0。
<!-- CANVAS-V4-BATCH-06A-21-END -->


## Canvas V4 节点定位增量｜2026-12-09 R06-A22
<!-- CANVAS-V4-BATCH-06A-22 -->
冻结 Canvas 源树 `4a5c18e3a561cf1fc9ec9c811875b733bae75db1`；本批读取7/7个唯一blob，展开17条路径；同blob缓存复用，逐路径登记身份。原始Canvas只读。

### `14-角色库/01_发型/ZX/ZX_9种发型.canvas`
- blob `5f55e1b43cdb6ea585e3705ad350647020e138cf`；29节点/9边；类型 text:20,file:9；重复ID 0；悬空边 0。
- V4 IDs：`title`、`ref-01`、`card-01`、`ref-02`、`card-02`、`ref-03`、`card-03`、`ref-04`、`card-04`、`ref-05`、`card-05`、`ref-06`、`card-06`、`ref-07`、`card-07`、`card-08`、`ref-09`、`card-09`、`note`、`ref-08`、`src-01`、`src-02`、`src-03`、`src-04`、`src-05`、`src-06`、`src-07`、`src-08`、`src-09`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/01_发型/刘海98种/00_总索引.canvas`
- blob `548fe07cdf3051a6eb3d97fd324feb898b7677a9`；7节点/6边；类型 text:7；重复ID 0；悬空边 0。
- V4 IDs：`idx_title`、`idx_audit`、`idx_skill`、`idx_base`、`idx_five`、`idx_backup`、`idx_guard`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/刘海98种/00_总索引.canvas`
- blob `548fe07cdf3051a6eb3d97fd324feb898b7677a9`；7节点/6边；类型 text:7；重复ID 0；悬空边 0。
- V4 IDs：`idx_title`、`idx_audit`、`idx_skill`、`idx_base`、`idx_five`、`idx_backup`、`idx_guard`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/01_发型/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/00_总索引.canvas`
- blob `a4b232d6e51867de0469bc54db9618091ca32d16`；7节点/7边；类型 text:7；重复ID 0；悬空边 0。
- V4 IDs：`idx_title`、`idx_audit`、`idx_skill`、`idx_base`、`idx_6_9`、`idx_10_14`、`idx_next`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/00_总索引.canvas`
- blob `a4b232d6e51867de0469bc54db9618091ca32d16`；7节点/7边；类型 text:7；重复ID 0；悬空边 0。
- V4 IDs：`idx_title`、`idx_audit`、`idx_skill`、`idx_base`、`idx_6_9`、`idx_10_14`、`idx_next`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/01_发型/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/01_十元分布统计与映射纠偏.canvas`
- blob `c99bc55be736cfd8a569c2c1713b1bdacb674365`；7节点/6边；类型 text:7；重复ID 0；悬空边 0。
- V4 IDs：`audit_title`、`audit_raw`、`audit_corrected`、`audit_corrections_a`、`audit_corrections_b`、`audit_rules`、`audit_skills`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/01_十元分布统计与映射纠偏.canvas`
- blob `c99bc55be736cfd8a569c2c1713b1bdacb674365`；7节点/6边；类型 text:7；重复ID 0；悬空边 0。
- V4 IDs：`audit_title`、`audit_raw`、`audit_corrected`、`audit_corrections_a`、`audit_corrections_b`、`audit_rules`、`audit_skills`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/01_发型/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/98种流行女性刘海.canvas`
- blob `55e345a19b04c064535e33603d115fb45dbcb6f8`；42节点/35边；类型 text:37,group:5；重复ID 0；悬空边 0。
- V4 IDs：`title00000000001`、`group00000000000001`、`group00000000000002`、`group00000000000003`、`group00000000000004`、`group00000000000005`、`card00000000000001`、`card00000000000002`、`card00000000000003`、`card00000000000004`、`card00000000000005`、`card00000000000006`、`card00000000000007`、`card00000000000008`、`card00000000000009`、`card00000000000010`、`card00000000000011`、`card00000000000012`、`card00000000000013`、`card00000000000014`、`card00000000000015`、`card00000000000016`、`card00000000000017`、`card00000000000018`、`card00000000000019`、`card00000000000020`、`card00000000000021`、`card00000000000022`、`card00000000000023`、`card00000000000024`、`card00000000000025`、`card00000000000026`、`card00000000000027`、`card00000000000028`、`card00000000000029`、`card00000000000030`、`card00000000000031`、`card00000000000032`、`card00000000000033`、`card00000000000034`、`card00000000000035`、`source00000000005`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/98种流行女性刘海.canvas`
- blob `55e345a19b04c064535e33603d115fb45dbcb6f8`；42节点/35边；类型 text:37,group:5；重复ID 0；悬空边 0。
- V4 IDs：`title00000000001`、`group00000000000001`、`group00000000000002`、`group00000000000003`、`group00000000000004`、`group00000000000005`、`card00000000000001`、`card00000000000002`、`card00000000000003`、`card00000000000004`、`card00000000000005`、`card00000000000006`、`card00000000000007`、`card00000000000008`、`card00000000000009`、`card00000000000010`、`card00000000000011`、`card00000000000012`、`card00000000000013`、`card00000000000014`、`card00000000000015`、`card00000000000016`、`card00000000000017`、`card00000000000018`、`card00000000000019`、`card00000000000020`、`card00000000000021`、`card00000000000022`、`card00000000000023`、`card00000000000024`、`card00000000000025`、`card00000000000026`、`card00000000000027`、`card00000000000028`、`card00000000000029`、`card00000000000030`、`card00000000000031`、`card00000000000032`、`card00000000000033`、`card00000000000034`、`card00000000000035`、`source00000000005`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/01_发型/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次06_斜扫刘海_待合并.canvas`
- blob `b5374ece2ab01f7d7bc7650fd750dc13a8952fd1`；9节点/0边；类型 group:1,text:8；重复ID 0；悬空边 0。
- V4 IDs：`g06000000000001`、`c06000000000036`、`c06000000000037`、`c06000000000038`、`c06000000000039`、`c06000000000040`、`c06000000000041`、`c06000000000042`、`s06000000000001`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/01_发型/刘海98种/批次06_斜扫刘海_待合并.canvas`
- blob `b5374ece2ab01f7d7bc7650fd750dc13a8952fd1`；9节点/0边；类型 group:1,text:8；重复ID 0；悬空边 0。
- V4 IDs：`g06000000000001`、`c06000000000036`、`c06000000000037`、`c06000000000038`、`c06000000000039`、`c06000000000040`、`c06000000000041`、`c06000000000042`、`s06000000000001`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次06_斜扫刘海_待合并.canvas`
- blob `b5374ece2ab01f7d7bc7650fd750dc13a8952fd1`；9节点/0边；类型 group:1,text:8；重复ID 0；悬空边 0。
- V4 IDs：`g06000000000001`、`c06000000000036`、`c06000000000037`、`c06000000000038`、`c06000000000039`、`c06000000000040`、`c06000000000041`、`c06000000000042`、`s06000000000001`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/刘海98种/批次06_斜扫刘海_待合并.canvas`
- blob `b5374ece2ab01f7d7bc7650fd750dc13a8952fd1`；9节点/0边；类型 group:1,text:8；重复ID 0；悬空边 0。
- V4 IDs：`g06000000000001`、`c06000000000036`、`c06000000000037`、`c06000000000038`、`c06000000000039`、`c06000000000040`、`c06000000000041`、`c06000000000042`、`s06000000000001`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/01_发型/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次07_中分与长刘海.canvas`
- blob `5049ae50c0752f08c6eb0fccf78a8b5a3e36092f`；9节点/7边；类型 group:1,text:8；重复ID 0；悬空边 0。
- V4 IDs：`g07000000000001`、`c07000000000043`、`c07000000000044`、`c07000000000045`、`c07000000000046`、`c07000000000047`、`c07000000000048`、`c07000000000049`、`s07000000000001`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/01_发型/刘海98种/批次07_中分与长刘海.canvas`
- blob `5049ae50c0752f08c6eb0fccf78a8b5a3e36092f`；9节点/7边；类型 group:1,text:8；重复ID 0；悬空边 0。
- V4 IDs：`g07000000000001`、`c07000000000043`、`c07000000000044`、`c07000000000045`、`c07000000000046`、`c07000000000047`、`c07000000000048`、`c07000000000049`、`s07000000000001`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次07_中分与长刘海.canvas`
- blob `5049ae50c0752f08c6eb0fccf78a8b5a3e36092f`；9节点/7边；类型 group:1,text:8；重复ID 0；悬空边 0。
- V4 IDs：`g07000000000001`、`c07000000000043`、`c07000000000044`、`c07000000000045`、`c07000000000046`、`c07000000000047`、`c07000000000048`、`c07000000000049`、`s07000000000001`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/刘海98种/批次07_中分与长刘海.canvas`
- blob `5049ae50c0752f08c6eb0fccf78a8b5a3e36092f`；9节点/7边；类型 group:1,text:8；重复ID 0；悬空边 0。
- V4 IDs：`g07000000000001`、`c07000000000043`、`c07000000000044`、`c07000000000045`、`c07000000000046`、`c07000000000047`、`c07000000000048`、`c07000000000049`、`s07000000000001`。
- 工单号候选：无（非归属裁决）。

本批7/7唯一blob、17路径、110节点/70边；重复ID 0；悬空边 0。
<!-- CANVAS-V4-BATCH-06A-22-END -->


## Canvas V4 节点定位增量｜2026-12-09 R06-A23
<!-- CANVAS-V4-BATCH-06A-23 -->
冻结 Canvas 源树 `4a5c18e3a561cf1fc9ec9c811875b733bae75db1`；本批读取7/7个唯一blob，展开24条路径；同blob缓存复用，逐路径登记身份。原始Canvas只读。

### `14-角色库/01_发型/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次08_Baby与Micro刘海.canvas`
- blob `44de5a60baf9dc5d2c027d8ab34f43d9a6502f8f`；9节点/7边；类型 group:1,text:8；重复ID 0；悬空边 0。
- V4 IDs：`g08000000000001`、`c0800000000050`、`c0800000000051`、`c0800000000052`、`c0800000000053`、`c0800000000054`、`c0800000000055`、`c0800000000056`、`s08000000000001`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/01_发型/刘海98种/批次08_Baby与Micro刘海.canvas`
- blob `44de5a60baf9dc5d2c027d8ab34f43d9a6502f8f`；9节点/7边；类型 group:1,text:8；重复ID 0；悬空边 0。
- V4 IDs：`g08000000000001`、`c0800000000050`、`c0800000000051`、`c0800000000052`、`c0800000000053`、`c0800000000054`、`c0800000000055`、`c0800000000056`、`s08000000000001`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次08_Baby与Micro刘海.canvas`
- blob `44de5a60baf9dc5d2c027d8ab34f43d9a6502f8f`；9节点/7边；类型 group:1,text:8；重复ID 0；悬空边 0。
- V4 IDs：`g08000000000001`、`c0800000000050`、`c0800000000051`、`c0800000000052`、`c0800000000053`、`c0800000000054`、`c0800000000055`、`c0800000000056`、`s08000000000001`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/刘海98种/批次08_Baby与Micro刘海.canvas`
- blob `44de5a60baf9dc5d2c027d8ab34f43d9a6502f8f`；9节点/7边；类型 group:1,text:8；重复ID 0；悬空边 0。
- V4 IDs：`g08000000000001`、`c0800000000050`、`c0800000000051`、`c0800000000052`、`c0800000000053`、`c0800000000054`、`c0800000000055`、`c0800000000056`、`s08000000000001`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/01_发型/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次09_碎剪与羽化刘海.canvas`
- blob `37067c8110dff53e1ee33e90cf843a7b59de988a`；9节点/7边；类型 group:1,text:8；重复ID 0；悬空边 0。
- V4 IDs：`g09000000000001`、`c0900000000057`、`c0900000000058`、`c0900000000059`、`c0900000000060`、`c0900000000061`、`c0900000000062`、`c0900000000063`、`s09000000000001`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/01_发型/刘海98种/批次09_碎剪与羽化刘海.canvas`
- blob `37067c8110dff53e1ee33e90cf843a7b59de988a`；9节点/7边；类型 group:1,text:8；重复ID 0；悬空边 0。
- V4 IDs：`g09000000000001`、`c0900000000057`、`c0900000000058`、`c0900000000059`、`c0900000000060`、`c0900000000061`、`c0900000000062`、`c0900000000063`、`s09000000000001`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次09_碎剪与羽化刘海.canvas`
- blob `37067c8110dff53e1ee33e90cf843a7b59de988a`；9节点/7边；类型 group:1,text:8；重复ID 0；悬空边 0。
- V4 IDs：`g09000000000001`、`c0900000000057`、`c0900000000058`、`c0900000000059`、`c0900000000060`、`c0900000000061`、`c0900000000062`、`c0900000000063`、`s09000000000001`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/刘海98种/批次09_碎剪与羽化刘海.canvas`
- blob `37067c8110dff53e1ee33e90cf843a7b59de988a`；9节点/7边；类型 group:1,text:8；重复ID 0；悬空边 0。
- V4 IDs：`g09000000000001`、`c0900000000057`、`c0900000000058`、`c0900000000059`、`c0900000000060`、`c0900000000061`、`c0900000000062`、`c0900000000063`、`s09000000000001`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/01_发型/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次10_法式与Birkin刘海.canvas`
- blob `6e2f33ec3d0cb8159ad5ae62113c1b8974a0f83f`；9节点/0边；类型 group:1,text:8；重复ID 0；悬空边 0。
- V4 IDs：`g10`、`c64`、`c65`、`c66`、`c67`、`c68`、`c69`、`c70`、`s10`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/01_发型/刘海98种/批次10_法式与Birkin刘海.canvas`
- blob `6e2f33ec3d0cb8159ad5ae62113c1b8974a0f83f`；9节点/0边；类型 group:1,text:8；重复ID 0；悬空边 0。
- V4 IDs：`g10`、`c64`、`c65`、`c66`、`c67`、`c68`、`c69`、`c70`、`s10`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次10_法式与Birkin刘海.canvas`
- blob `6e2f33ec3d0cb8159ad5ae62113c1b8974a0f83f`；9节点/0边；类型 group:1,text:8；重复ID 0；悬空边 0。
- V4 IDs：`g10`、`c64`、`c65`、`c66`、`c67`、`c68`、`c69`、`c70`、`s10`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/刘海98种/批次10_法式与Birkin刘海.canvas`
- blob `6e2f33ec3d0cb8159ad5ae62113c1b8974a0f83f`；9节点/0边；类型 group:1,text:8；重复ID 0；悬空边 0。
- V4 IDs：`g10`、`c64`、`c65`、`c66`、`c67`、`c68`、`c69`、`c70`、`s10`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/01_发型/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次11_宽版与几何切割刘海.canvas`
- blob `561c99ef3214405af9cd74eae20352eaf1e06f28`；9节点/0边；类型 group:1,text:8；重复ID 0；悬空边 0。
- V4 IDs：`g11`、`c71`、`c72`、`c73`、`c74`、`c75`、`c76`、`c77`、`s11`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/刘海98种/批次11_宽版与几何切割刘海.canvas`
- blob `561c99ef3214405af9cd74eae20352eaf1e06f28`；9节点/0边；类型 group:1,text:8；重复ID 0；悬空边 0。
- V4 IDs：`g11`、`c71`、`c72`、`c73`、`c74`、`c75`、`c76`、`c77`、`s11`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/01_发型/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次12_框脸与长侧束刘海.canvas`
- blob `515bba80a6d42a69b36c7c901bf77b3f0095e1ea`；9节点/0边；类型 group:1,text:8；重复ID 0；悬空边 0。
- V4 IDs：`g12`、`c78`、`c79`、`c80`、`c81`、`c82`、`c83`、`c84`、`s12`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/01_发型/刘海98种/批次12_框脸与长侧束刘海.canvas`
- blob `515bba80a6d42a69b36c7c901bf77b3f0095e1ea`；9节点/0边；类型 group:1,text:8；重复ID 0；悬空边 0。
- V4 IDs：`g12`、`c78`、`c79`、`c80`、`c81`、`c82`、`c83`、`c84`、`s12`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次12_框脸与长侧束刘海.canvas`
- blob `515bba80a6d42a69b36c7c901bf77b3f0095e1ea`；9节点/0边；类型 group:1,text:8；重复ID 0；悬空边 0。
- V4 IDs：`g12`、`c78`、`c79`、`c80`、`c81`、`c82`、`c83`、`c84`、`s12`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/刘海98种/批次12_框脸与长侧束刘海.canvas`
- blob `515bba80a6d42a69b36c7c901bf77b3f0095e1ea`；9节点/0边；类型 group:1,text:8；重复ID 0；悬空边 0。
- V4 IDs：`g12`、`c78`、`c79`、`c80`、`c81`、`c82`、`c83`、`c84`、`s12`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/01_发型/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次13_卷曲与纹理刘海.canvas`
- blob `39185002316e9d8741ce09696f94096acfcc66a6`；9节点/0边；类型 group:1,text:8；重复ID 0；悬空边 0。
- V4 IDs：`g13`、`c85`、`c86`、`c87`、`c88`、`c89`、`c90`、`c91`、`s13`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/01_发型/刘海98种/批次13_卷曲与纹理刘海.canvas`
- blob `39185002316e9d8741ce09696f94096acfcc66a6`；9节点/0边；类型 group:1,text:8；重复ID 0；悬空边 0。
- V4 IDs：`g13`、`c85`、`c86`、`c87`、`c88`、`c89`、`c90`、`c91`、`s13`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次13_卷曲与纹理刘海.canvas`
- blob `39185002316e9d8741ce09696f94096acfcc66a6`；9节点/0边；类型 group:1,text:8；重复ID 0；悬空边 0。
- V4 IDs：`g13`、`c85`、`c86`、`c87`、`c88`、`c89`、`c90`、`c91`、`s13`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/刘海98种/批次13_卷曲与纹理刘海.canvas`
- blob `39185002316e9d8741ce09696f94096acfcc66a6`；9节点/0边；类型 group:1,text:8；重复ID 0；悬空边 0。
- V4 IDs：`g13`、`c85`、`c86`、`c87`、`c88`、`c89`、`c90`、`c91`、`s13`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/01_发型/刘海98种/00_研究建库冻结备份_2026-08-03/文件副本/批次14_复古与造型型刘海.canvas`
- blob `0deac217351fcc9c9ce4abfb58d320d7170eb132`；9节点/7边；类型 group:1,text:8；重复ID 0；悬空边 0。
- V4 IDs：`g14000000000001`、`c1400000000092`、`c1400000000093`、`c1400000000094`、`c1400000000095`、`c1400000000096`、`c1400000000097`、`c1400000000098`、`s14000000000001`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/刘海98种/批次14_复古与造型型刘海.canvas`
- blob `0deac217351fcc9c9ce4abfb58d320d7170eb132`；9节点/7边；类型 group:1,text:8；重复ID 0；悬空边 0。
- V4 IDs：`g14000000000001`、`c1400000000092`、`c1400000000093`、`c1400000000094`、`c1400000000095`、`c1400000000096`、`c1400000000097`、`c1400000000098`、`s14000000000001`。
- 工单号候选：无（非归属裁决）。

本批7/7唯一blob、24路径、63节点/21边；重复ID 0；悬空边 0。
<!-- CANVAS-V4-BATCH-06A-23-END -->


## Canvas V4 节点定位增量｜2026-12-09 R06-A24
<!-- CANVAS-V4-BATCH-06A-24 -->
冻结 Canvas 源树 `4a5c18e3a561cf1fc9ec9c811875b733bae75db1`；本批读取7/7个唯一blob，展开13条路径；同blob缓存复用，逐路径登记身份。原始Canvas只读。

### `14-角色库/01_发型/刘海98种/01_十元分布统计与映射纠偏.canvas`
- blob `6cdfb2bd498c3ab3e7a299b75a9d91cec19ddbff`；7节点/6边；类型 text:7；重复ID 0；悬空边 0。
- V4 IDs：`audit_title`、`audit_raw`、`audit_corrected`、`audit_corrections_a`、`audit_corrections_b`、`audit_rules`、`audit_skills`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/01_发型/刘海98种/02_五行十元重组/00_五行总索引.canvas`
- blob `da721a5c0d7aadf8ce0f5da5e46e36d3063020e3`；7节点/6边；类型 text:7；重复ID 0；悬空边 0。
- V4 IDs：`title`、`wood`、`fire`、`earth`、`metal`、`water`、`rules`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/刘海98种/02_五行十元重组/00_五行总索引.canvas`
- blob `da721a5c0d7aadf8ce0f5da5e46e36d3063020e3`；7节点/6边；类型 text:7；重复ID 0；悬空边 0。
- V4 IDs：`title`、`wood`、`fire`、`earth`、`metal`、`water`、`rules`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/01_发型/刘海98种/02_五行十元重组/01_十元相近相远总图.canvas`
- blob `c300fb734e055e9ae1c0902bc859ecd6b1df8246`；11节点/15边；类型 text:11；重复ID 0；悬空边 0。
- V4 IDs：`title`、`zx`、`z`、`zn`、`nz`、`n`、`nx`、`xn`、`x`、`xz`、`xbz`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/刘海98种/02_五行十元重组/01_十元相近相远总图.canvas`
- blob `c300fb734e055e9ae1c0902bc859ecd6b1df8246`；11节点/15边；类型 text:11；重复ID 0；悬空边 0。
- V4 IDs：`title`、`zx`、`z`、`zn`、`nz`、`n`、`nx`、`xn`、`x`、`xz`、`xbz`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/01_发型/刘海98种/02_五行十元重组/五行库/土/土_n-x并z.canvas`
- blob `812a539940d3f3f3ed592a39308c4363172a0fc7`；36节点/2边；类型 text:34,group:2；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group-阳`、`item-03`、`item-11`、`item-14`、`item-15`、`item-16`、`item-22`、`item-25`、`item-26`、`item-29`、`item-33`、`item-37`、`item-43`、`item-59`、`item-64`、`item-68`、`item-78`、`item-79`、`item-81`、`item-84`、`item-90`、`item-92`、`group-阴`、`item-06`、`item-09`、`item-31`、`item-35`、`item-39`、`item-41`、`item-55`、`item-77`、`item-82`、`item-87`、`item-95`、`item-96`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/刘海98种/02_五行十元重组/五行库/土/土_n-x并z.canvas`
- blob `812a539940d3f3f3ed592a39308c4363172a0fc7`；36节点/2边；类型 text:34,group:2；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group-阳`、`item-03`、`item-11`、`item-14`、`item-15`、`item-16`、`item-22`、`item-25`、`item-26`、`item-29`、`item-33`、`item-37`、`item-43`、`item-59`、`item-64`、`item-68`、`item-78`、`item-79`、`item-81`、`item-84`、`item-90`、`item-92`、`group-阴`、`item-06`、`item-09`、`item-31`、`item-35`、`item-39`、`item-41`、`item-55`、`item-77`、`item-82`、`item-87`、`item-95`、`item-96`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/01_发型/刘海98种/02_五行十元重组/五行库/木/木_zx-nx.canvas`
- blob `89b945c4835484c773ddc20f058050f09e4b0b5a`；22节点/2边；类型 group:2,text:19,file:1；重复ID 0；悬空边 0。
- V4 IDs：`group-阴`、`group-阳`、`item-01`、`item-04`、`item-07`、`item-18`、`item-27`、`item-32`、`item-46`、`item-52`、`item-58`、`title`、`item-67`、`item-21`、`item-36`、`item-63`、`item-69`、`item-80`、`item-83`、`b27daaa22cee617b`、`item-98`、`item-49`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/刘海98种/02_五行十元重组/五行库/木/木_zx-nx.canvas`
- blob `89b945c4835484c773ddc20f058050f09e4b0b5a`；22节点/2边；类型 group:2,text:19,file:1；重复ID 0；悬空边 0。
- V4 IDs：`group-阴`、`group-阳`、`item-01`、`item-04`、`item-07`、`item-18`、`item-27`、`item-32`、`item-46`、`item-52`、`item-58`、`title`、`item-67`、`item-21`、`item-36`、`item-63`、`item-69`、`item-80`、`item-83`、`b27daaa22cee617b`、`item-98`、`item-49`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/01_发型/刘海98种/02_五行十元重组/五行库/水/水_xz-nz.canvas`
- blob `ce622b2398bcc7a5e25919328f276c797bf33109`；35节点/24边；类型 group:4,text:31；重复ID 0；悬空边 0。
- V4 IDs：`group-阳`、`group-阴`、`title`、`item-02`、`item-19`、`item-23`、`item-40`、`item-44`、`item-57`、`item-48`、`item-61`、`item-86`、`item-97`、`supp-xz-group`、`supp-nz-group`、`supp-xz01`、`supp-xz02`、`supp-xz03`、`supp-xz04`、`supp-xz05`、`supp-xz06`、`supp-xz07`、`supp-xz08`、`supp-xz09`、`supp-xz10`、`supp-nz01`、`supp-nz02`、`supp-nz03`、`supp-nz04`、`supp-nz05`、`supp-nz06`、`supp-nz07`、`supp-nz08`、`supp-nz09`、`supp-nz10`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/刘海98种/02_五行十元重组/五行库/水/水_xz-nz.canvas`
- blob `ce622b2398bcc7a5e25919328f276c797bf33109`；35节点/24边；类型 group:4,text:31；重复ID 0；悬空边 0。
- V4 IDs：`group-阳`、`group-阴`、`title`、`item-02`、`item-19`、`item-23`、`item-40`、`item-44`、`item-57`、`item-48`、`item-61`、`item-86`、`item-97`、`supp-xz-group`、`supp-nz-group`、`supp-xz01`、`supp-xz02`、`supp-xz03`、`supp-xz04`、`supp-xz05`、`supp-xz06`、`supp-xz07`、`supp-xz08`、`supp-xz09`、`supp-xz10`、`supp-nz01`、`supp-nz02`、`supp-nz03`、`supp-nz04`、`supp-nz05`、`supp-nz06`、`supp-nz07`、`supp-nz08`、`supp-nz09`、`supp-nz10`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/01_发型/刘海98种/02_五行十元重组/五行库/火/火_zn-x.canvas`
- blob `16e51f59b0da684b131ce26cda9fdc36c0ee1278`；22节点/2边；类型 group:2,text:20；重复ID 0；悬空边 0。
- V4 IDs：`group-阴`、`group-阳`、`item-65`、`item-70`、`item-89`、`item-91`、`item-20`、`item-30`、`title`、`item-85`、`item-54`、`item-60`、`item-71`、`item-72`、`item-73`、`item-42`、`item-53`、`item-74`、`item-75`、`item-93`、`item-51`、`item-12`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/刘海98种/02_五行十元重组/五行库/火/火_zn-x.canvas`
- blob `16e51f59b0da684b131ce26cda9fdc36c0ee1278`；22节点/2边；类型 group:2,text:20；重复ID 0；悬空边 0。
- V4 IDs：`group-阴`、`group-阳`、`item-65`、`item-70`、`item-89`、`item-91`、`item-20`、`item-30`、`title`、`item-85`、`item-54`、`item-60`、`item-71`、`item-72`、`item-73`、`item-42`、`item-53`、`item-74`、`item-75`、`item-93`、`item-51`、`item-12`。
- 工单号候选：无（非归属裁决）。

本批7/7唯一blob、13路径、140节点/57边；重复ID 0；悬空边 0。
<!-- CANVAS-V4-BATCH-06A-24-END -->


## Canvas V4 节点定位增量｜2026-12-09 R06-A25
<!-- CANVAS-V4-BATCH-06A-25 -->
冻结 Canvas 源树 `4a5c18e3a561cf1fc9ec9c811875b733bae75db1`；本批读取7/7个唯一blob，展开11条路径；同blob缓存复用，逐路径登记身份。原始Canvas只读。

### `14-角色库/01_发型/刘海98种/02_五行十元重组/五行库/金/金_xn-z.canvas`
- blob `8f3b84e4fc6c4ff9c41ee01602df6b9d67dd02f7`；21节点/2边；类型 group:2,text:19；重复ID 0；悬空边 0。
- V4 IDs：`group-阳`、`group-阴`、`title`、`item-08`、`item-10`、`item-13`、`item-05`、`item-17`、`item-38`、`item-24`、`item-28`、`item-34`、`item-45`、`item-47`、`item-66`、`item-76`、`item-88`、`item-50`、`item-56`、`item-62`、`item-94`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/刘海98种/02_五行十元重组/五行库/金/金_xn-z.canvas`
- blob `8f3b84e4fc6c4ff9c41ee01602df6b9d67dd02f7`；21节点/2边；类型 group:2,text:19；重复ID 0；悬空边 0。
- V4 IDs：`group-阳`、`group-阴`、`title`、`item-08`、`item-10`、`item-13`、`item-05`、`item-17`、`item-38`、`item-24`、`item-28`、`item-34`、`item-45`、`item-47`、`item-66`、`item-76`、`item-88`、`item-50`、`item-56`、`item-62`、`item-94`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/01_发型/刘海98种/98种流行女性刘海.canvas`
- blob `4ea1e4cd48d304908a59ebdf127be42142884be5`；42节点/35边；类型 text:37,group:5；重复ID 0；悬空边 0。
- V4 IDs：`title00000000001`、`group00000000000001`、`group00000000000002`、`group00000000000003`、`group00000000000004`、`group00000000000005`、`card00000000000001`、`card00000000000002`、`card00000000000003`、`card00000000000004`、`card00000000000005`、`card00000000000006`、`card00000000000007`、`card00000000000008`、`card00000000000009`、`card00000000000010`、`card00000000000011`、`card00000000000012`、`card00000000000013`、`card00000000000014`、`card00000000000015`、`card00000000000016`、`card00000000000017`、`card00000000000018`、`card00000000000019`、`card00000000000020`、`card00000000000021`、`card00000000000022`、`card00000000000023`、`card00000000000024`、`card00000000000025`、`card00000000000026`、`card00000000000027`、`card00000000000028`、`card00000000000029`、`card00000000000030`、`card00000000000031`、`card00000000000032`、`card00000000000033`、`card00000000000034`、`card00000000000035`、`source00000000005`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/刘海98种/98种流行女性刘海.canvas`
- blob `4ea1e4cd48d304908a59ebdf127be42142884be5`；42节点/35边；类型 text:37,group:5；重复ID 0；悬空边 0。
- V4 IDs：`title00000000001`、`group00000000000001`、`group00000000000002`、`group00000000000003`、`group00000000000004`、`group00000000000005`、`card00000000000001`、`card00000000000002`、`card00000000000003`、`card00000000000004`、`card00000000000005`、`card00000000000006`、`card00000000000007`、`card00000000000008`、`card00000000000009`、`card00000000000010`、`card00000000000011`、`card00000000000012`、`card00000000000013`、`card00000000000014`、`card00000000000015`、`card00000000000016`、`card00000000000017`、`card00000000000018`、`card00000000000019`、`card00000000000020`、`card00000000000021`、`card00000000000022`、`card00000000000023`、`card00000000000024`、`card00000000000025`、`card00000000000026`、`card00000000000027`、`card00000000000028`、`card00000000000029`、`card00000000000030`、`card00000000000031`、`card00000000000032`、`card00000000000033`、`card00000000000034`、`card00000000000035`、`source00000000005`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/01_发型/刘海98种/批次11_宽版与几何切割刘海.canvas`
- blob `e405fff80fc734b253ce73d013b4e573c93748db`；9节点/0边；类型 group:1,text:8；重复ID 0；悬空边 0。
- V4 IDs：`g11`、`c71`、`c72`、`c73`、`c74`、`c75`、`c76`、`c77`、`s11`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/01_发型/刘海98种/批次11_宽版与几何切割刘海.canvas`
- blob `e405fff80fc734b253ce73d013b4e573c93748db`；9节点/0边；类型 group:1,text:8；重复ID 0；悬空边 0。
- V4 IDs：`g11`、`c71`、`c72`、`c73`、`c74`、`c75`、`c76`、`c77`、`s11`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/01_发型/刘海98种/批次14_复古与造型型刘海.canvas`
- blob `a37f4e0f9433987c7b676b1c05fe855d61d1d4ff`；9节点/7边；类型 group:1,text:8；重复ID 0；悬空边 0。
- V4 IDs：`g14000000000001`、`c1400000000092`、`c1400000000093`、`c1400000000094`、`c1400000000095`、`c1400000000096`、`c1400000000097`、`c1400000000098`、`s14000000000001`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/01_发型/刘海98种/批次14_复古与造型型刘海.canvas`
- blob `a37f4e0f9433987c7b676b1c05fe855d61d1d4ff`；9节点/7边；类型 group:1,text:8；重复ID 0；悬空边 0。
- V4 IDs：`g14000000000001`、`c1400000000092`、`c1400000000093`、`c1400000000094`、`c1400000000095`、`c1400000000096`、`c1400000000097`、`c1400000000098`、`s14000000000001`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/01_发型/十元发型Canvas/00_五行十元发型特征总览.canvas`
- blob `e7db8165bc37c3b0e92af4ad45d29d65bc981674`；28节点/28边；类型 text:18,group:5,file:5；重复ID 0；悬空边 0。
- V4 IDs：`title`、`method`、`wood-group`、`wood`、`fire-group`、`fire`、`earth-group`、`earth`、`metal-group`、`metal`、`water-group`、`water`、`zx`、`nx`、`zn`、`x`、`n`、`xbz`、`xn`、`z`、`xz`、`nz`、`wood-ref`、`fire-ref`、`earth-ref`、`metal-ref`、`water-ref`、`compare`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/01_发型/十元发型Canvas/01_十元形状与轴变换总览.canvas`
- blob `8c6cb0186644c0dcef8e263fe35d1110618555e6`；24节点/15边；类型 text:14,group:10；重复ID 0；悬空边 0。
- V4 IDs：`title`、`axis`、`g-x`、`x`、`g-zn`、`zn`、`g-n`、`n`、`g-nx`、`nx`、`g-nz`、`nz`、`g-z`、`z`、`g-zx`、`zx`、`g-xz`、`xz`、`g-xn`、`xn`、`g-xbz`、`xbz`、`danger`、`workflow`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/01_发型/十元发型Canvas/X/X_9种发型_图片定义.canvas`
- blob `e5ac145dfe6da88ee3217671b691552aa690aed8`；16节点/0边；类型 text:13,group:2,file:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group-main`、`definition`、`image-grid`、`core-proof`、`group-nine`、`item-01`、`item-02`、`item-03`、`item-04`、`item-05`、`item-06`、`item-07`、`item-08`、`item-09`、`audit`。
- 工单号候选：无（非归属裁决）。

本批7/7唯一blob、11路径、149节点/87边；重复ID 0；悬空边 0。
<!-- CANVAS-V4-BATCH-06A-25-END -->


## Canvas V4 节点定位增量｜2026-12-09 R06-A26
<!-- CANVAS-V4-BATCH-06A-26 -->
冻结 Canvas 源树 `4a5c18e3a561cf1fc9ec9c811875b733bae75db1`；本批读取7/7个唯一blob，展开14条路径；同blob缓存复用，逐路径登记身份。原始Canvas只读。

### `14-角色库/02_服装/现代服装/00_总索引.canvas`
- blob `f55118a6882163cd32273855b1c81f912ae4ff4b`；2节点/0边；类型 text:2；重复ID 0；悬空边 0。
- V4 IDs：`title`、`status`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装/00_总索引.canvas`
- blob `f55118a6882163cd32273855b1c81f912ae4ff4b`；2节点/0边；类型 text:2；重复ID 0；悬空边 0。
- V4 IDs：`title`、`status`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/02_服装/现代服装/批次01_十元现代基础服装.canvas`
- blob `7dc575c4726de432bda1e4007ad7cb8a2d066ea3`；16节点/0边；类型 text:11,group:5；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group-木`、`item-07`、`item-08`、`group-火`、`item-01`、`item-02`、`group-土`、`item-06`、`item-05`、`group-金`、`item-03`、`item-04`、`group-水`、`item-09`、`item-10`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装/批次01_十元现代基础服装.canvas`
- blob `7dc575c4726de432bda1e4007ad7cb8a2d066ea3`；16节点/0边；类型 text:11,group:5；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group-木`、`item-07`、`item-08`、`group-火`、`item-01`、`item-02`、`group-土`、`item-06`、`item-05`、`group-金`、`item-03`、`item-04`、`group-水`、`item-09`、`item-10`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/02_服装/现代服装库/00_现代服装库总索引.canvas`
- blob `480892dc341ef49be073df0348599a5044f3a9db`；37节点/35边；类型 group:3,text:23,file:11；重复ID 0；悬空边 0。
- V4 IDs：`group-core`、`group-five`、`title`、`skill`、`plan`、`architecture`、`template`、`tenyuan`、`changelog`、`migration`、`process`、`progress`、`r1`、`r2`、`r3`、`r4`、`tops`、`bottoms`、`onepiece`、`outerwear`、`uniforms`、`functional`、`home`、`footwear`、`accessories`、`looks`、`categories`、`metrics`、`five`、`wood`、`fire`、`earth`、`metal`、`water`、`legacy-oc`、`legacy-map`、`legacy-note`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装库/00_现代服装库总索引.canvas`
- blob `480892dc341ef49be073df0348599a5044f3a9db`；37节点/35边；类型 group:3,text:23,file:11；重复ID 0；悬空边 0。
- V4 IDs：`group-core`、`group-five`、`title`、`skill`、`plan`、`architecture`、`template`、`tenyuan`、`changelog`、`migration`、`process`、`progress`、`r1`、`r2`、`r3`、`r4`、`tops`、`bottoms`、`onepiece`、`outerwear`、`uniforms`、`functional`、`home`、`footwear`、`accessories`、`looks`、`categories`、`metrics`、`five`、`wood`、`fire`、`earth`、`metal`、`water`、`legacy-oc`、`legacy-map`、`legacy-note`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库.canvas`
- blob `2ef72fdcb90f1679a36559a11c1c187e1665ca81`；5节点/6边；类型 text:2,file:3；重复ID 0；悬空边 0。
- V4 IDs：`title`、`readme`、`json`、`generator`、`rule`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装库/06_现代名牌服装真实图片URL库.canvas`
- blob `2ef72fdcb90f1679a36559a11c1c187e1665ca81`；5节点/6边；类型 text:2,file:3；重复ID 0；悬空边 0。
- V4 IDs：`title`、`readme`、`json`、`generator`、`rule`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/00_真实图片总索引.canvas`
- blob `36a0b7fb866fcc87b365ae15e97d7a1741780b4f`；18节点/17边；类型 text:1,file:17；重复ID 0；悬空边 0。
- V4 IDs：`title`、`file-1`、`file-2`、`file-3`、`file-4`、`file-5`、`file-6`、`file-7`、`file-8`、`file-9`、`file-10`、`file-11`、`file-12`、`file-13`、`file-14`、`file-15`、`file-16`、`file-17`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/00_真实图片总索引.canvas`
- blob `36a0b7fb866fcc87b365ae15e97d7a1741780b4f`；18节点/17边；类型 text:1,file:17；重复ID 0；悬空边 0。
- V4 IDs：`title`、`file-1`、`file-2`、`file-3`、`file-4`、`file-5`、`file-6`、`file-7`、`file-8`、`file-9`、`file-10`、`file-11`、`file-12`、`file-13`、`file-14`、`file-15`、`file-16`、`file-17`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/01_Chanel_Spring_2026_Ready-to-Wear.canvas`
- blob `dfc7339b2bb39cc2a18d11009545019d0070c1be`；80节点/1边；类型 text:79,group:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group`、`card-0001`、`card-0002`、`card-0003`、`card-0004`、`card-0005`、`card-0006`、`card-0007`、`card-0008`、`card-0009`、`card-0010`、`card-0011`、`card-0012`、`card-0013`、`card-0014`、`card-0015`、`card-0016`、`card-0017`、`card-0018`、`card-0019`、`card-0020`、`card-0021`、`card-0022`、`card-0023`、`card-0024`、`card-0025`、`card-0026`、`card-0027`、`card-0028`、`card-0029`、`card-0030`、`card-0031`、`card-0032`、`card-0033`、`card-0034`、`card-0035`、`card-0036`、`card-0037`、`card-0038`、`card-0039`、`card-0040`、`card-0041`、`card-0042`、`card-0043`、`card-0044`、`card-0045`、`card-0046`、`card-0047`、`card-0048`、`card-0049`、`card-0050`、`card-0051`、`card-0052`、`card-0053`、`card-0054`、`card-0055`、`card-0056`、`card-0057`、`card-0058`、`card-0059`、`card-0060`、`card-0061`、`card-0062`、`card-0063`、`card-0064`、`card-0065`、`card-0066`、`card-0067`、`card-0068`、`card-0069`、`card-0070`、`card-0071`、`card-0072`、`card-0073`、`card-0074`、`card-0075`、`card-0076`、`card-0077`、`card-0078`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/01_Chanel_Spring_2026_Ready-to-Wear.canvas`
- blob `dfc7339b2bb39cc2a18d11009545019d0070c1be`；80节点/1边；类型 text:79,group:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group`、`card-0001`、`card-0002`、`card-0003`、`card-0004`、`card-0005`、`card-0006`、`card-0007`、`card-0008`、`card-0009`、`card-0010`、`card-0011`、`card-0012`、`card-0013`、`card-0014`、`card-0015`、`card-0016`、`card-0017`、`card-0018`、`card-0019`、`card-0020`、`card-0021`、`card-0022`、`card-0023`、`card-0024`、`card-0025`、`card-0026`、`card-0027`、`card-0028`、`card-0029`、`card-0030`、`card-0031`、`card-0032`、`card-0033`、`card-0034`、`card-0035`、`card-0036`、`card-0037`、`card-0038`、`card-0039`、`card-0040`、`card-0041`、`card-0042`、`card-0043`、`card-0044`、`card-0045`、`card-0046`、`card-0047`、`card-0048`、`card-0049`、`card-0050`、`card-0051`、`card-0052`、`card-0053`、`card-0054`、`card-0055`、`card-0056`、`card-0057`、`card-0058`、`card-0059`、`card-0060`、`card-0061`、`card-0062`、`card-0063`、`card-0064`、`card-0065`、`card-0066`、`card-0067`、`card-0068`、`card-0069`、`card-0070`、`card-0071`、`card-0072`、`card-0073`、`card-0074`、`card-0075`、`card-0076`、`card-0077`、`card-0078`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/02_Prada_Spring_2026_Ready-to-Wear.canvas`
- blob `59a5cd3e5b968ea57b8ecce6c7764e331a0ddf5b`；56节点/1边；类型 text:55,group:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group`、`card-0079`、`card-0080`、`card-0081`、`card-0082`、`card-0083`、`card-0084`、`card-0085`、`card-0086`、`card-0087`、`card-0088`、`card-0089`、`card-0090`、`card-0091`、`card-0092`、`card-0093`、`card-0094`、`card-0095`、`card-0096`、`card-0097`、`card-0098`、`card-0099`、`card-0100`、`card-0101`、`card-0102`、`card-0103`、`card-0104`、`card-0105`、`card-0106`、`card-0107`、`card-0108`、`card-0109`、`card-0110`、`card-0111`、`card-0112`、`card-0113`、`card-0114`、`card-0115`、`card-0116`、`card-0117`、`card-0118`、`card-0119`、`card-0120`、`card-0121`、`card-0122`、`card-0123`、`card-0124`、`card-0125`、`card-0126`、`card-0127`、`card-0128`、`card-0129`、`card-0130`、`card-0131`、`card-0132`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/02_Prada_Spring_2026_Ready-to-Wear.canvas`
- blob `59a5cd3e5b968ea57b8ecce6c7764e331a0ddf5b`；56节点/1边；类型 text:55,group:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group`、`card-0079`、`card-0080`、`card-0081`、`card-0082`、`card-0083`、`card-0084`、`card-0085`、`card-0086`、`card-0087`、`card-0088`、`card-0089`、`card-0090`、`card-0091`、`card-0092`、`card-0093`、`card-0094`、`card-0095`、`card-0096`、`card-0097`、`card-0098`、`card-0099`、`card-0100`、`card-0101`、`card-0102`、`card-0103`、`card-0104`、`card-0105`、`card-0106`、`card-0107`、`card-0108`、`card-0109`、`card-0110`、`card-0111`、`card-0112`、`card-0113`、`card-0114`、`card-0115`、`card-0116`、`card-0117`、`card-0118`、`card-0119`、`card-0120`、`card-0121`、`card-0122`、`card-0123`、`card-0124`、`card-0125`、`card-0126`、`card-0127`、`card-0128`、`card-0129`、`card-0130`、`card-0131`、`card-0132`。
- 工单号候选：无（非归属裁决）。

本批7/7唯一blob、14路径、214节点/60边；重复ID 0；悬空边 0。
<!-- CANVAS-V4-BATCH-06A-26-END -->


## Canvas V4 节点定位增量｜2026-12-09 R06-A27
<!-- CANVAS-V4-BATCH-06A-27 -->
冻结 Canvas 源树 `4a5c18e3a561cf1fc9ec9c811875b733bae75db1`；本批读取7/7个唯一blob，展开14条路径；同blob缓存复用，逐路径登记身份。原始Canvas只读。

### `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/03_Prada_Fall_2026_Ready-to-Wear.canvas`
- blob `1678bb1cc085987bc13d47ced0b4b3500f7be663`；63节点/1边；类型 text:62,group:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group`、`card-0133`、`card-0134`、`card-0135`、`card-0136`、`card-0137`、`card-0138`、`card-0139`、`card-0140`、`card-0141`、`card-0142`、`card-0143`、`card-0144`、`card-0145`、`card-0146`、`card-0147`、`card-0148`、`card-0149`、`card-0150`、`card-0151`、`card-0152`、`card-0153`、`card-0154`、`card-0155`、`card-0156`、`card-0157`、`card-0158`、`card-0159`、`card-0160`、`card-0161`、`card-0162`、`card-0163`、`card-0164`、`card-0165`、`card-0166`、`card-0167`、`card-0168`、`card-0169`、`card-0170`、`card-0171`、`card-0172`、`card-0173`、`card-0174`、`card-0175`、`card-0176`、`card-0177`、`card-0178`、`card-0179`、`card-0180`、`card-0181`、`card-0182`、`card-0183`、`card-0184`、`card-0185`、`card-0186`、`card-0187`、`card-0188`、`card-0189`、`card-0190`、`card-0191`、`card-0192`、`card-0193`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/03_Prada_Fall_2026_Ready-to-Wear.canvas`
- blob `1678bb1cc085987bc13d47ced0b4b3500f7be663`；63节点/1边；类型 text:62,group:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group`、`card-0133`、`card-0134`、`card-0135`、`card-0136`、`card-0137`、`card-0138`、`card-0139`、`card-0140`、`card-0141`、`card-0142`、`card-0143`、`card-0144`、`card-0145`、`card-0146`、`card-0147`、`card-0148`、`card-0149`、`card-0150`、`card-0151`、`card-0152`、`card-0153`、`card-0154`、`card-0155`、`card-0156`、`card-0157`、`card-0158`、`card-0159`、`card-0160`、`card-0161`、`card-0162`、`card-0163`、`card-0164`、`card-0165`、`card-0166`、`card-0167`、`card-0168`、`card-0169`、`card-0170`、`card-0171`、`card-0172`、`card-0173`、`card-0174`、`card-0175`、`card-0176`、`card-0177`、`card-0178`、`card-0179`、`card-0180`、`card-0181`、`card-0182`、`card-0183`、`card-0184`、`card-0185`、`card-0186`、`card-0187`、`card-0188`、`card-0189`、`card-0190`、`card-0191`、`card-0192`、`card-0193`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/04_Miu_Miu_Spring_2026_Ready-to-Wear.canvas`
- blob `d249baf0221d69037e4f47fe341eb14dc98b6290`；67节点/1边；类型 text:66,group:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group`、`card-0194`、`card-0195`、`card-0196`、`card-0197`、`card-0198`、`card-0199`、`card-0200`、`card-0201`、`card-0202`、`card-0203`、`card-0204`、`card-0205`、`card-0206`、`card-0207`、`card-0208`、`card-0209`、`card-0210`、`card-0211`、`card-0212`、`card-0213`、`card-0214`、`card-0215`、`card-0216`、`card-0217`、`card-0218`、`card-0219`、`card-0220`、`card-0221`、`card-0222`、`card-0223`、`card-0224`、`card-0225`、`card-0226`、`card-0227`、`card-0228`、`card-0229`、`card-0230`、`card-0231`、`card-0232`、`card-0233`、`card-0234`、`card-0235`、`card-0236`、`card-0237`、`card-0238`、`card-0239`、`card-0240`、`card-0241`、`card-0242`、`card-0243`、`card-0244`、`card-0245`、`card-0246`、`card-0247`、`card-0248`、`card-0249`、`card-0250`、`card-0251`、`card-0252`、`card-0253`、`card-0254`、`card-0255`、`card-0256`、`card-0257`、`card-0258`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/04_Miu_Miu_Spring_2026_Ready-to-Wear.canvas`
- blob `d249baf0221d69037e4f47fe341eb14dc98b6290`；67节点/1边；类型 text:66,group:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group`、`card-0194`、`card-0195`、`card-0196`、`card-0197`、`card-0198`、`card-0199`、`card-0200`、`card-0201`、`card-0202`、`card-0203`、`card-0204`、`card-0205`、`card-0206`、`card-0207`、`card-0208`、`card-0209`、`card-0210`、`card-0211`、`card-0212`、`card-0213`、`card-0214`、`card-0215`、`card-0216`、`card-0217`、`card-0218`、`card-0219`、`card-0220`、`card-0221`、`card-0222`、`card-0223`、`card-0224`、`card-0225`、`card-0226`、`card-0227`、`card-0228`、`card-0229`、`card-0230`、`card-0231`、`card-0232`、`card-0233`、`card-0234`、`card-0235`、`card-0236`、`card-0237`、`card-0238`、`card-0239`、`card-0240`、`card-0241`、`card-0242`、`card-0243`、`card-0244`、`card-0245`、`card-0246`、`card-0247`、`card-0248`、`card-0249`、`card-0250`、`card-0251`、`card-0252`、`card-0253`、`card-0254`、`card-0255`、`card-0256`、`card-0257`、`card-0258`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/05_Loewe_Spring_2026_Ready-to-Wear.canvas`
- blob `3120355ed88b31f806375c6895ac9e9adc2e2c26`；57节点/1边；类型 text:56,group:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group`、`card-0259`、`card-0260`、`card-0261`、`card-0262`、`card-0263`、`card-0264`、`card-0265`、`card-0266`、`card-0267`、`card-0268`、`card-0269`、`card-0270`、`card-0271`、`card-0272`、`card-0273`、`card-0274`、`card-0275`、`card-0276`、`card-0277`、`card-0278`、`card-0279`、`card-0280`、`card-0281`、`card-0282`、`card-0283`、`card-0284`、`card-0285`、`card-0286`、`card-0287`、`card-0288`、`card-0289`、`card-0290`、`card-0291`、`card-0292`、`card-0293`、`card-0294`、`card-0295`、`card-0296`、`card-0297`、`card-0298`、`card-0299`、`card-0300`、`card-0301`、`card-0302`、`card-0303`、`card-0304`、`card-0305`、`card-0306`、`card-0307`、`card-0308`、`card-0309`、`card-0310`、`card-0311`、`card-0312`、`card-0313`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/05_Loewe_Spring_2026_Ready-to-Wear.canvas`
- blob `3120355ed88b31f806375c6895ac9e9adc2e2c26`；57节点/1边；类型 text:56,group:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group`、`card-0259`、`card-0260`、`card-0261`、`card-0262`、`card-0263`、`card-0264`、`card-0265`、`card-0266`、`card-0267`、`card-0268`、`card-0269`、`card-0270`、`card-0271`、`card-0272`、`card-0273`、`card-0274`、`card-0275`、`card-0276`、`card-0277`、`card-0278`、`card-0279`、`card-0280`、`card-0281`、`card-0282`、`card-0283`、`card-0284`、`card-0285`、`card-0286`、`card-0287`、`card-0288`、`card-0289`、`card-0290`、`card-0291`、`card-0292`、`card-0293`、`card-0294`、`card-0295`、`card-0296`、`card-0297`、`card-0298`、`card-0299`、`card-0300`、`card-0301`、`card-0302`、`card-0303`、`card-0304`、`card-0305`、`card-0306`、`card-0307`、`card-0308`、`card-0309`、`card-0310`、`card-0311`、`card-0312`、`card-0313`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/06_Loewe_Fall_2026_Ready-to-Wear.canvas`
- blob `ba418108ba61a26dae8fc02f7e3393dbb592011c`；68节点/1边；类型 text:67,group:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group`、`card-0314`、`card-0315`、`card-0316`、`card-0317`、`card-0318`、`card-0319`、`card-0320`、`card-0321`、`card-0322`、`card-0323`、`card-0324`、`card-0325`、`card-0326`、`card-0327`、`card-0328`、`card-0329`、`card-0330`、`card-0331`、`card-0332`、`card-0333`、`card-0334`、`card-0335`、`card-0336`、`card-0337`、`card-0338`、`card-0339`、`card-0340`、`card-0341`、`card-0342`、`card-0343`、`card-0344`、`card-0345`、`card-0346`、`card-0347`、`card-0348`、`card-0349`、`card-0350`、`card-0351`、`card-0352`、`card-0353`、`card-0354`、`card-0355`、`card-0356`、`card-0357`、`card-0358`、`card-0359`、`card-0360`、`card-0361`、`card-0362`、`card-0363`、`card-0364`、`card-0365`、`card-0366`、`card-0367`、`card-0368`、`card-0369`、`card-0370`、`card-0371`、`card-0372`、`card-0373`、`card-0374`、`card-0375`、`card-0376`、`card-0377`、`card-0378`、`card-0379`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/06_Loewe_Fall_2026_Ready-to-Wear.canvas`
- blob `ba418108ba61a26dae8fc02f7e3393dbb592011c`；68节点/1边；类型 text:67,group:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group`、`card-0314`、`card-0315`、`card-0316`、`card-0317`、`card-0318`、`card-0319`、`card-0320`、`card-0321`、`card-0322`、`card-0323`、`card-0324`、`card-0325`、`card-0326`、`card-0327`、`card-0328`、`card-0329`、`card-0330`、`card-0331`、`card-0332`、`card-0333`、`card-0334`、`card-0335`、`card-0336`、`card-0337`、`card-0338`、`card-0339`、`card-0340`、`card-0341`、`card-0342`、`card-0343`、`card-0344`、`card-0345`、`card-0346`、`card-0347`、`card-0348`、`card-0349`、`card-0350`、`card-0351`、`card-0352`、`card-0353`、`card-0354`、`card-0355`、`card-0356`、`card-0357`、`card-0358`、`card-0359`、`card-0360`、`card-0361`、`card-0362`、`card-0363`、`card-0364`、`card-0365`、`card-0366`、`card-0367`、`card-0368`、`card-0369`、`card-0370`、`card-0371`、`card-0372`、`card-0373`、`card-0374`、`card-0375`、`card-0376`、`card-0377`、`card-0378`、`card-0379`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/07_Saint_Laurent_Spring_2026_Ready-to-Wear.canvas`
- blob `929a9217248dbc1314a10039c6e80f323214c1aa`；52节点/1边；类型 text:51,group:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group`、`card-0380`、`card-0381`、`card-0382`、`card-0383`、`card-0384`、`card-0385`、`card-0386`、`card-0387`、`card-0388`、`card-0389`、`card-0390`、`card-0391`、`card-0392`、`card-0393`、`card-0394`、`card-0395`、`card-0396`、`card-0397`、`card-0398`、`card-0399`、`card-0400`、`card-0401`、`card-0402`、`card-0403`、`card-0404`、`card-0405`、`card-0406`、`card-0407`、`card-0408`、`card-0409`、`card-0410`、`card-0411`、`card-0412`、`card-0413`、`card-0414`、`card-0415`、`card-0416`、`card-0417`、`card-0418`、`card-0419`、`card-0420`、`card-0421`、`card-0422`、`card-0423`、`card-0424`、`card-0425`、`card-0426`、`card-0427`、`card-0428`、`card-0429`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/07_Saint_Laurent_Spring_2026_Ready-to-Wear.canvas`
- blob `929a9217248dbc1314a10039c6e80f323214c1aa`；52节点/1边；类型 text:51,group:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group`、`card-0380`、`card-0381`、`card-0382`、`card-0383`、`card-0384`、`card-0385`、`card-0386`、`card-0387`、`card-0388`、`card-0389`、`card-0390`、`card-0391`、`card-0392`、`card-0393`、`card-0394`、`card-0395`、`card-0396`、`card-0397`、`card-0398`、`card-0399`、`card-0400`、`card-0401`、`card-0402`、`card-0403`、`card-0404`、`card-0405`、`card-0406`、`card-0407`、`card-0408`、`card-0409`、`card-0410`、`card-0411`、`card-0412`、`card-0413`、`card-0414`、`card-0415`、`card-0416`、`card-0417`、`card-0418`、`card-0419`、`card-0420`、`card-0421`、`card-0422`、`card-0423`、`card-0424`、`card-0425`、`card-0426`、`card-0427`、`card-0428`、`card-0429`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/08_Saint_Laurent_Fall_2026_Ready-to-Wear.canvas`
- blob `8edb455869064d376cf78fb9f365962d2fef8782`；51节点/1边；类型 text:50,group:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group`、`card-0430`、`card-0431`、`card-0432`、`card-0433`、`card-0434`、`card-0435`、`card-0436`、`card-0437`、`card-0438`、`card-0439`、`card-0440`、`card-0441`、`card-0442`、`card-0443`、`card-0444`、`card-0445`、`card-0446`、`card-0447`、`card-0448`、`card-0449`、`card-0450`、`card-0451`、`card-0452`、`card-0453`、`card-0454`、`card-0455`、`card-0456`、`card-0457`、`card-0458`、`card-0459`、`card-0460`、`card-0461`、`card-0462`、`card-0463`、`card-0464`、`card-0465`、`card-0466`、`card-0467`、`card-0468`、`card-0469`、`card-0470`、`card-0471`、`card-0472`、`card-0473`、`card-0474`、`card-0475`、`card-0476`、`card-0477`、`card-0478`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/08_Saint_Laurent_Fall_2026_Ready-to-Wear.canvas`
- blob `8edb455869064d376cf78fb9f365962d2fef8782`；51节点/1边；类型 text:50,group:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group`、`card-0430`、`card-0431`、`card-0432`、`card-0433`、`card-0434`、`card-0435`、`card-0436`、`card-0437`、`card-0438`、`card-0439`、`card-0440`、`card-0441`、`card-0442`、`card-0443`、`card-0444`、`card-0445`、`card-0446`、`card-0447`、`card-0448`、`card-0449`、`card-0450`、`card-0451`、`card-0452`、`card-0453`、`card-0454`、`card-0455`、`card-0456`、`card-0457`、`card-0458`、`card-0459`、`card-0460`、`card-0461`、`card-0462`、`card-0463`、`card-0464`、`card-0465`、`card-0466`、`card-0467`、`card-0468`、`card-0469`、`card-0470`、`card-0471`、`card-0472`、`card-0473`、`card-0474`、`card-0475`、`card-0476`、`card-0477`、`card-0478`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/09_Balenciaga_Spring_2026_Ready-to-Wear.canvas`
- blob `c9638e09a63c179790e88b47645f0b2b9955a138`；56节点/1边；类型 text:55,group:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group`、`card-0479`、`card-0480`、`card-0481`、`card-0482`、`card-0483`、`card-0484`、`card-0485`、`card-0486`、`card-0487`、`card-0488`、`card-0489`、`card-0490`、`card-0491`、`card-0492`、`card-0493`、`card-0494`、`card-0495`、`card-0496`、`card-0497`、`card-0498`、`card-0499`、`card-0500`、`card-0501`、`card-0502`、`card-0503`、`card-0504`、`card-0505`、`card-0506`、`card-0507`、`card-0508`、`card-0509`、`card-0510`、`card-0511`、`card-0512`、`card-0513`、`card-0514`、`card-0515`、`card-0516`、`card-0517`、`card-0518`、`card-0519`、`card-0520`、`card-0521`、`card-0522`、`card-0523`、`card-0524`、`card-0525`、`card-0526`、`card-0527`、`card-0528`、`card-0529`、`card-0530`、`card-0531`、`card-0532`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/09_Balenciaga_Spring_2026_Ready-to-Wear.canvas`
- blob `c9638e09a63c179790e88b47645f0b2b9955a138`；56节点/1边；类型 text:55,group:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group`、`card-0479`、`card-0480`、`card-0481`、`card-0482`、`card-0483`、`card-0484`、`card-0485`、`card-0486`、`card-0487`、`card-0488`、`card-0489`、`card-0490`、`card-0491`、`card-0492`、`card-0493`、`card-0494`、`card-0495`、`card-0496`、`card-0497`、`card-0498`、`card-0499`、`card-0500`、`card-0501`、`card-0502`、`card-0503`、`card-0504`、`card-0505`、`card-0506`、`card-0507`、`card-0508`、`card-0509`、`card-0510`、`card-0511`、`card-0512`、`card-0513`、`card-0514`、`card-0515`、`card-0516`、`card-0517`、`card-0518`、`card-0519`、`card-0520`、`card-0521`、`card-0522`、`card-0523`、`card-0524`、`card-0525`、`card-0526`、`card-0527`、`card-0528`、`card-0529`、`card-0530`、`card-0531`、`card-0532`。
- 工单号候选：无（非归属裁决）。

本批7/7唯一blob、14路径、414节点/7边；重复ID 0；悬空边 0。
<!-- CANVAS-V4-BATCH-06A-27-END -->


## Canvas V4 节点定位增量｜2026-12-09 R06-A28
<!-- CANVAS-V4-BATCH-06A-28 -->
冻结 Canvas 源树 `4a5c18e3a561cf1fc9ec9c811875b733bae75db1`；本批读取7/7个唯一blob，展开14条路径；同blob缓存复用，逐路径登记身份。原始Canvas只读。

### `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/10_Versace_Spring_2026_Ready-to-Wear.canvas`
- blob `eb628cad33f46e41a5e88a08edf7bad2da990ee4`；77节点/1边；类型 text:76,group:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group`、`card-0533`、`card-0534`、`card-0535`、`card-0536`、`card-0537`、`card-0538`、`card-0539`、`card-0540`、`card-0541`、`card-0542`、`card-0543`、`card-0544`、`card-0545`、`card-0546`、`card-0547`、`card-0548`、`card-0549`、`card-0550`、`card-0551`、`card-0552`、`card-0553`、`card-0554`、`card-0555`、`card-0556`、`card-0557`、`card-0558`、`card-0559`、`card-0560`、`card-0561`、`card-0562`、`card-0563`、`card-0564`、`card-0565`、`card-0566`、`card-0567`、`card-0568`、`card-0569`、`card-0570`、`card-0571`、`card-0572`、`card-0573`、`card-0574`、`card-0575`、`card-0576`、`card-0577`、`card-0578`、`card-0579`、`card-0580`、`card-0581`、`card-0582`、`card-0583`、`card-0584`、`card-0585`、`card-0586`、`card-0587`、`card-0588`、`card-0589`、`card-0590`、`card-0591`、`card-0592`、`card-0593`、`card-0594`、`card-0595`、`card-0596`、`card-0597`、`card-0598`、`card-0599`、`card-0600`、`card-0601`、`card-0602`、`card-0603`、`card-0604`、`card-0605`、`card-0606`、`card-0607`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/10_Versace_Spring_2026_Ready-to-Wear.canvas`
- blob `eb628cad33f46e41a5e88a08edf7bad2da990ee4`；77节点/1边；类型 text:76,group:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group`、`card-0533`、`card-0534`、`card-0535`、`card-0536`、`card-0537`、`card-0538`、`card-0539`、`card-0540`、`card-0541`、`card-0542`、`card-0543`、`card-0544`、`card-0545`、`card-0546`、`card-0547`、`card-0548`、`card-0549`、`card-0550`、`card-0551`、`card-0552`、`card-0553`、`card-0554`、`card-0555`、`card-0556`、`card-0557`、`card-0558`、`card-0559`、`card-0560`、`card-0561`、`card-0562`、`card-0563`、`card-0564`、`card-0565`、`card-0566`、`card-0567`、`card-0568`、`card-0569`、`card-0570`、`card-0571`、`card-0572`、`card-0573`、`card-0574`、`card-0575`、`card-0576`、`card-0577`、`card-0578`、`card-0579`、`card-0580`、`card-0581`、`card-0582`、`card-0583`、`card-0584`、`card-0585`、`card-0586`、`card-0587`、`card-0588`、`card-0589`、`card-0590`、`card-0591`、`card-0592`、`card-0593`、`card-0594`、`card-0595`、`card-0596`、`card-0597`、`card-0598`、`card-0599`、`card-0600`、`card-0601`、`card-0602`、`card-0603`、`card-0604`、`card-0605`、`card-0606`、`card-0607`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/11_Gucci_Spring_2026_Ready-to-Wear.canvas`
- blob `ed1635f0b5a84dc053c26e254510fbd6e6cc932d`；40节点/1边；类型 text:39,group:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group`、`card-0608`、`card-0609`、`card-0610`、`card-0611`、`card-0612`、`card-0613`、`card-0614`、`card-0615`、`card-0616`、`card-0617`、`card-0618`、`card-0619`、`card-0620`、`card-0621`、`card-0622`、`card-0623`、`card-0624`、`card-0625`、`card-0626`、`card-0627`、`card-0628`、`card-0629`、`card-0630`、`card-0631`、`card-0632`、`card-0633`、`card-0634`、`card-0635`、`card-0636`、`card-0637`、`card-0638`、`card-0639`、`card-0640`、`card-0641`、`card-0642`、`card-0643`、`card-0644`、`card-0645`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/11_Gucci_Spring_2026_Ready-to-Wear.canvas`
- blob `ed1635f0b5a84dc053c26e254510fbd6e6cc932d`；40节点/1边；类型 text:39,group:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group`、`card-0608`、`card-0609`、`card-0610`、`card-0611`、`card-0612`、`card-0613`、`card-0614`、`card-0615`、`card-0616`、`card-0617`、`card-0618`、`card-0619`、`card-0620`、`card-0621`、`card-0622`、`card-0623`、`card-0624`、`card-0625`、`card-0626`、`card-0627`、`card-0628`、`card-0629`、`card-0630`、`card-0631`、`card-0632`、`card-0633`、`card-0634`、`card-0635`、`card-0636`、`card-0637`、`card-0638`、`card-0639`、`card-0640`、`card-0641`、`card-0642`、`card-0643`、`card-0644`、`card-0645`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/12_Victoria_Beckham_Spring_2026_Ready-to-Wear.canvas`
- blob `0b41ebe9c5850f5c77a43b870e027d32a826e0d2`；42节点/1边；类型 text:41,group:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group`、`card-0646`、`card-0647`、`card-0648`、`card-0649`、`card-0650`、`card-0651`、`card-0652`、`card-0653`、`card-0654`、`card-0655`、`card-0656`、`card-0657`、`card-0658`、`card-0659`、`card-0660`、`card-0661`、`card-0662`、`card-0663`、`card-0664`、`card-0665`、`card-0666`、`card-0667`、`card-0668`、`card-0669`、`card-0670`、`card-0671`、`card-0672`、`card-0673`、`card-0674`、`card-0675`、`card-0676`、`card-0677`、`card-0678`、`card-0679`、`card-0680`、`card-0681`、`card-0682`、`card-0683`、`card-0684`、`card-0685`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/12_Victoria_Beckham_Spring_2026_Ready-to-Wear.canvas`
- blob `0b41ebe9c5850f5c77a43b870e027d32a826e0d2`；42节点/1边；类型 text:41,group:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group`、`card-0646`、`card-0647`、`card-0648`、`card-0649`、`card-0650`、`card-0651`、`card-0652`、`card-0653`、`card-0654`、`card-0655`、`card-0656`、`card-0657`、`card-0658`、`card-0659`、`card-0660`、`card-0661`、`card-0662`、`card-0663`、`card-0664`、`card-0665`、`card-0666`、`card-0667`、`card-0668`、`card-0669`、`card-0670`、`card-0671`、`card-0672`、`card-0673`、`card-0674`、`card-0675`、`card-0676`、`card-0677`、`card-0678`、`card-0679`、`card-0680`、`card-0681`、`card-0682`、`card-0683`、`card-0684`、`card-0685`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/13_Emilio_Pucci_Spring_2026_Ready-to-Wear.canvas`
- blob `2fa0f802ef448bb360878ccb6567f6914599c16e`；51节点/1边；类型 text:50,group:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group`、`card-0686`、`card-0687`、`card-0688`、`card-0689`、`card-0690`、`card-0691`、`card-0692`、`card-0693`、`card-0694`、`card-0695`、`card-0696`、`card-0697`、`card-0698`、`card-0699`、`card-0700`、`card-0701`、`card-0702`、`card-0703`、`card-0704`、`card-0705`、`card-0706`、`card-0707`、`card-0708`、`card-0709`、`card-0710`、`card-0711`、`card-0712`、`card-0713`、`card-0714`、`card-0715`、`card-0716`、`card-0717`、`card-0718`、`card-0719`、`card-0720`、`card-0721`、`card-0722`、`card-0723`、`card-0724`、`card-0725`、`card-0726`、`card-0727`、`card-0728`、`card-0729`、`card-0730`、`card-0731`、`card-0732`、`card-0733`、`card-0734`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/13_Emilio_Pucci_Spring_2026_Ready-to-Wear.canvas`
- blob `2fa0f802ef448bb360878ccb6567f6914599c16e`；51节点/1边；类型 text:50,group:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group`、`card-0686`、`card-0687`、`card-0688`、`card-0689`、`card-0690`、`card-0691`、`card-0692`、`card-0693`、`card-0694`、`card-0695`、`card-0696`、`card-0697`、`card-0698`、`card-0699`、`card-0700`、`card-0701`、`card-0702`、`card-0703`、`card-0704`、`card-0705`、`card-0706`、`card-0707`、`card-0708`、`card-0709`、`card-0710`、`card-0711`、`card-0712`、`card-0713`、`card-0714`、`card-0715`、`card-0716`、`card-0717`、`card-0718`、`card-0719`、`card-0720`、`card-0721`、`card-0722`、`card-0723`、`card-0724`、`card-0725`、`card-0726`、`card-0727`、`card-0728`、`card-0729`、`card-0730`、`card-0731`、`card-0732`、`card-0733`、`card-0734`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/14_Giorgio_Armani_Spring_2026_Ready-to-Wear.canvas`
- blob `0fb0366ec2a9cc0b3d8a9730a0c32a2ec7a37e61`；88节点/1边；类型 text:87,group:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group`、`card-0735`、`card-0736`、`card-0737`、`card-0738`、`card-0739`、`card-0740`、`card-0741`、`card-0742`、`card-0743`、`card-0744`、`card-0745`、`card-0746`、`card-0747`、`card-0748`、`card-0749`、`card-0750`、`card-0751`、`card-0752`、`card-0753`、`card-0754`、`card-0755`、`card-0756`、`card-0757`、`card-0758`、`card-0759`、`card-0760`、`card-0761`、`card-0762`、`card-0763`、`card-0764`、`card-0765`、`card-0766`、`card-0767`、`card-0768`、`card-0769`、`card-0770`、`card-0771`、`card-0772`、`card-0773`、`card-0774`、`card-0775`、`card-0776`、`card-0777`、`card-0778`、`card-0779`、`card-0780`、`card-0781`、`card-0782`、`card-0783`、`card-0784`、`card-0785`、`card-0786`、`card-0787`、`card-0788`、`card-0789`、`card-0790`、`card-0791`、`card-0792`、`card-0793`、`card-0794`、`card-0795`、`card-0796`、`card-0797`、`card-0798`、`card-0799`、`card-0800`、`card-0801`、`card-0802`、`card-0803`、`card-0804`、`card-0805`、`card-0806`、`card-0807`、`card-0808`、`card-0809`、`card-0810`、`card-0811`、`card-0812`、`card-0813`、`card-0814`、`card-0815`、`card-0816`、`card-0817`、`card-0818`、`card-0819`、`card-0820`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/14_Giorgio_Armani_Spring_2026_Ready-to-Wear.canvas`
- blob `0fb0366ec2a9cc0b3d8a9730a0c32a2ec7a37e61`；88节点/1边；类型 text:87,group:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group`、`card-0735`、`card-0736`、`card-0737`、`card-0738`、`card-0739`、`card-0740`、`card-0741`、`card-0742`、`card-0743`、`card-0744`、`card-0745`、`card-0746`、`card-0747`、`card-0748`、`card-0749`、`card-0750`、`card-0751`、`card-0752`、`card-0753`、`card-0754`、`card-0755`、`card-0756`、`card-0757`、`card-0758`、`card-0759`、`card-0760`、`card-0761`、`card-0762`、`card-0763`、`card-0764`、`card-0765`、`card-0766`、`card-0767`、`card-0768`、`card-0769`、`card-0770`、`card-0771`、`card-0772`、`card-0773`、`card-0774`、`card-0775`、`card-0776`、`card-0777`、`card-0778`、`card-0779`、`card-0780`、`card-0781`、`card-0782`、`card-0783`、`card-0784`、`card-0785`、`card-0786`、`card-0787`、`card-0788`、`card-0789`、`card-0790`、`card-0791`、`card-0792`、`card-0793`、`card-0794`、`card-0795`、`card-0796`、`card-0797`、`card-0798`、`card-0799`、`card-0800`、`card-0801`、`card-0802`、`card-0803`、`card-0804`、`card-0805`、`card-0806`、`card-0807`、`card-0808`、`card-0809`、`card-0810`、`card-0811`、`card-0812`、`card-0813`、`card-0814`、`card-0815`、`card-0816`、`card-0817`、`card-0818`、`card-0819`、`card-0820`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/15_Tom_Ford_Spring_2026_Ready-to-Wear.canvas`
- blob `45d5e209ce77dfd5acac1cd4a03e264aea7276e2`；62节点/1边；类型 text:61,group:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group`、`card-0821`、`card-0822`、`card-0823`、`card-0824`、`card-0825`、`card-0826`、`card-0827`、`card-0828`、`card-0829`、`card-0830`、`card-0831`、`card-0832`、`card-0833`、`card-0834`、`card-0835`、`card-0836`、`card-0837`、`card-0838`、`card-0839`、`card-0840`、`card-0841`、`card-0842`、`card-0843`、`card-0844`、`card-0845`、`card-0846`、`card-0847`、`card-0848`、`card-0849`、`card-0850`、`card-0851`、`card-0852`、`card-0853`、`card-0854`、`card-0855`、`card-0856`、`card-0857`、`card-0858`、`card-0859`、`card-0860`、`card-0861`、`card-0862`、`card-0863`、`card-0864`、`card-0865`、`card-0866`、`card-0867`、`card-0868`、`card-0869`、`card-0870`、`card-0871`、`card-0872`、`card-0873`、`card-0874`、`card-0875`、`card-0876`、`card-0877`、`card-0878`、`card-0879`、`card-0880`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/15_Tom_Ford_Spring_2026_Ready-to-Wear.canvas`
- blob `45d5e209ce77dfd5acac1cd4a03e264aea7276e2`；62节点/1边；类型 text:61,group:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group`、`card-0821`、`card-0822`、`card-0823`、`card-0824`、`card-0825`、`card-0826`、`card-0827`、`card-0828`、`card-0829`、`card-0830`、`card-0831`、`card-0832`、`card-0833`、`card-0834`、`card-0835`、`card-0836`、`card-0837`、`card-0838`、`card-0839`、`card-0840`、`card-0841`、`card-0842`、`card-0843`、`card-0844`、`card-0845`、`card-0846`、`card-0847`、`card-0848`、`card-0849`、`card-0850`、`card-0851`、`card-0852`、`card-0853`、`card-0854`、`card-0855`、`card-0856`、`card-0857`、`card-0858`、`card-0859`、`card-0860`、`card-0861`、`card-0862`、`card-0863`、`card-0864`、`card-0865`、`card-0866`、`card-0867`、`card-0868`、`card-0869`、`card-0870`、`card-0871`、`card-0872`、`card-0873`、`card-0874`、`card-0875`、`card-0876`、`card-0877`、`card-0878`、`card-0879`、`card-0880`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/16_Bottega_Veneta_Fall_2026_Ready-to-Wear.canvas`
- blob `3e0b1fae5968dc0d29cf509d02e88087a1c9c34b`；84节点/1边；类型 text:83,group:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group`、`card-0881`、`card-0882`、`card-0883`、`card-0884`、`card-0885`、`card-0886`、`card-0887`、`card-0888`、`card-0889`、`card-0890`、`card-0891`、`card-0892`、`card-0893`、`card-0894`、`card-0895`、`card-0896`、`card-0897`、`card-0898`、`card-0899`、`card-0900`、`card-0901`、`card-0902`、`card-0903`、`card-0904`、`card-0905`、`card-0906`、`card-0907`、`card-0908`、`card-0909`、`card-0910`、`card-0911`、`card-0912`、`card-0913`、`card-0914`、`card-0915`、`card-0916`、`card-0917`、`card-0918`、`card-0919`、`card-0920`、`card-0921`、`card-0922`、`card-0923`、`card-0924`、`card-0925`、`card-0926`、`card-0927`、`card-0928`、`card-0929`、`card-0930`、`card-0931`、`card-0932`、`card-0933`、`card-0934`、`card-0935`、`card-0936`、`card-0937`、`card-0938`、`card-0939`、`card-0940`、`card-0941`、`card-0942`、`card-0943`、`card-0944`、`card-0945`、`card-0946`、`card-0947`、`card-0948`、`card-0949`、`card-0950`、`card-0951`、`card-0952`、`card-0953`、`card-0954`、`card-0955`、`card-0956`、`card-0957`、`card-0958`、`card-0959`、`card-0960`、`card-0961`、`card-0962`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/16_Bottega_Veneta_Fall_2026_Ready-to-Wear.canvas`
- blob `3e0b1fae5968dc0d29cf509d02e88087a1c9c34b`；84节点/1边；类型 text:83,group:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group`、`card-0881`、`card-0882`、`card-0883`、`card-0884`、`card-0885`、`card-0886`、`card-0887`、`card-0888`、`card-0889`、`card-0890`、`card-0891`、`card-0892`、`card-0893`、`card-0894`、`card-0895`、`card-0896`、`card-0897`、`card-0898`、`card-0899`、`card-0900`、`card-0901`、`card-0902`、`card-0903`、`card-0904`、`card-0905`、`card-0906`、`card-0907`、`card-0908`、`card-0909`、`card-0910`、`card-0911`、`card-0912`、`card-0913`、`card-0914`、`card-0915`、`card-0916`、`card-0917`、`card-0918`、`card-0919`、`card-0920`、`card-0921`、`card-0922`、`card-0923`、`card-0924`、`card-0925`、`card-0926`、`card-0927`、`card-0928`、`card-0929`、`card-0930`、`card-0931`、`card-0932`、`card-0933`、`card-0934`、`card-0935`、`card-0936`、`card-0937`、`card-0938`、`card-0939`、`card-0940`、`card-0941`、`card-0942`、`card-0943`、`card-0944`、`card-0945`、`card-0946`、`card-0947`、`card-0948`、`card-0949`、`card-0950`、`card-0951`、`card-0952`、`card-0953`、`card-0954`、`card-0955`、`card-0956`、`card-0957`、`card-0958`、`card-0959`、`card-0960`、`card-0961`、`card-0962`。
- 工单号候选：无（非归属裁决）。

本批7/7唯一blob、14路径、444节点/7边；重复ID 0；悬空边 0。
<!-- CANVAS-V4-BATCH-06A-28-END -->


## Canvas V4 节点定位增量｜2026-12-09 R06-A29
<!-- CANVAS-V4-BATCH-06A-29 -->
冻结 Canvas 源树 `4a5c18e3a561cf1fc9ec9c811875b733bae75db1`；本批读取7/7个唯一blob，展开14条路径；同blob缓存复用，逐路径登记身份。原始Canvas只读。

### `14-角色库/02_服装/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/17_Fendi_Spring_2026_Ready-to-Wear.canvas`
- blob `17740e7a65563e8af3e70fb10fdd728435b90548`；40节点/1边；类型 text:39,group:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group`、`card-0963`、`card-0964`、`card-0965`、`card-0966`、`card-0967`、`card-0968`、`card-0969`、`card-0970`、`card-0971`、`card-0972`、`card-0973`、`card-0974`、`card-0975`、`card-0976`、`card-0977`、`card-0978`、`card-0979`、`card-0980`、`card-0981`、`card-0982`、`card-0983`、`card-0984`、`card-0985`、`card-0986`、`card-0987`、`card-0988`、`card-0989`、`card-0990`、`card-0991`、`card-0992`、`card-0993`、`card-0994`、`card-0995`、`card-0996`、`card-0997`、`card-0998`、`card-0999`、`card-1000`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装库/06_现代名牌服装真实图片URL库/generated_canvases/17_Fendi_Spring_2026_Ready-to-Wear.canvas`
- blob `17740e7a65563e8af3e70fb10fdd728435b90548`；40节点/1边；类型 text:39,group:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group`、`card-0963`、`card-0964`、`card-0965`、`card-0966`、`card-0967`、`card-0968`、`card-0969`、`card-0970`、`card-0971`、`card-0972`、`card-0973`、`card-0974`、`card-0975`、`card-0976`、`card-0977`、`card-0978`、`card-0979`、`card-0980`、`card-0981`、`card-0982`、`card-0983`、`card-0984`、`card-0985`、`card-0986`、`card-0987`、`card-0988`、`card-0989`、`card-0990`、`card-0991`、`card-0992`、`card-0993`、`card-0994`、`card-0995`、`card-0996`、`card-0997`、`card-0998`、`card-0999`、`card-1000`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/02_服装/现代服装库/06_第一大轮_总索引.canvas`
- blob `2bc1e40e4fe2d0231fbbf628e8dbd4e75b9c088d`；6节点/5边；类型 text:1,file:5；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group-1`、`group-2`、`group-3`、`group-4`、`group-5`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装库/06_第一大轮_总索引.canvas`
- blob `2bc1e40e4fe2d0231fbbf628e8dbd4e75b9c088d`；6节点/5边；类型 text:1,file:5；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group-1`、`group-2`、`group-3`、`group-4`、`group-5`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/02_服装/现代服装库/06_第一大轮_第1组_01-05.canvas`
- blob `1420d2075587f2853583fbf57b551c81f2782742`；6节点/5边；类型 text:6；重复ID 0；悬空边 0。
- V4 IDs：`title`、`item-01`、`item-02`、`item-03`、`item-04`、`item-05`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装库/06_第一大轮_第1组_01-05.canvas`
- blob `1420d2075587f2853583fbf57b551c81f2782742`；6节点/5边；类型 text:6；重复ID 0；悬空边 0。
- V4 IDs：`title`、`item-01`、`item-02`、`item-03`、`item-04`、`item-05`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/02_服装/现代服装库/06_第一大轮_第2组_06-10.canvas`
- blob `bd7f42ffbd30f4254f4bf72a63be0958ca275ba4`；6节点/5边；类型 text:6；重复ID 0；悬空边 0。
- V4 IDs：`title`、`item-06`、`item-07`、`item-08`、`item-09`、`item-10`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装库/06_第一大轮_第2组_06-10.canvas`
- blob `bd7f42ffbd30f4254f4bf72a63be0958ca275ba4`；6节点/5边；类型 text:6；重复ID 0；悬空边 0。
- V4 IDs：`title`、`item-06`、`item-07`、`item-08`、`item-09`、`item-10`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/02_服装/现代服装库/06_第一大轮_第3组_11-15.canvas`
- blob `07cc5cb9dd413792ada8cc21baa6900024bb39b3`；6节点/5边；类型 text:6；重复ID 0；悬空边 0。
- V4 IDs：`title`、`item-11`、`item-12`、`item-13`、`item-14`、`item-15`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装库/06_第一大轮_第3组_11-15.canvas`
- blob `07cc5cb9dd413792ada8cc21baa6900024bb39b3`；6节点/5边；类型 text:6；重复ID 0；悬空边 0。
- V4 IDs：`title`、`item-11`、`item-12`、`item-13`、`item-14`、`item-15`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/02_服装/现代服装库/06_第一大轮_第4组_16-20.canvas`
- blob `23165e2a3a554201d7acb616890dae3e685706e7`；6节点/5边；类型 text:6；重复ID 0；悬空边 0。
- V4 IDs：`title`、`item-16`、`item-17`、`item-18`、`item-19`、`item-20`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装库/06_第一大轮_第4组_16-20.canvas`
- blob `23165e2a3a554201d7acb616890dae3e685706e7`；6节点/5边；类型 text:6；重复ID 0；悬空边 0。
- V4 IDs：`title`、`item-16`、`item-17`、`item-18`、`item-19`、`item-20`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/02_服装/现代服装库/06_第一大轮_第5组_21-25.canvas`
- blob `23a5aa0f8d494a77958d18e53baec516adf009d8`；6节点/5边；类型 text:6；重复ID 0；悬空边 0。
- V4 IDs：`title`、`item-21`、`item-22`、`item-23`、`item-24`、`item-25`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装库/06_第一大轮_第5组_21-25.canvas`
- blob `23a5aa0f8d494a77958d18e53baec516adf009d8`；6节点/5边；类型 text:6；重复ID 0；悬空边 0。
- V4 IDs：`title`、`item-21`、`item-22`、`item-23`、`item-24`、`item-25`。
- 工单号候选：无（非归属裁决）。

本批7/7唯一blob、14路径、76节点/31边；重复ID 0；悬空边 0。
<!-- CANVAS-V4-BATCH-06A-29-END -->


## Canvas V4 节点定位增量｜2026-12-09 R06-A30
<!-- CANVAS-V4-BATCH-06A-30 -->
冻结 Canvas 源树 `4a5c18e3a561cf1fc9ec9c811875b733bae75db1`；本批读取7/7个唯一blob，展开14条路径；同blob缓存复用，逐路径登记身份。原始Canvas只读。

### `14-角色库/02_服装/现代服装库/07_第二大轮_总索引.canvas`
- blob `aac8bb0a3a3710d3a08149f3755d1321ea3eabec`；6节点/5边；类型 text:1,file:5；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group-1`、`group-2`、`group-3`、`group-4`、`group-5`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装库/07_第二大轮_总索引.canvas`
- blob `aac8bb0a3a3710d3a08149f3755d1321ea3eabec`；6节点/5边；类型 text:1,file:5；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group-1`、`group-2`、`group-3`、`group-4`、`group-5`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/02_服装/现代服装库/07_第二大轮_第1组_26-30.canvas`
- blob `7deec4109a7ea9ac7f0e2efaba342f4d8d9b289d`；6节点/5边；类型 text:6；重复ID 0；悬空边 0。
- V4 IDs：`title`、`item-26`、`item-27`、`item-28`、`item-29`、`item-30`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装库/07_第二大轮_第1组_26-30.canvas`
- blob `7deec4109a7ea9ac7f0e2efaba342f4d8d9b289d`；6节点/5边；类型 text:6；重复ID 0；悬空边 0。
- V4 IDs：`title`、`item-26`、`item-27`、`item-28`、`item-29`、`item-30`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/02_服装/现代服装库/07_第二大轮_第2组_31-35.canvas`
- blob `b0637209603212861eb7592c62cfbb42d723e964`；6节点/5边；类型 text:6；重复ID 0；悬空边 0。
- V4 IDs：`title`、`item-31`、`item-32`、`item-33`、`item-34`、`item-35`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装库/07_第二大轮_第2组_31-35.canvas`
- blob `b0637209603212861eb7592c62cfbb42d723e964`；6节点/5边；类型 text:6；重复ID 0；悬空边 0。
- V4 IDs：`title`、`item-31`、`item-32`、`item-33`、`item-34`、`item-35`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/02_服装/现代服装库/07_第二大轮_第3组_36-40.canvas`
- blob `5b5be248152e6d280d103cf969529f9b9f001af4`；6节点/5边；类型 text:6；重复ID 0；悬空边 0。
- V4 IDs：`title`、`item-36`、`item-37`、`item-38`、`item-39`、`item-40`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装库/07_第二大轮_第3组_36-40.canvas`
- blob `5b5be248152e6d280d103cf969529f9b9f001af4`；6节点/5边；类型 text:6；重复ID 0；悬空边 0。
- V4 IDs：`title`、`item-36`、`item-37`、`item-38`、`item-39`、`item-40`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/02_服装/现代服装库/07_第二大轮_第4组_41-45.canvas`
- blob `d3fba1d6bc5ac90fff4ffccd052b9192a809e5c6`；6节点/5边；类型 text:6；重复ID 0；悬空边 0。
- V4 IDs：`title`、`item-41`、`item-42`、`item-43`、`item-44`、`item-45`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装库/07_第二大轮_第4组_41-45.canvas`
- blob `d3fba1d6bc5ac90fff4ffccd052b9192a809e5c6`；6节点/5边；类型 text:6；重复ID 0；悬空边 0。
- V4 IDs：`title`、`item-41`、`item-42`、`item-43`、`item-44`、`item-45`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/02_服装/现代服装库/07_第二大轮_第5组_46-50.canvas`
- blob `10a7b932520bdd256ce10ee7855ef7ecdf85c918`；6节点/5边；类型 text:6；重复ID 0；悬空边 0。
- V4 IDs：`title`、`item-46`、`item-47`、`item-48`、`item-49`、`item-50`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装库/07_第二大轮_第5组_46-50.canvas`
- blob `10a7b932520bdd256ce10ee7855ef7ecdf85c918`；6节点/5边；类型 text:6；重复ID 0；悬空边 0。
- V4 IDs：`title`、`item-46`、`item-47`、`item-48`、`item-49`、`item-50`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/02_服装/现代服装库/08_第四大轮_第2组_81-85.canvas`
- blob `b1315a263c44c5f81daf76b8af7c4b3ddad91f03`；6节点/5边；类型 text:6；重复ID 0；悬空边 0。
- V4 IDs：`title`、`item-81`、`item-82`、`item-83`、`item-84`、`item-85`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装库/08_第四大轮_第2组_81-85.canvas`
- blob `b1315a263c44c5f81daf76b8af7c4b3ddad91f03`；6节点/5边；类型 text:6；重复ID 0；悬空边 0。
- V4 IDs：`title`、`item-81`、`item-82`、`item-83`、`item-84`、`item-85`。
- 工单号候选：无（非归属裁决）。

本批7/7唯一blob、14路径、42节点/35边；重复ID 0；悬空边 0。
<!-- CANVAS-V4-BATCH-06A-30-END -->


## Canvas V4 节点定位增量｜2026-12-09 R06-A31
<!-- CANVAS-V4-BATCH-06A-31 -->
冻结 Canvas 源树 `4a5c18e3a561cf1fc9ec9c811875b733bae75db1`；本批读取7/7个唯一blob，展开10条路径；同blob缓存复用，逐路径登记身份。原始Canvas只读。

### `14-角色库/02_服装/现代服装库/08_第四大轮_第3组_86-90.canvas`
- blob `a106c89d1a237a0aedb0349c022cb8f2c60da4fb`；6节点/5边；类型 text:6；重复ID 0；悬空边 0。
- V4 IDs：`title`、`item-86`、`item-87`、`item-88`、`item-89`、`item-90`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装库/08_第四大轮_第3组_86-90.canvas`
- blob `a106c89d1a237a0aedb0349c022cb8f2c60da4fb`；6节点/5边；类型 text:6；重复ID 0；悬空边 0。
- V4 IDs：`title`、`item-86`、`item-87`、`item-88`、`item-89`、`item-90`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/02_服装/现代服装库/08_第四大轮_第4组_91-95.canvas`
- blob `4854ac614ecedb3818f8e47f8ded6b5de8d004fb`；6节点/5边；类型 text:6；重复ID 0；悬空边 0。
- V4 IDs：`title`、`item-91`、`item-92`、`item-93`、`item-94`、`item-95`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装库/08_第四大轮_第4组_91-95.canvas`
- blob `4854ac614ecedb3818f8e47f8ded6b5de8d004fb`；6节点/5边；类型 text:6；重复ID 0；悬空边 0。
- V4 IDs：`title`、`item-91`、`item-92`、`item-93`、`item-94`、`item-95`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/02_服装/现代服装库/08_第四大轮_第5组_96-98.canvas`
- blob `e068755ccee5f6d19a02ee41f77e955608a801fb`；4节点/3边；类型 text:4；重复ID 0；悬空边 0。
- V4 IDs：`title`、`item-96`、`item-97`、`item-98`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/现代服装库/08_第四大轮_第5组_96-98.canvas`
- blob `e068755ccee5f6d19a02ee41f77e955608a801fb`；4节点/3边；类型 text:4；重复ID 0；悬空边 0。
- V4 IDs：`title`、`item-96`、`item-97`、`item-98`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/04_发散引擎/发散引擎/十元发散引擎.canvas`
- blob `cbaae4f50fb1dc073991cc396b6c1967fd674510`；51节点/89边；类型 text:51；重复ID 0；悬空边 0。
- V4 IDs：`core`、`rule`、`input`、`lock_problem`、`find_variable`、`single_deep`、`horizontal`、`combine`、`verify`、`outputs`、`zx`、`nx`、`zn`、`x`、`n`、`x_parallel_z`、`xn`、`z`、`xz`、`nz`、`automation_protocol`、`runlog`、`assets`、`x_scope_pending_20260905`、`run_20260905_1632_xscope`、`nz_conflict_repair_20260905`、`run_20260905_1832_nzrepair`、`generator_contract_20260905`、`run_20260905_1933_generator_contract`、`x_protected_range_topology_20260905`、`run_20260905_2034_xprotected`、`xz_nz_false_same_layer_guard_20260905`、`run_20260905_2232_water_guard`、`x_strict_precondition_guard_20260906`、`run_20260906_0033_xstrictguard`、`generator_resolved_request_stability_20260906`、`run_20260906_0130_generator_provenance`、`xz_nz_same_layer_false_convergence_20260906`、`run_20260906_0233_water_same_layer_guard`、`zn_x_strict_cross_mechanism_20260906`、`run_20260906_0432_znx_schindler`、`xz_return_path_decrement_guard_20260906`、`generator_subject_joiner_normalization_20260906`、`run_20260906_0932_backlog_mirror`、`xz_complete_path_audit_guard_20260906`、`x_path_set_exhaustion_positive_20260906`、`run_20260906_1034_pathset_exhaustion`、`generator_malformed_connector_guard_20260906`、`xz_xiapi_complete_path_positive_20260906`、`x_false_exhaustion_tmi_guard_20260906`、`run_20260906_1431_pathset_controls`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/04_发散引擎/发散引擎/十元发散操作表_发散树_放射.canvas`
- blob `ec92606efd73417ae4562d7e2edc96491aab825c`；12节点/10边；类型 text:12；重复ID 0；悬空边 0。
- V4 IDs：`no0`、`no1`、`no2`、`no3`、`no4`、`no5`、`no6`、`no7`、`no8`、`no9`、`no10`、`no11`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/04_发散引擎/发散引擎/角色设计_拆解发散引擎_放射版.canvas`
- blob `2bed084de580fb15aa565a07c992fb7418246c5d`；38节点/34边；类型 text:38；重复ID 0；悬空边 0。
- V4 IDs：`n0`、`n1`、`n4`、`n7`、`n9`、`n10`、`n15`、`n18`、`n26`、`n33`、`n2`、`n3`、`n5`、`n6`、`dc1b5e57e3e5e8a0`、`n11`、`n16`、`n12`、`n17`、`n20`、`n21`、`n32`、`n31`、`n30`、`n29`、`n34`、`4f573d9ab0b72845`、`n24`、`n25`、`n27`、`n28`、`n23`、`n22`、`n19`、`43dcbe222b663ed6`、`n8`、`n13`、`n14`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/05_体态库/体态库Canvas.canvas`
- blob `fc47f245cb4ec7df157e22ce3a884360e4594110`；22节点/0边；类型 group:4,file:14,text:4；重复ID 0；悬空边 0。
- V4 IDs：`2b18f4c097274d7f`、`958387bd639c4240`、`da510c5b082b4076`、`20bb5423f1fd4e0e`、`ddf70b7d916b4596`、`f9e8e6bcb1454554`、`7da404da2a0b4294`、`43c0d930c6ce479c`、`ee703ce07a204eda`、`1b609d134ba94d06`、`0a921c0408de4854`、`3fe6e2b3b51e4eb4`、`b54d25c7383b45b7`、`a1e52fcf55e84158`、`d1be1b6f747543a9`、`26001ac34a3c4e36`、`c65de98c6d4e4661`、`66f2ce7f6ba44b21`、`85e59b56cddd4918`、`beab148556114350`、`98f2689e29d24032`、`2201224bd1794b2f`。
- 工单号候选：无（非归属裁决）。

本批7/7唯一blob、10路径、139节点/146边；重复ID 0；悬空边 0。
<!-- CANVAS-V4-BATCH-06A-31-END -->


## Canvas V4 节点定位增量｜2026-12-09 R06-A32
<!-- CANVAS-V4-BATCH-06A-32 -->
冻结 Canvas 源树 `4a5c18e3a561cf1fc9ec9c811875b733bae75db1`；本批读取7/7个唯一blob，展开7条路径；同blob缓存复用，逐路径登记身份。原始Canvas只读。

### `14-角色库/X/X_9种发型.canvas`
- blob `d58930b437d01805de9483ab6d9147e7884f7bca`；43节点/5边；类型 text:29,group:13,file:1；重复ID 0；悬空边 0。
- V4 IDs：`title`、`group-main`、`x-definition`、`grid-index`、`bang-grid-image`、`why-x-highest`、`group-nine`、`bang-01`、`bang-02`、`bang-03`、`bang-04`、`bang-05`、`bang-06`、`bang-07`、`bang-08`、`bang-09`、`group-extension`、`extension-overview`、`extension-sheng`、`extension-ke`、`extension-bu`、`map-98-title`、`map-group-x`、`map-group-xn`、`map-group-xbz`、`map-group-n`、`map-group-xz`、`map-x`、`map-xn`、`map-xbz`、`map-n`、`map-xz`、`map-group-nz`、`map-group-zx`、`map-group-zn`、`map-group-z`、`map-group-nx`、`map-nz`、`map-zx`、`map-zn`、`map-z`、`map-nx`、`map-98-audit`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/X/未命名 1.canvas`
- blob `24142678bed7fc2cd3aba1cfd09b42b0fb315c02`；43节点/5边；类型 group:13,text:29,file:1；重复ID 0；悬空边 0。
- V4 IDs：`1b43ebb1f122e44b`、`01ce0e5f646a4aa6`、`d37fbbe766971983`、`7c9096e1a38ce53b`、`6d8bb234e05e18b2`、`16b1fd47955d8e35`、`d07759a3dae06850`、`922858e66f21b9c3`、`24a917e4b7b9511c`、`a6ec83d16cce6eb8`、`037163a97ac2e05a`、`a528c6e2ebc74c9b`、`4f52063ef89ffdb0`、`ce41508af6ee6d37`、`d315d22d7493364e`、`27da1e0c357c0136`、`bb046e9350886266`、`360adbd7a7123f24`、`4cb40da4da6cbdd4`、`1e5969650db0cde0`、`ded9d580700edbdb`、`951178ebcb6dc88e`、`72dcd68c575e138c`、`cf8a35d11ec9e4a9`、`bcbdcaa3df62c5a5`、`37f2d88beec2d6f0`、`91c410991eeb7940`、`688d7d9af0300e8d`、`fbeef1aaa8327225`、`c402a0bb359c1dd8`、`546463cfbad21303`、`fec9a84914dce21a`、`7462d584fcb22988`、`6e21c4d67096c85e`、`3a883074f6f7ff57`、`0f81fedb6e0ebd38`、`bc3c7a21d4778a96`、`643970eef84286dc`、`6c0acbd8bfd8fbf3`、`fb72a6797674e6da`、`6b3bd53614e697f8`、`e586e807e2844156`、`e5d905aea7037280`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/ZX/ZX_9种发型.canvas`
- blob `1199ff427355a2f959933c45cdbc50df9e9c15fa`；29节点/9边；类型 text:20,file:9；重复ID 0；悬空边 0。
- V4 IDs：`title`、`ref-01`、`card-01`、`ref-02`、`card-02`、`ref-03`、`card-03`、`ref-04`、`card-04`、`ref-05`、`card-05`、`ref-06`、`card-06`、`ref-07`、`card-07`、`card-08`、`ref-09`、`card-09`、`note`、`ref-08`、`src-01`、`src-02`、`src-03`、`src-04`、`src-05`、`src-06`、`src-07`、`src-08`、`src-09`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/_待归档/十元发散引擎_发散树_放射 1.canvas`
- blob `97c7bf29e827863b61c14380525518c106dad169`；34节点/34边；类型 text:34；重复ID 0；悬空边 1。
- V4 IDs：`no1`、`no3`、`no4`、`no5`、`no6`、`no12`、`no17`、`no18`、`no19`、`no20`、`no21`、`no22`、`no23`、`no16`、`no24`、`no25`、`no7`、`no13`、`no10`、`no11`、`no31`、`no32`、`no33`、`no0`、`no29`、`no26`、`no27`、`no28`、`no30`、`no2`、`no8`、`no9`、`no15`、`no14`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/_待归档/未命名 1_来自X.canvas`
- blob `36c29ae055b872424844b03ea3c626fe8658ddf7`；43节点/5边；类型 group:13,text:29,file:1；重复ID 0；悬空边 0。
- V4 IDs：`1b43ebb1f122e44b`、`01ce0e5f646a4aa6`、`d37fbbe766971983`、`7c9096e1a38ce53b`、`6d8bb234e05e18b2`、`16b1fd47955d8e35`、`d07759a3dae06850`、`922858e66f21b9c3`、`24a917e4b7b9511c`、`a6ec83d16cce6eb8`、`037163a97ac2e05a`、`a528c6e2ebc74c9b`、`4f52063ef89ffdb0`、`ce41508af6ee6d37`、`d315d22d7493364e`、`27da1e0c357c0136`、`bb046e9350886266`、`360adbd7a7123f24`、`4cb40da4da6cbdd4`、`1e5969650db0cde0`、`ded9d580700edbdb`、`951178ebcb6dc88e`、`72dcd68c575e138c`、`cf8a35d11ec9e4a9`、`bcbdcaa3df62c5a5`、`37f2d88beec2d6f0`、`91c410991eeb7940`、`688d7d9af0300e8d`、`fbeef1aaa8327225`、`c402a0bb359c1dd8`、`546463cfbad21303`、`fec9a84914dce21a`、`7462d584fcb22988`、`6e21c4d67096c85e`、`3a883074f6f7ff57`、`0f81fedb6e0ebd38`、`bc3c7a21d4778a96`、`643970eef84286dc`、`6c0acbd8bfd8fbf3`、`fb72a6797674e6da`、`6b3bd53614e697f8`、`e586e807e2844156`、`e5d905aea7037280`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/刘海98种/01_十元分布统计与映射纠偏.canvas`
- blob `a854e92ce8a4276fbd180f61564593cb28638fe2`；7节点/6边；类型 text:7；重复ID 0；悬空边 0。
- V4 IDs：`audit_title`、`audit_raw`、`audit_corrected`、`audit_corrections_a`、`audit_corrections_b`、`audit_rules`、`audit_skills`。
- 工单号候选：无（非归属裁决）。

### `14-角色库/十元发型Canvas/00_五行十元发型特征总览.canvas`
- blob `4ff99d478ed03114215f8436cea35c05e0a19d79`；28节点/28边；类型 text:18,group:5,file:5；重复ID 0；悬空边 0。
- V4 IDs：`title`、`method`、`wood-group`、`wood`、`fire-group`、`fire`、`earth-group`、`earth`、`metal-group`、`metal`、`water-group`、`water`、`zx`、`nx`、`zn`、`x`、`n`、`xbz`、`xn`、`z`、`xz`、`nz`、`wood-ref`、`fire-ref`、`earth-ref`、`metal-ref`、`water-ref`、`compare`。
- 工单号候选：无（非归属裁决）。

本批7/7唯一blob、7路径、227节点/92边；重复ID 0；悬空边 1。
<!-- CANVAS-V4-BATCH-06A-32-END -->


## Canvas V4 全量定位批次｜R06-A20-01（blob 001–012/374）
<!-- CANVAS-V4-FULL-BATCH-01-BEGIN -->
冻结源 Canvas tree `4a5c18e3a561cf1fc9ec9c811875b733bae75db1`；本批唯一blob 12；覆盖路径 12；读取/解析失败 0。只读，group不等同语义父子，边不等同理论关系，674编号仅原文引用。

### `_收件箱/1.canvas`
- blob `7d937e641943e83da2f8b48ed3edf24599ae4c66`; 40节点/13边；types{group:3,text:27,file:10}; N=[f1t0000000000001,f1b0000000000001,a101000000000001,a101000000000002,a101000000000003,a101000000000004,a101000000000005,a101000000000006,2bf3762a60183535,2577ab03fdb532c6,cc81235fbb77f66a,61bbee7f9b33644c,4fa985e4ebbabdec,2bff106eb6eb5d3a,4ed394b3c26050d9,f1b0000000000002,dea50e4f5859c4e6,3a8ce31834deada1,93817fcd2154c0cd,a366f467cbc38b1e,f0c1cdffacb74ba1,5b4015c0a89954ad,0ad3e05f76c4a712,a7a9eb4bced63137,f1b0000000000003,f1b0000000000005,f1t0000000000003,6109cbb408f6c2bc,44bf3980aa87a38a,fcc1d1fd0a4348e1,d08b82f5576feec8,bb9a46fc872f12eb,928798e63ffe3dd6,f1b0000000000004,f1b0000000000006,f1t0000000000002,f1s0000000000001,29565f0081cb5997,a9fb0e5f4b802317,taskcard_link_act1]; E=[12bc24a15c720e92:2577ab03fdb532c6>2bf3762a60183535,3a4323a1691a057c:2bff106eb6eb5d3a>cc81235fbb77f66a,28fd72cc5f258ce7:2577ab03fdb532c6>61bbee7f9b33644c,d98a87251ac2fc94:dea50e4f5859c4e6>4fa985e4ebbabdec,f899fdceba29927c:3a8ce31834deada1>93817fcd2154c0cd,f7081264df77802d:2577ab03fdb532c6>2bff106eb6eb5d3a,34b9273ff1c1dd00:2bff106eb6eb5d3a>dea50e4f5859c4e6,45fd39f85d3516f0:dea50e4f5859c4e6>3a8ce31834deada1,c656998812c5c93f:44bf3980aa87a38a>0ad3e05f76c4a712,f1e0000000000001:f1b0000000000003>f1b0000000000004,f1e0000000000002:f1b0000000000004>f1b0000000000005,f1e0000000000003:f1b0000000000005>f1b0000000000006,f1se000000000001:f1t0000000000003>f1s0000000000001]; FILE=[2bf3762a60183535→6b3f35c5-9166-4428-a4a9-a6adbbcca86e 1.png[NOT_IN_TREE];cc81235fbb77f66a→1321f82b-7cb0-41b7-b19c-4d1c43e054ba.png[NOT_IN_TREE];61bbee7f9b33644c→Pasted image 20260723004719.png[NOT_IN_TREE];4fa985e4ebbabdec→方/方备份/b89817ca-ef8c-4ee9-b8b1-7ea684f78da1 1.png[NOT_IN_TREE];93817fcd2154c0cd→Pasted image 20260731213613.png[NOT_IN_TREE];a366f467cbc38b1e→Pasted image 20260731222522.png[NOT_IN_TREE];f0c1cdffacb74ba1→Pasted image 20260802175835.png[NOT_IN_TREE];29565f0081cb5997→cd40b9b7-33a8-4ba8-97e8-1664edd6207f.png[NOT_IN_TREE];a9fb0e5f4b802317→0605df4d-8816-4ced-a305-ed86a391f06f.png[NOT_IN_TREE];taskcard_link_act1→方/01_任务卡/第一幕_任务卡.md[OK]]; WIKI=[]; URL=[]; ISSUE=[]; GROUP=[f1t0000000000001,f1b0000000000001,a101000000000001]; integrity{dupN=[],dupE=[],dangling=[]}.

### `_收件箱/个人状态.canvas`
- blob `27da6620f042a4c18ccd000e2d2a7c3fb5ab5f38`; 83节点/17边；types{group:2,text:80,file:1}; N=[c8e3447fe65ab3ce,e54362f1d3163ae5,3c96a51e3579efd8,a766283fdc769466,5f51e86d1b5a7d80,7aafb5221eedabfd,6cf9e9a929ee62c6,2619ccd8085b7e23,64676e3f1ad77300,e6ede08b27891154,e0543d4f9af208b8,a68990c4624a1103,7ffb19f87923713b,6edc006394a22c18,d56178d912a70970,53f3978d91e8c630,c60e25d25321e3f3,9500bb14af65c5b0,04c53abdd2b4e939,9899009715b42727,98431881fbc76a28,8d016a2d3799592b,e22121e043e16d7b,c317da661b264562,197250c26e05c2e9,ea7c91c2c651e3e8,194c67804132a9c1,0838cedc36626420,f3bb6aae05229137,2fea4b0d33bfad10,8fc3d37b48da3c72,240f6b580937d6b3,71f0e39ba3d078a4,93fba22c23c7d77b,6ecbd472c9c2a62b,fcace017e4732f71,3de8d0cbff0b882f,99520ca758c1ec20,f1f7695962f7d2ac,b2aee7f516e11b31,86e14106e82cde87,bfb31ba11f496a41,82c420462be79196,4baa63d7922350fd,e5effaf598063136,ec1c388a06055c8c,50866a398e456926,4b1d46e3413c19a1,26f692bd8b30c4ef,c9e88ace27ee84f7,558a3153c527f645,f73346b5143409ef,6656ec52859a4b08,e44ee327957bb1e8,fa10b9cb4e49d031,4e85280244851b6f,d998db51ba98c33c,956dacf1b9b19741,edd9ab365178c587,534d469fea5f3faf,7d82dcf5338fee0d,e72e638e5a6dd19b,21c6ae3ec9075d25,8faaa682a1becb56,56c343b76a149afe,4e58c0f4f745db47,eacc99323d3d3a6d,47263fb91b60bf82,ec868286069be9f2,e42fa5f20c867d2a,1b7d868e95d9a272,d0c9c8ee9dbd807b,55ae77f2f859c8c4,a7ab04429305c69b,c1e9790611944393,2354aee35cac4494,c3a58829726b5a58,6da0204fd606a00d,87addc2d9beec6ee,0a686e26b7a28f01,f3d07da07fd06b3e,a38c3aea9b6097c4,21a7112e1298c816]; E=[c9f7decfb1fa5d56:4e58c0f4f745db47>eacc99323d3d3a6d,41d6d1a0c6052462:47263fb91b60bf82>edd9ab365178c587,592c5e474fac2483:4e58c0f4f745db47>47263fb91b60bf82,d63d9be86ef960bf:47263fb91b60bf82>4e85280244851b6f,2e7a7de15b74736d:d998db51ba98c33c>956dacf1b9b19741,40b3f6a3e419b959:2354aee35cac4494>d0c9c8ee9dbd807b,e24aab98c0d580c9:2354aee35cac4494>ec868286069be9f2,4bfa1d182ae2e761:2354aee35cac4494>8faaa682a1becb56,2a388867887da5e5:2354aee35cac4494>a7ab04429305c69b,c3daef4ffe24abe1:1b7d868e95d9a272>7d82dcf5338fee0d,c37a18967141ac3d:e72e638e5a6dd19b>21c6ae3ec9075d25,ddc35e735a59a9e8:9500bb14af65c5b0>c3a58829726b5a58,ffd38c551f56d336:9500bb14af65c5b0>e0543d4f9af208b8,c10fff748144d5bb:e0543d4f9af208b8>6cf9e9a929ee62c6,dcea6685da35d329:a68990c4624a1103>9500bb14af65c5b0,52e242da19508810:a68990c4624a1103>3c96a51e3579efd8,d15c5d5bb6fa8575:c8e3447fe65ab3ce>c60e25d25321e3f3]; FILE=[bfb31ba11f496a41→Pasted image 20260723213744.png[NOT_IN_TREE]]; WIKI=[]; URL=[]; ISSUE=[]; GROUP=[c8e3447fe65ab3ce,e54362f1d3163ae5]; integrity{dupN=[],dupE=[],dangling=[]}.

### `00-中枢索引/AI文件权力与任务总览.canvas`
- blob `ab533014db99c996808255bea95f94451c6aa724`; 44节点/26边；types{text:21,file:23}; N=[title,l0-label,agents,l1-label,theory-hub,theory-gate,chain-hub,chain-gate,l2-label,info-index,accuracy-index,relation-card-index,relation-table,canon-index,l3-label,authority-map,main-index,brain-index,governance-table,audit-index,l4-label,theory-ledger,chain-ledger,chain-index,evidence-note,archive-note,task-title,task-chain,task-audit,task-ontology,task-validate,task-compile,write-chain,write-audit,write-ontology,write-validate,write-compile,risk-path,risk-old-map,paused-canvas,final-rule,theory-directory-index,theory-directory-status,supplement-digest]; E=[e-agents-theory-hub:agents>theory-hub,e-agents-chain-hub:agents>chain-hub,e-theory-hub-gate:theory-hub>theory-gate,e-chain-hub-gate:chain-hub>chain-gate,e-info-accuracy:info-index>accuracy-index,e-accuracy-relcard:accuracy-index>relation-card-index,e-relcard-table:relation-card-index>relation-table,e-table-canon:relation-table>canon-index,e-map-main:authority-map>main-index,e-main-brain:main-index>brain-index,e-brain-govern:brain-index>governance-table,e-govern-audit:governance-table>audit-index,e-task-chain-write:task-chain>write-chain,e-task-audit-write:task-audit>write-audit,e-task-ontology-write:task-ontology>write-ontology,e-task-validate-write:task-validate>write-validate,e-task-compile-write:task-compile>write-compile,e-chain-audit:task-chain>task-audit,e-chain-validate:task-chain>task-validate,e-validate-compile:task-validate>task-compile,e-validate-risk:write-validate>risk-path,e-compile-risk:write-compile>risk-path,e-risk-final:risk-path>final-rule,e-theory-directory-info:theory-directory-index>info-index,e-theory-directory-status:theory-directory-index>theory-directory-status,e-ledger-supplement-digest:theory-ledger>supplement-digest]; FILE=[agents→AGENTS.md[OK];theory-hub→07-Codex大脑库/每次任务必读_十元关系防遗忘清单.md[OK];theory-gate→07-Codex大脑库/十元理论每小时执行门禁协议_v1.0_2026-07-28.md[OK];chain-hub→08-生克补动态链研究/每次任务必读_生克补动态链滚动中枢.md[OK];chain-gate→08-生克补动态链研究/生克补动态链每小时执行门禁协议_v1.2_2026-07-28.md[OK];info-index→01-十元系统/十元体系密度卡总览.md[OK];accuracy-index→01-十元系统/03-十元准度卡/README_准度卡总控_v0.5.md[OK];relation-card-index→01-十元系统/04-十元生克补卡/README_生克补卡总控_v2.0.md[OK];relation-table→01-十元系统/十元生补克表.md[OK];canon-index→01-十元系统/关系专项/README_十元关系专项正本索引.md[OK];authority-map→00-中枢索引/AI文件权力与任务总览.md[OK];main-index→00-中枢索引/总入口.md[OK];brain-index→07-Codex大脑库/Codex大脑总入口.md[OK];governance-table→07-Codex大脑库/仓库文件层级与is-a总表.md[OK];audit-index→01-十元系统/关系专项/README_十元关系审计索引.md[OK];theory-ledger→07-Codex大脑库/十元理论每小时运行记录.md[OK];chain-ledger→08-生克补动态链研究/生克补动态链每小时运行记录.md[OK];chain-index→08-生克补动态链研究/README_生克补动态链研究总索引.md[OK];write-chain→08-生克补动态链研究/每次任务必读_生克补动态链滚动中枢.md[OK];write-audit→07-Codex大脑库/每次任务必读_十元关系防遗忘清单.md[OK];write-ontology→07-Codex大脑库/十元广义本体层每小时审议记录.md[OK];theory-directory-index→01-十元系统/理论库核心次要分级索引.md[OK];supplement-digest→07-Codex大脑库/归档/十元理论每小时分散补记消化摘要_20260717-20260722.md[OK]]; WIKI=[]; URL=[]; ISSUE=[]; GROUP=[]; integrity{dupN=[],dupE=[],dangling=[]}.

### `00-中枢索引/Vault可视化总览.canvas`
- blob `eb6a677c33b880adb8f50605f0381d43c0aa5077`; 11节点/6边；types{file:9,text:2}; N=[visual,center,theme,theory,archive,rule,f12,mine,ai-brief,brain,anime]; E=[e-visual-center:visual>center,e-center-theory:center>theory,e-theory-mine:theory>mine,e-theme-mine:theme>mine,e-brain-ai:brain>ai-brief,e-brain-f12:brain>f12]; FILE=[visual→00-中枢索引/Vault可视化总览.md[OK];center→00-中枢索引/总入口.md[OK];theme→00-中枢索引/旧库融合中枢/五大主题总入口.md[OK];theory→01-十元系统/三元十元语义融合总表.md[OK];f12→04-F12总控载体/F12总控载体蓝图.md[OK];mine→05-银矿库/银矿库总表.md[OK];ai-brief→07-Codex大脑库/AI可读压缩版_总览.md[OK];brain→07-Codex大脑库/Codex大脑总入口.md[OK];anime→08-动画方向/AI动画化可执行路径.md[NOT_IN_TREE]]; WIKI=[]; URL=[]; ISSUE=[]; GROUP=[]; integrity{dupN=[],dupE=[],dangling=[]}.

### `01-十元系统/00_问题系统/十元问题系统.canvas`
- blob `56d55383c0923d54addde9fdfcb64ad68fd6e12f`; 24节点/25边；types{text:16,file:8}; N=[G0,LANE-A,G1,Q-FEEL-001,G2,Q-AXIS-002,G6,Q-MEDIA-001,G5,Q-DSL-002,G7,Q-GEN-002,LANE-B,G3,Q-REL-002,G4,Q-DYN-002,LANE-C,G8,Q-SYS-002,EVIDENCE,ORDER,LEGACY,APP_FILM_GOAL_Z_ROUTE]; E=[e0a:G0>LANE-A,e0b:G0>LANE-B,e0c:G0>LANE-C,eG1Q:G1>Q-FEEL-001,eQFG2:Q-FEEL-001>G2,eG2Q:G2>Q-AXIS-002,eQFG6:Q-FEEL-001>G6,eG6Q:G6>Q-MEDIA-001,eAxisDSL:Q-AXIS-002>G5,eMediaDSL:Q-MEDIA-001>G5,eG5Q:G5>Q-DSL-002,eDslGen:Q-DSL-002>G7,eG7Q:G7>Q-GEN-002,eAxisRel:Q-AXIS-002>G3,eG3Q:G3>Q-REL-002,eRelDyn:Q-REL-002>G4,eG4Q:G4>Q-DYN-002,eDynGen:Q-DYN-002>Q-GEN-002,eG8Q:G8>Q-SYS-002,eSysFeel:Q-SYS-002>Q-FEEL-001,eSysAxis:Q-SYS-002>Q-AXIS-002,eSysMedia:Q-SYS-002>Q-MEDIA-001,eOrder:ORDER>Q-GEN-002,eEv:EVIDENCE>Q-SYS-002,eQDynGoalZ:Q-DYN-002>APP_FILM_GOAL_Z_ROUTE]; FILE=[Q-FEEL-001→01-十元系统/00_问题系统/Q-FEEL-001_十种感受定义与人类测量尚未形成稳定闭环.md[OK];Q-AXIS-002→01-十元系统/00_问题系统/Q-AXIS-002_五轴需要从本体判定改造成五组感受控制旋钮并重新验证.md[OK];Q-MEDIA-001→01-十元系统/00_问题系统/Q-MEDIA-001_视觉音乐角色服装等跨媒介诱发规则尚未统一成形式到感受库.md[OK];Q-DSL-002→01-十元系统/00_问题系统/Q-DSL-002_AI尚不能稳定理解和预测人的十元感受谱.md[OK];Q-GEN-002→01-十元系统/00_问题系统/Q-GEN-002_AI尚不能从目标感受谱稳定反向生成让人产生该感受的形式.md[OK];Q-REL-002→01-十元系统/00_问题系统/Q-REL-002_生克补需要改写为感受之间的增强压制补全关系并重新验证.md[OK];Q-DYN-002→01-十元系统/00_问题系统/Q-DYN-002_动态链需要从标签序列改造成时间上的感受编排模型.md[OK];Q-SYS-002→01-十元系统/00_问题系统/Q-SYS-002_每小时代理需要变成感受实验工厂但最终判断必须经过人类门禁.md[OK]]; WIKI=[G0→01-十元系统/00_问题系统/十元问题总纲.md／打开总纲;LEGACY→01-十元系统/00_问题系统/历史冻结/十元问题系统_v1.0_感受迁移前_20261007.canvas／打开 v1.0 旧问题树;APP_FILM_GOAL_Z_ROUTE→07-Codex大脑库/Agent系统/01_Agent库/AG-14_动态链Agent／AG-14 动态链;APP_FILM_GOAL_Z_ROUTE→07-Codex大脑库/Agent系统/02_目标/GOAL-Z_电影十元链分析／电影分析目标Z;APP_FILM_GOAL_Z_ROUTE→07-Codex大脑库/Agent系统/01_Agent库/AG-13_十元链Agent／AG-13 十元链;APP_FILM_GOAL_Z_ROUTE→07-Codex大脑库/Agent系统/01_Agent库/AG-11_角色Agent／AG-11 角色;APP_FILM_GOAL_Z_ROUTE→05-银矿库/电影进度台账#2026-11-25｜WATCH-031 三角克逐边复核／WATCH-031 三角克逐边复核]; URL=[]; ISSUE=[]; GROUP=[]; integrity{dupN=[],dupE=[],dangling=[]}.

### `01-十元系统/00_问题系统/历史冻结/十元问题系统_v1.0_感受迁移前_20261007.canvas`
- blob `11943397d5557a2c029c3f1b00cf19982d823474`; 37节点/41边；types{text:10,file:27}; N=[G0,G1,G2,G3,G4,G5,G6,G7,G8,Q-TEN-001,Q-AXIS-001,Q-REL-001,Q-DYN-001,Q-DSL-001,Q-VIS-001,Q-GEN-001,Q-SYS-001,Q-TEN-001.1,Q-TEN-001.2,Q-AXIS-001.1,Q-REL-001.1,Q-REL-001.2,Q-REL-001.3,Q-DYN-001.1,Q-DYN-001.2,Q-DSL-001.1,Q-DSL-001.2,Q-VIS-001.1,Q-VIS-001.2,Q-VIS-001.3,Q-VIS-001.4,Q-GEN-001.1,Q-GEN-001.2,Q-GEN-001.3,Q-SYS-001.1,Q-SYS-001.2,LEGEND]; E=[e-G0-G1:G0>G1,e-G0-G2:G0>G2,e-G0-G3:G0>G3,e-G0-G4:G0>G4,e-G0-G5:G0>G5,e-G0-G6:G0>G6,e-G0-G7:G0>G7,e-G0-G8:G0>G8,e-G1-Q-TEN-001:G1>Q-TEN-001,e-G2-Q-AXIS-001:G2>Q-AXIS-001,e-G3-Q-REL-001:G3>Q-REL-001,e-G4-Q-DYN-001:G4>Q-DYN-001,e-G5-Q-DSL-001:G5>Q-DSL-001,e-G6-Q-VIS-001:G6>Q-VIS-001,e-G7-Q-GEN-001:G7>Q-GEN-001,e-G8-Q-SYS-001:G8>Q-SYS-001,e-Q-TEN-001-Q-TEN-001.1:Q-TEN-001>Q-TEN-001.1,e-Q-TEN-001-Q-TEN-001.2:Q-TEN-001>Q-TEN-001.2,e-Q-AXIS-001-Q-AXIS-001.1:Q-AXIS-001>Q-AXIS-001.1,e-Q-REL-001-Q-REL-001.1:Q-REL-001>Q-REL-001.1,e-Q-REL-001-Q-REL-001.2:Q-REL-001>Q-REL-001.2,e-Q-REL-001-Q-REL-001.3:Q-REL-001>Q-REL-001.3,e-Q-DYN-001-Q-DYN-001.1:Q-DYN-001>Q-DYN-001.1,e-Q-DYN-001-Q-DYN-001.2:Q-DYN-001>Q-DYN-001.2,e-Q-DSL-001-Q-DSL-001.1:Q-DSL-001>Q-DSL-001.1,e-Q-DSL-001-Q-DSL-001.2:Q-DSL-001>Q-DSL-001.2,e-Q-VIS-001-Q-VIS-001.1:Q-VIS-001>Q-VIS-001.1,e-Q-VIS-001-Q-VIS-001.2:Q-VIS-001>Q-VIS-001.2,e-Q-VIS-001-Q-VIS-001.3:Q-VIS-001>Q-VIS-001.3,e-Q-VIS-001-Q-VIS-001.4:Q-VIS-001>Q-VIS-001.4,e-Q-GEN-001-Q-GEN-001.1:Q-GEN-001>Q-GEN-001.1,e-Q-GEN-001-Q-GEN-001.2:Q-GEN-001>Q-GEN-001.2,e-Q-GEN-001-Q-GEN-001.3:Q-GEN-001>Q-GEN-001.3,e-Q-SYS-001-Q-SYS-001.1:Q-SYS-001>Q-SYS-001.1,e-Q-SYS-001-Q-SYS-001.2:Q-SYS-001>Q-SYS-001.2,dep1:Q-REL-001>Q-TEN-001,dep2:Q-DYN-001>Q-REL-001,dep3:Q-DSL-001>Q-AXIS-001,dep4:Q-VIS-001>Q-REL-001,dep5:Q-GEN-001>Q-DSL-001,dep6:Q-SYS-001>Q-TEN-001]; FILE=[Q-TEN-001→01-十元系统/00_问题系统/Q-TEN-001_十元 canonical、信息卡、准度卡之间仍存在端点与版本同步债.md[OK];Q-AXIS-001→01-十元系统/00_问题系统/Q-AXIS-001_五轴理论已冻结但解释器按同对象层同核心变量判轴的统一运行门禁仍未闭环.md[OK];Q-REL-001→01-十元系统/00_问题系统/Q-REL-001_十元生克补关系尚未全部达到端点正确变量变化反事实的实证闭环.md[OK];Q-DYN-001→01-十元系统/00_问题系统/Q-DYN-001_动态链结构可用但跨题材质量评估与真实泛化尚未闭环.md[OK];Q-DSL-001→01-十元系统/00_问题系统/Q-DSL-001_自然语言到十元五轴关系 DSL 的真实外部泛化仍不足.md[OK];Q-VIS-001→01-十元系统/00_问题系统/Q-VIS-001_十元视觉化仍未形成全部十元关系动态链的可盲审闭环.md[OK];Q-GEN-001→01-十元系统/00_问题系统/Q-GEN-001_十元目前仍不能稳定转化为有趣且可看的生成结果.md[OK];Q-SYS-001→01-十元系统/00_问题系统/Q-SYS-001_十元研究与自动执行仍存在版本漂移旧定义回流和状态不同步风险.md[OK];Q-TEN-001.1→01-十元系统/00_问题系统/Q-TEN-001.1_z 与 zn 端点修正后旧生克补关系仍有冻结与历史定义债.md[OK];Q-TEN-001.2→01-十元系统/00_问题系统/Q-TEN-001.2_广义十元与各领域狭义定义仍可能被机械复制而跨层污染.md[OK];Q-AXIS-001.1→01-十元系统/00_问题系统/Q-AXIS-001.1_五轴跨领域映射仍需证明是结构迁移而不是题材词或主题词类比.md[OK];Q-REL-001.1→01-十元系统/00_问题系统/Q-REL-001.1_补关系的严格语义仍需用五轴端点重新审计.md[OK];Q-REL-001.2→01-十元系统/00_问题系统/Q-REL-001.2_25条十元关系的 T1 T2 T3 视觉与反事实实测尚未全部完成.md[OK];Q-REL-001.3→01-十元系统/00_问题系统/Q-REL-001.3_自动任务会把固定关系对子串错例如 N补X并Z 变成 N补ZN.md[OK];Q-DYN-001.1→01-十元系统/00_问题系统/Q-DYN-001.1_Dynamic Chain Evaluator R5 跨题材盲测尚未完成.md[OK];Q-DYN-001.2→01-十元系统/00_问题系统/Q-DYN-001.2_动态链仍可能把关系位置允许误写成案例里真实发生.md[OK];Q-DSL-001.1→01-十元系统/00_问题系统/Q-DSL-001.1_20k Benchmark 已暴露模板过拟合但真正 Semantic Parser 尚未完成闭环.md[OK];Q-DSL-001.2→01-十元系统/00_问题系统/Q-DSL-001.2_GPT Qwen Codex 本地模型尚未稳定读取同一十元中间表示.md[OK];Q-VIS-001.1→01-十元系统/00_问题系统/Q-VIS-001.1_除 X 外其余九元 Style Grammar 尚未全部冻结.md[OK];Q-VIS-001.2→01-十元系统/00_问题系统/Q-VIS-001.2_生克补单边视觉证明尚未全量通过.md[OK];Q-VIS-001.3→01-十元系统/00_问题系统/Q-VIS-001.3_图像审核器 R1.5 的真实盲审回归与反捷径统计尚未闭环.md[OK];Q-VIS-001.4→01-十元系统/00_问题系统/Q-VIS-001.4_Dynamic Visual Operations v1 的大规模盲测仍未完成.md[OK];Q-GEN-001.1→01-十元系统/00_问题系统/Q-GEN-001.1_十元作为自动故事发动机的中间结构仍不足.md[OK];Q-GEN-001.2→01-十元系统/00_问题系统/Q-GEN-001.2_十元到 H3 动作镜头描述词仍缺稳定编译层.md[OK];Q-GEN-001.3→01-十元系统/00_问题系统/Q-GEN-001.3_视觉到感受到十元 与 十元到视觉 两个方向仍容易混淆.md[OK];Q-SYS-001.1→01-十元系统/00_问题系统/Q-SYS-001.1_定时任务可能在未锁 relation_id 的情况下自由改写关系对子.md[OK];Q-SYS-001.2→01-十元系统/00_问题系统/Q-SYS-001.2_旧聊天 Obsidian GitHub Linear 中十元研究资产仍需统一索引与去重.md[OK]]; WIKI=[G0→01-十元系统/00_问题系统/十元问题总纲.md／打开总纲]; URL=[]; ISSUE=[]; GROUP=[]; integrity{dupN=[],dupE=[],dangling=[]}.

### `01-十元系统/03-十元准度卡/03-74思考准度卡.canvas`
- blob `3de83ff85e7ac12f8ab5ba009490613693a88326`; 4节点/1边；types{text:4}; N=[e427beddf67d6fea,3c5c3841e9b3ef91,7a99091540f0d6ec,b2245f9d174b366d]; E=[2a279d65d7709f9f:3c5c3841e9b3ef91>7a99091540f0d6ec]; FILE=[]; WIKI=[]; URL=[]; ISSUE=[]; GROUP=[]; integrity{dupN=[],dupE=[],dangling=[]}.

### `013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_64题材完全节点化总览.canvas`
- blob `f1298325f9c5ec8439dc94e8a48632b3d61f897a`; 36节点/18边；types{text:10,file:18,group:8}; N=[root,protocol,backup,A_group,A_canvas,A_md,A_list,B_group,B_canvas,B_md,B_list,C_group,C_canvas,C_md,C_list,D_group,D_canvas,D_md,D_list,E_group,E_canvas,E_md,E_list,F_group,F_canvas,F_md,F_list,G_group,G_canvas,G_md,G_list,H_group,H_canvas,H_md,H_list,coverage]; E=[e0:protocol>root,e1:root>backup,A_e1:A_canvas>A_md,A_e2:root>A_canvas,B_e1:B_canvas>B_md,B_e2:root>B_canvas,C_e1:C_canvas>C_md,C_e2:root>C_canvas,D_e1:D_canvas>D_md,D_e2:root>D_canvas,E_e1:E_canvas>E_md,E_e2:root>E_canvas,F_e1:F_canvas>F_md,F_e2:root>F_canvas,G_e1:G_canvas>G_md,G_e2:root>G_canvas,H_e1:H_canvas>H_md,H_e2:root>H_canvas]; FILE=[protocol→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/01_节点化十元重构协议.md[OK];backup→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/02_R3原版备份与R4迁移说明.md[OK];A_canvas→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_A_恋爱与关系.canvas[OK];A_md→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/A_恋爱与关系_节点化.md[OK];B_canvas→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_B_身份阶级与社会位置.canvas[OK];B_md→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/B_身份阶级与社会位置_节点化.md[OK];C_canvas→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_C_命运改写与信息优势.canvas[OK];C_md→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/C_命运改写与信息优势_节点化.md[OK];D_canvas→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_D_能力成长战斗与竞争.canvas[OK];D_md→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/D_能力成长战斗与竞争_节点化.md[OK];E_canvas→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_E_悬疑犯罪与危险.canvas[OK];E_md→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/E_悬疑犯罪与危险_节点化.md[OK];F_canvas→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_F_家庭日常与疗愈.canvas[OK];F_md→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/F_家庭日常与疗愈_节点化.md[OK];G_canvas→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_G_执念控制与危险关系.canvas[OK];G_md→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/G_执念控制与危险关系_节点化.md[OK];H_canvas→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_H_职业现实与行业.canvas[OK];H_md→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/H_职业现实与行业_节点化.md[OK]]; WIKI=[]; URL=[]; ISSUE=[]; GROUP=[A_group,B_group,C_group,D_group,E_group,F_group,G_group,H_group]; integrity{dupN=[],dupE=[],dangling=[]}.

### `013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_A_恋爱与关系.canvas`
- blob `5aa20d7aa9e4307332be4086caf4db859c4a00cf`; 106节点/89边；types{group:8,text:97,file:1}; N=[A0g,A1g,A2g,A3g,A4g,A5g,A6g,A7g,Ar,Am,A04,A05,A08,A09,A0a,A0b,A23,A25,A26,A27,A01,A02,A03,A06,A07,A20,A21,A22,A00,A24,A32,A35,A36,A39,A3a,A3b,A15,A19,A1a,A30,A31,A33,A34,A37,A38,A10,A11,A12,A13,A14,A16,A17,A18,A1b,A48,A4a,A4b,A61,A62,A63,A65,A66,A67,A41,A45,A46,A49,A60,A64,A68,A69,A6a,A6b,A28,A29,A2a,A2b,A40,A42,A43,A44,A47,A70,A71,A72,A73,A74,A75,A76,A77,A78,A52,A53,A55,A56,A59,A5a,A5b,A79,A7a,A7b,A50,A51,A54,A57,A58]; E=[A0:Ar>Am,A0e0:A00>A01,A0e1:A01>A02,A0e2:A02>A03,A0e3:A03>A04,A0e4:A04>A05,A0e5:A05>A06,A0e6:A06>A07,A0e7:A07>A08,A0e8:A08>A09,A0e9:A09>A0a,A0e10:A0a>A0b,A1e0:A10>A11,A1e1:A11>A12,A1e2:A12>A13,A1e3:A13>A14,A1e4:A14>A15,A1e5:A15>A16,A1e6:A16>A17,A1e7:A17>A18,A1e8:A18>A19,A1e9:A19>A1a,A1e10:A1a>A1b,A2e0:A20>A21,A2e1:A21>A22,A2e2:A22>A23,A2e3:A23>A24,A2e4:A24>A25,A2e5:A25>A26,A2e6:A26>A27,A2e7:A27>A28,A2e8:A28>A29,A2e9:A29>A2a,A2e10:A2a>A2b,A3e0:A30>A31,A3e1:A31>A32,A3e2:A32>A33,A3e3:A33>A34,A3e4:A34>A35,A3e5:A35>A36,A3e6:A36>A37,A3e7:A37>A38,A3e8:A38>A39,A3e9:A39>A3a,A3e10:A3a>A3b,A4e0:A40>A41,A4e1:A41>A42,A4e2:A42>A43,A4e3:A43>A44,A4e4:A44>A45,A4e5:A45>A46,A4e6:A46>A47,A4e7:A47>A48,A4e8:A48>A49,A4e9:A49>A4a,A4e10:A4a>A4b,A5e0:A50>A51,A5e1:A51>A52,A5e2:A52>A53,A5e3:A53>A54,A5e4:A54>A55,A5e5:A55>A56,A5e6:A56>A57,A5e7:A57>A58,A5e8:A58>A59,A5e9:A59>A5a,A5e10:A5a>A5b,A6e0:A60>A61,A6e1:A61>A62,A6e2:A62>A63,A6e3:A63>A64,A6e4:A64>A65,A6e5:A65>A66,A6e6:A66>A67,A6e7:A67>A68,A6e8:A68>A69,A6e9:A69>A6a,A6e10:A6a>A6b,A7e0:A70>A71,A7e1:A71>A72,A7e2:A72>A73,A7e3:A73>A74,A7e4:A74>A75,A7e5:A75>A76,A7e6:A76>A77,A7e7:A77>A78,A7e8:A78>A79,A7e9:A79>A7a,A7e10:A7a>A7b]; FILE=[Am→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/A_恋爱与关系_节点化.md[OK]]; WIKI=[]; URL=[]; ISSUE=[]; GROUP=[A0g,A1g,A2g,A3g,A4g,A5g,A6g,A7g]; integrity{dupN=[],dupE=[],dangling=[]}.

### `013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_B_身份阶级与社会位置_视觉总览.canvas`
- blob `d10ff3f3e223a31089ced45c61cc75411c48fe70`; 18节点/12边；types{text:16,file:2}; N=[hdr,md,detail,wood,fire,earth,metal,water,b01,b02,b03,b04,b05,b06,b07,b08,rule,cross]; E=[e_hdr_wood:hdr>wood,e_hdr_fire:hdr>fire,e_hdr_earth:hdr>earth,e_hdr_metal:hdr>metal,e_hdr_water:hdr>water,wood_b01:wood>b01,fire_b01:fire>b01,earth_b01:earth>b01,metal_b01:metal>b01,water_b01:water>b01,hdr_md:hdr>md,hdr_detail:md>detail]; FILE=[md→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/B_身份阶级与社会位置_节点化.md[OK];detail→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_B_身份阶级与社会位置.canvas[OK]]; WIKI=[]; URL=[]; ISSUE=[]; GROUP=[]; integrity{dupN=[],dupE=[],dangling=[]}.

### `013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_B_身份阶级与社会位置.canvas`
- blob `ebdfdd0c1b170d3a3fe75fd005a913a57c220fbf`; 107节点/0边；types{text:98,file:1,group:8}; N=[Br,Bm,Bnote,B0g,B00,B01,B02,B03,B04,B05,B06,B07,B08,B09,B0a,B0b,B1g,B10,B11,B12,B13,B14,B15,B16,B17,B18,B19,B1a,B1b,B2g,B20,B21,B22,B23,B24,B25,B26,B27,B28,B29,B2a,B2b,B3g,B30,B31,B32,B33,B34,B35,B36,B37,B38,B39,B3a,B3b,B4g,B40,B41,B42,B43,B44,B45,B46,B47,B48,B49,B4a,B4b,B5g,B50,B51,B52,B53,B54,B55,B56,B57,B58,B59,B5a,B5b,B6g,B60,B61,B62,B63,B64,B65,B66,B67,B68,B69,B6a,B6b,B7g,B70,B71,B72,B73,B74,B75,B76,B77,B78,B79,B7a,B7b]; E=[]; FILE=[Bm→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/B_身份阶级与社会位置_节点化.md[OK]]; WIKI=[]; URL=[]; ISSUE=[]; GROUP=[B0g,B1g,B2g,B3g,B4g,B5g,B6g,B7g]; integrity{dupN=[],dupE=[],dangling=[]}.

### `013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_C_命运改写与信息优势.canvas`
- blob `3425dbebdda6c66898a1113054fc5007a1ea4108`; 106节点/89边；types{text:97,file:1,group:8}; N=[Cr,Cm,C0g,C00,C01,C02,C03,C04,C05,C06,C07,C08,C09,C0a,C0b,C1g,C10,C11,C12,C13,C14,C15,C16,C17,C18,C19,C1a,C1b,C2g,C20,C21,C22,C23,C24,C25,C26,C27,C28,C29,C2a,C2b,C3g,C30,C31,C32,C33,C34,C35,C36,C37,C38,C39,C3a,C3b,C4g,C40,C41,C42,C43,C44,C45,C46,C47,C48,C49,C4a,C4b,C5g,C50,C51,C52,C53,C54,C55,C56,C57,C58,C59,C5a,C5b,C6g,C60,C61,C62,C63,C64,C65,C66,C67,C68,C69,C6a,C6b,C7g,C70,C71,C72,C73,C74,C75,C76,C77,C78,C79,C7a,C7b]; E=[C0:Cr>Cm,C0e0:C00>C01,C0e1:C01>C02,C0e2:C02>C03,C0e3:C03>C04,C0e4:C04>C05,C0e5:C05>C06,C0e6:C06>C07,C0e7:C07>C08,C0e8:C08>C09,C0e9:C09>C0a,C0e10:C0a>C0b,C1e0:C10>C11,C1e1:C11>C12,C1e2:C12>C13,C1e3:C13>C14,C1e4:C14>C15,C1e5:C15>C16,C1e6:C16>C17,C1e7:C17>C18,C1e8:C18>C19,C1e9:C19>C1a,C1e10:C1a>C1b,C2e0:C20>C21,C2e1:C21>C22,C2e2:C22>C23,C2e3:C23>C24,C2e4:C24>C25,C2e5:C25>C26,C2e6:C26>C27,C2e7:C27>C28,C2e8:C28>C29,C2e9:C29>C2a,C2e10:C2a>C2b,C3e0:C30>C31,C3e1:C31>C32,C3e2:C32>C33,C3e3:C33>C34,C3e4:C34>C35,C3e5:C35>C36,C3e6:C36>C37,C3e7:C37>C38,C3e8:C38>C39,C3e9:C39>C3a,C3e10:C3a>C3b,C4e0:C40>C41,C4e1:C41>C42,C4e2:C42>C43,C4e3:C43>C44,C4e4:C44>C45,C4e5:C45>C46,C4e6:C46>C47,C4e7:C47>C48,C4e8:C48>C49,C4e9:C49>C4a,C4e10:C4a>C4b,C5e0:C50>C51,C5e1:C51>C52,C5e2:C52>C53,C5e3:C53>C54,C5e4:C54>C55,C5e5:C55>C56,C5e6:C56>C57,C5e7:C57>C58,C5e8:C58>C59,C5e9:C59>C5a,C5e10:C5a>C5b,C6e0:C60>C61,C6e1:C61>C62,C6e2:C62>C63,C6e3:C63>C64,C6e4:C64>C65,C6e5:C65>C66,C6e6:C66>C67,C6e7:C67>C68,C6e8:C68>C69,C6e9:C69>C6a,C6e10:C6a>C6b,C7e0:C70>C71,C7e1:C71>C72,C7e2:C72>C73,C7e3:C73>C74,C7e4:C74>C75,C7e5:C75>C76,C7e6:C76>C77,C7e7:C77>C78,C7e8:C78>C79,C7e9:C79>C7a,C7e10:C7a>C7b]; FILE=[Cm→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/C_命运改写与信息优势_节点化.md[OK]]; WIKI=[]; URL=[]; ISSUE=[]; GROUP=[C0g,C1g,C2g,C3g,C4g,C5g,C6g,C7g]; integrity{dupN=[],dupE=[],dangling=[]}.
<!-- CANVAS-V4-FULL-BATCH-01-END -->

## Canvas V4 全量定位批次｜R06-A20-02（blob 013–025/374）
<!-- CANVAS-V4-FULL-BATCH-02-BEGIN -->
物理清单解析456/456路径、374唯一blob；本批唯一blob 13；覆盖精确路径 13；读取/解析失败 0。同blob多路径逐一保留，不合并身份；节点、边只按原始结构记录。

### blob `372accb571d9bcecc48a9c81f1df39706fbe6c9d`
- PATH=[013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_D_能力成长战斗与竞争.canvas]; 106节点/89边；types{text:97,file:1,group:8}; N=[Dr,Dm,D0g,D00,D01,D02,D03,D04,D05,D06,D07,D08,D09,D0a,D0b,D1g,D10,D11,D12,D13,D14,D15,D16,D17,D18,D19,D1a,D1b,D2g,D20,D21,D22,D23,D24,D25,D26,D27,D28,D29,D2a,D2b,D3g,D30,D31,D32,D33,D34,D35,D36,D37,D38,D39,D3a,D3b,D4g,D40,D41,D42,D43,D44,D45,D46,D47,D48,D49,D4a,D4b,D5g,D50,D51,D52,D53,D54,D55,D56,D57,D58,D59,D5a,D5b,D6g,D60,D61,D62,D63,D64,D65,D66,D67,D68,D69,D6a,D6b,D7g,D70,D71,D72,D73,D74,D75,D76,D77,D78,D79,D7a,D7b]; E=[D0:Dr>Dm,D0e0:D00>D01,D0e1:D01>D02,D0e2:D02>D03,D0e3:D03>D04,D0e4:D04>D05,D0e5:D05>D06,D0e6:D06>D07,D0e7:D07>D08,D0e8:D08>D09,D0e9:D09>D0a,D0e10:D0a>D0b,D1e0:D10>D11,D1e1:D11>D12,D1e2:D12>D13,D1e3:D13>D14,D1e4:D14>D15,D1e5:D15>D16,D1e6:D16>D17,D1e7:D17>D18,D1e8:D18>D19,D1e9:D19>D1a,D1e10:D1a>D1b,D2e0:D20>D21,D2e1:D21>D22,D2e2:D22>D23,D2e3:D23>D24,D2e4:D24>D25,D2e5:D25>D26,D2e6:D26>D27,D2e7:D27>D28,D2e8:D28>D29,D2e9:D29>D2a,D2e10:D2a>D2b,D3e0:D30>D31,D3e1:D31>D32,D3e2:D32>D33,D3e3:D33>D34,D3e4:D34>D35,D3e5:D35>D36,D3e6:D36>D37,D3e7:D37>D38,D3e8:D38>D39,D3e9:D39>D3a,D3e10:D3a>D3b,D4e0:D40>D41,D4e1:D41>D42,D4e2:D42>D43,D4e3:D43>D44,D4e4:D44>D45,D4e5:D45>D46,D4e6:D46>D47,D4e7:D47>D48,D4e8:D48>D49,D4e9:D49>D4a,D4e10:D4a>D4b,D5e0:D50>D51,D5e1:D51>D52,D5e2:D52>D53,D5e3:D53>D54,D5e4:D54>D55,D5e5:D55>D56,D5e6:D56>D57,D5e7:D57>D58,D5e8:D58>D59,D5e9:D59>D5a,D5e10:D5a>D5b,D6e0:D60>D61,D6e1:D61>D62,D6e2:D62>D63,D6e3:D63>D64,D6e4:D64>D65,D6e5:D65>D66,D6e6:D66>D67,D6e7:D67>D68,D6e8:D68>D69,D6e9:D69>D6a,D6e10:D6a>D6b,D7e0:D70>D71,D7e1:D71>D72,D7e2:D72>D73,D7e3:D73>D74,D7e4:D74>D75,D7e5:D75>D76,D7e6:D76>D77,D7e7:D77>D78,D7e8:D78>D79,D7e9:D79>D7a,D7e10:D7a>D7b]; FILE=[Dm→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/D_能力成长战斗与竞争_节点化.md]; WIKI=[]; MD=[]; URL=[]; ISSUE=[]; GROUP=[D0g,D1g,D2g,D3g,D4g,D5g,D6g,D7g]; integrity{dupN=[],dupE=[],dangling=[]}.

### blob `69d32591ff80451ecff7867f021866343ac33e04`
- PATH=[013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_E_悬疑犯罪与危险.canvas]; 106节点/89边；types{text:97,file:1,group:8}; N=[Er,Em,E0g,E00,E01,E02,E03,E04,E05,E06,E07,E08,E09,E0a,E0b,E1g,E10,E11,E12,E13,E14,E15,E16,E17,E18,E19,E1a,E1b,E2g,E20,E21,E22,E23,E24,E25,E26,E27,E28,E29,E2a,E2b,E3g,E30,E31,E32,E33,E34,E35,E36,E37,E38,E39,E3a,E3b,E4g,E40,E41,E42,E43,E44,E45,E46,E47,E48,E49,E4a,E4b,E5g,E50,E51,E52,E53,E54,E55,E56,E57,E58,E59,E5a,E5b,E6g,E60,E61,E62,E63,E64,E65,E66,E67,E68,E69,E6a,E6b,E7g,E70,E71,E72,E73,E74,E75,E76,E77,E78,E79,E7a,E7b]; E=[E0:Er>Em,E0e0:E00>E01,E0e1:E01>E02,E0e2:E02>E03,E0e3:E03>E04,E0e4:E04>E05,E0e5:E05>E06,E0e6:E06>E07,E0e7:E07>E08,E0e8:E08>E09,E0e9:E09>E0a,E0e10:E0a>E0b,E1e0:E10>E11,E1e1:E11>E12,E1e2:E12>E13,E1e3:E13>E14,E1e4:E14>E15,E1e5:E15>E16,E1e6:E16>E17,E1e7:E17>E18,E1e8:E18>E19,E1e9:E19>E1a,E1e10:E1a>E1b,E2e0:E20>E21,E2e1:E21>E22,E2e2:E22>E23,E2e3:E23>E24,E2e4:E24>E25,E2e5:E25>E26,E2e6:E26>E27,E2e7:E27>E28,E2e8:E28>E29,E2e9:E29>E2a,E2e10:E2a>E2b,E3e0:E30>E31,E3e1:E31>E32,E3e2:E32>E33,E3e3:E33>E34,E3e4:E34>E35,E3e5:E35>E36,E3e6:E36>E37,E3e7:E37>E38,E3e8:E38>E39,E3e9:E39>E3a,E3e10:E3a>E3b,E4e0:E40>E41,E4e1:E41>E42,E4e2:E42>E43,E4e3:E43>E44,E4e4:E44>E45,E4e5:E45>E46,E4e6:E46>E47,E4e7:E47>E48,E4e8:E48>E49,E4e9:E49>E4a,E4e10:E4a>E4b,E5e0:E50>E51,E5e1:E51>E52,E5e2:E52>E53,E5e3:E53>E54,E5e4:E54>E55,E5e5:E55>E56,E5e6:E56>E57,E5e7:E57>E58,E5e8:E58>E59,E5e9:E59>E5a,E5e10:E5a>E5b,E6e0:E60>E61,E6e1:E61>E62,E6e2:E62>E63,E6e3:E63>E64,E6e4:E64>E65,E6e5:E65>E66,E6e6:E66>E67,E6e7:E67>E68,E6e8:E68>E69,E6e9:E69>E6a,E6e10:E6a>E6b,E7e0:E70>E71,E7e1:E71>E72,E7e2:E72>E73,E7e3:E73>E74,E7e4:E74>E75,E7e5:E75>E76,E7e6:E76>E77,E7e7:E77>E78,E7e8:E78>E79,E7e9:E79>E7a,E7e10:E7a>E7b]; FILE=[Em→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/E_悬疑犯罪与危险_节点化.md]; WIKI=[]; MD=[]; URL=[]; ISSUE=[]; GROUP=[E0g,E1g,E2g,E3g,E4g,E5g,E6g,E7g]; integrity{dupN=[],dupE=[],dangling=[]}.

### blob `321cdc66df5b38b46d9008f2cd0079e99c14a8e9`
- PATH=[013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_F_家庭日常与疗愈.canvas]; 106节点/89边；types{text:97,file:1,group:8}; N=[Fr,Fm,F0g,F00,F01,F02,F03,F04,F05,F06,F07,F08,F09,F0a,F0b,F1g,F10,F11,F12,F13,F14,F15,F16,F17,F18,F19,F1a,F1b,F2g,F20,F21,F22,F23,F24,F25,F26,F27,F28,F29,F2a,F2b,F3g,F30,F31,F32,F33,F34,F35,F36,F37,F38,F39,F3a,F3b,F4g,F40,F41,F42,F43,F44,F45,F46,F47,F48,F49,F4a,F4b,F5g,F50,F51,F52,F53,F54,F55,F56,F57,F58,F59,F5a,F5b,F6g,F60,F61,F62,F63,F64,F65,F66,F67,F68,F69,F6a,F6b,F7g,F70,F71,F72,F73,F74,F75,F76,F77,F78,F79,F7a,F7b]; E=[F0:Fr>Fm,F0e0:F00>F01,F0e1:F01>F02,F0e2:F02>F03,F0e3:F03>F04,F0e4:F04>F05,F0e5:F05>F06,F0e6:F06>F07,F0e7:F07>F08,F0e8:F08>F09,F0e9:F09>F0a,F0e10:F0a>F0b,F1e0:F10>F11,F1e1:F11>F12,F1e2:F12>F13,F1e3:F13>F14,F1e4:F14>F15,F1e5:F15>F16,F1e6:F16>F17,F1e7:F17>F18,F1e8:F18>F19,F1e9:F19>F1a,F1e10:F1a>F1b,F2e0:F20>F21,F2e1:F21>F22,F2e2:F22>F23,F2e3:F23>F24,F2e4:F24>F25,F2e5:F25>F26,F2e6:F26>F27,F2e7:F27>F28,F2e8:F28>F29,F2e9:F29>F2a,F2e10:F2a>F2b,F3e0:F30>F31,F3e1:F31>F32,F3e2:F32>F33,F3e3:F33>F34,F3e4:F34>F35,F3e5:F35>F36,F3e6:F36>F37,F3e7:F37>F38,F3e8:F38>F39,F3e9:F39>F3a,F3e10:F3a>F3b,F4e0:F40>F41,F4e1:F41>F42,F4e2:F42>F43,F4e3:F43>F44,F4e4:F44>F45,F4e5:F45>F46,F4e6:F46>F47,F4e7:F47>F48,F4e8:F48>F49,F4e9:F49>F4a,F4e10:F4a>F4b,F5e0:F50>F51,F5e1:F51>F52,F5e2:F52>F53,F5e3:F53>F54,F5e4:F54>F55,F5e5:F55>F56,F5e6:F56>F57,F5e7:F57>F58,F5e8:F58>F59,F5e9:F59>F5a,F5e10:F5a>F5b,F6e0:F60>F61,F6e1:F61>F62,F6e2:F62>F63,F6e3:F63>F64,F6e4:F64>F65,F6e5:F65>F66,F6e6:F66>F67,F6e7:F67>F68,F6e8:F68>F69,F6e9:F69>F6a,F6e10:F6a>F6b,F7e0:F70>F71,F7e1:F71>F72,F7e2:F72>F73,F7e3:F73>F74,F7e4:F74>F75,F7e5:F75>F76,F7e6:F76>F77,F7e7:F77>F78,F7e8:F78>F79,F7e9:F79>F7a,F7e10:F7a>F7b]; FILE=[Fm→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/F_家庭日常与疗愈_节点化.md]; WIKI=[]; MD=[]; URL=[]; ISSUE=[]; GROUP=[F0g,F1g,F2g,F3g,F4g,F5g,F6g,F7g]; integrity{dupN=[],dupE=[],dangling=[]}.

### blob `e12eb5182e6d25ba5f44571da8ea9a2c8c3ead4f`
- PATH=[013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_G_执念控制与危险关系.canvas]; 106节点/89边；types{text:97,file:1,group:8}; N=[Gr,Gm,G0g,G00,G01,G02,G03,G04,G05,G06,G07,G08,G09,G0a,G0b,G1g,G10,G11,G12,G13,G14,G15,G16,G17,G18,G19,G1a,G1b,G2g,G20,G21,G22,G23,G24,G25,G26,G27,G28,G29,G2a,G2b,G3g,G30,G31,G32,G33,G34,G35,G36,G37,G38,G39,G3a,G3b,G4g,G40,G41,G42,G43,G44,G45,G46,G47,G48,G49,G4a,G4b,G5g,G50,G51,G52,G53,G54,G55,G56,G57,G58,G59,G5a,G5b,G6g,G60,G61,G62,G63,G64,G65,G66,G67,G68,G69,G6a,G6b,G7g,G70,G71,G72,G73,G74,G75,G76,G77,G78,G79,G7a,G7b]; E=[G0:Gr>Gm,G0e0:G00>G01,G0e1:G01>G02,G0e2:G02>G03,G0e3:G03>G04,G0e4:G04>G05,G0e5:G05>G06,G0e6:G06>G07,G0e7:G07>G08,G0e8:G08>G09,G0e9:G09>G0a,G0e10:G0a>G0b,G1e0:G10>G11,G1e1:G11>G12,G1e2:G12>G13,G1e3:G13>G14,G1e4:G14>G15,G1e5:G15>G16,G1e6:G16>G17,G1e7:G17>G18,G1e8:G18>G19,G1e9:G19>G1a,G1e10:G1a>G1b,G2e0:G20>G21,G2e1:G21>G22,G2e2:G22>G23,G2e3:G23>G24,G2e4:G24>G25,G2e5:G25>G26,G2e6:G26>G27,G2e7:G27>G28,G2e8:G28>G29,G2e9:G29>G2a,G2e10:G2a>G2b,G3e0:G30>G31,G3e1:G31>G32,G3e2:G32>G33,G3e3:G33>G34,G3e4:G34>G35,G3e5:G35>G36,G3e6:G36>G37,G3e7:G37>G38,G3e8:G38>G39,G3e9:G39>G3a,G3e10:G3a>G3b,G4e0:G40>G41,G4e1:G41>G42,G4e2:G42>G43,G4e3:G43>G44,G4e4:G44>G45,G4e5:G45>G46,G4e6:G46>G47,G4e7:G47>G48,G4e8:G48>G49,G4e9:G49>G4a,G4e10:G4a>G4b,G5e0:G50>G51,G5e1:G51>G52,G5e2:G52>G53,G5e3:G53>G54,G5e4:G54>G55,G5e5:G55>G56,G5e6:G56>G57,G5e7:G57>G58,G5e8:G58>G59,G5e9:G59>G5a,G5e10:G5a>G5b,G6e0:G60>G61,G6e1:G61>G62,G6e2:G62>G63,G6e3:G63>G64,G6e4:G64>G65,G6e5:G65>G66,G6e6:G66>G67,G6e7:G67>G68,G6e8:G68>G69,G6e9:G69>G6a,G6e10:G6a>G6b,G7e0:G70>G71,G7e1:G71>G72,G7e2:G72>G73,G7e3:G73>G74,G7e4:G74>G75,G7e5:G75>G76,G7e6:G76>G77,G7e7:G77>G78,G7e8:G78>G79,G7e9:G79>G7a,G7e10:G7a>G7b]; FILE=[Gm→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/G_执念控制与危险关系_节点化.md]; WIKI=[]; MD=[]; URL=[]; ISSUE=[]; GROUP=[G0g,G1g,G2g,G3g,G4g,G5g,G6g,G7g]; integrity{dupN=[],dupE=[],dangling=[]}.

### blob `a969273adfb2c632c5b4fe3e36cc6a0f382fe8c3`
- PATH=[013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/R4_H_职业现实与行业.canvas]; 106节点/89边；types{text:97,file:1,group:8}; N=[Hr,Hm,H0g,H00,H01,H02,H03,H04,H05,H06,H07,H08,H09,H0a,H0b,H1g,H10,H11,H12,H13,H14,H15,H16,H17,H18,H19,H1a,H1b,H2g,H20,H21,H22,H23,H24,H25,H26,H27,H28,H29,H2a,H2b,H3g,H30,H31,H32,H33,H34,H35,H36,H37,H38,H39,H3a,H3b,H4g,H40,H41,H42,H43,H44,H45,H46,H47,H48,H49,H4a,H4b,H5g,H50,H51,H52,H53,H54,H55,H56,H57,H58,H59,H5a,H5b,H6g,H60,H61,H62,H63,H64,H65,H66,H67,H68,H69,H6a,H6b,H7g,H70,H71,H72,H73,H74,H75,H76,H77,H78,H79,H7a,H7b]; E=[H0:Hr>Hm,H0e0:H00>H01,H0e1:H01>H02,H0e2:H02>H03,H0e3:H03>H04,H0e4:H04>H05,H0e5:H05>H06,H0e6:H06>H07,H0e7:H07>H08,H0e8:H08>H09,H0e9:H09>H0a,H0e10:H0a>H0b,H1e0:H10>H11,H1e1:H11>H12,H1e2:H12>H13,H1e3:H13>H14,H1e4:H14>H15,H1e5:H15>H16,H1e6:H16>H17,H1e7:H17>H18,H1e8:H18>H19,H1e9:H19>H1a,H1e10:H1a>H1b,H2e0:H20>H21,H2e1:H21>H22,H2e2:H22>H23,H2e3:H23>H24,H2e4:H24>H25,H2e5:H25>H26,H2e6:H26>H27,H2e7:H27>H28,H2e8:H28>H29,H2e9:H29>H2a,H2e10:H2a>H2b,H3e0:H30>H31,H3e1:H31>H32,H3e2:H32>H33,H3e3:H33>H34,H3e4:H34>H35,H3e5:H35>H36,H3e6:H36>H37,H3e7:H37>H38,H3e8:H38>H39,H3e9:H39>H3a,H3e10:H3a>H3b,H4e0:H40>H41,H4e1:H41>H42,H4e2:H42>H43,H4e3:H43>H44,H4e4:H44>H45,H4e5:H45>H46,H4e6:H46>H47,H4e7:H47>H48,H4e8:H48>H49,H4e9:H49>H4a,H4e10:H4a>H4b,H5e0:H50>H51,H5e1:H51>H52,H5e2:H52>H53,H5e3:H53>H54,H5e4:H54>H55,H5e5:H55>H56,H5e6:H56>H57,H5e7:H57>H58,H5e8:H58>H59,H5e9:H59>H5a,H5e10:H5a>H5b,H6e0:H60>H61,H6e1:H61>H62,H6e2:H62>H63,H6e3:H63>H64,H6e4:H64>H65,H6e5:H65>H66,H6e6:H66>H67,H6e7:H67>H68,H6e8:H68>H69,H6e9:H69>H6a,H6e10:H6a>H6b,H7e0:H70>H71,H7e1:H71>H72,H7e2:H72>H73,H7e3:H73>H74,H7e4:H74>H75,H7e5:H75>H76,H7e6:H76>H77,H7e7:H77>H78,H7e8:H78>H79,H7e9:H79>H7a,H7e10:H7a>H7b]; FILE=[Hm→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/28_64题材完全节点化重构/H_职业现实与行业_节点化.md]; WIKI=[]; MD=[]; URL=[]; ISSUE=[]; GROUP=[H0g,H1g,H2g,H3g,H4g,H5g,H6g,H7g]; integrity{dupN=[],dupE=[],dangling=[]}.

### blob `727ce599107c46aed8c69f223692a707bc728be3`
- PATH=[013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/韩漫题材对象行为库_十元分析总览.canvas]; 61节点/60边；types{group:4,text:30,file:27}; N=[g1,g2,g3,g4,root,index,index_a,genre,genre_a,subject,subject_a,relation,relation_a,objects,objects_a,actions,actions_a,chains,chains_a,rewards,rewards_a,generator,generator_a,platform,platform_a,speech,speech_a,state,state_a,rules,rules_a,table,table_a,subrel,subrel_a,actdyn,actdyn_a,interface,interface_a,deep,deep_a,fusion,fusion_a,themes,themes_a,relations,relations_a,length,length_a,ethics,ethics_a,audit_old,audit_old_a,audit_new,audit_new_a,template,template_a,templateA,templateA_a,gate,maint]; E=[e_root_index:root>index,e_index_card:index>index_a,pair_genre:genre>genre_a,pair_subject:subject>subject_a,pair_relation:relation>relation_a,pair_objects:objects>objects_a,pair_actions:actions>actions_a,pair_chains:chains>chains_a,pair_rewards:rewards>rewards_a,pair_generator:generator>generator_a,pair_platform:platform>platform_a,pair_speech:speech>speech_a,pair_state:state>state_a,pair_rules:rules>rules_a,pair_table:table>table_a,pair_subrel:subrel>subrel_a,pair_actdyn:actdyn>actdyn_a,pair_interface:interface>interface_a,pair_deep:deep>deep_a,pair_fusion:fusion>fusion_a,pair_themes:themes>themes_a,pair_relations:relations>relations_a,pair_length:length>length_a,pair_ethics:ethics>ethics_a,pair_audit_old:audit_old>audit_old_a,pair_audit_new:audit_new>audit_new_a,pair_template:template>template_a,pair_templateA:templateA>templateA_a,nav1:index>genre,nav2:index>rules,nav3:index>themes,nav4:index>template,w1:genre>table,w2:subject>subrel,w3:relation>subrel,w4:objects>rules,w5:actions>actdyn,w6:chains>actdyn,w7:speech>actdyn,w8:state>actdyn,w9:generator>fusion,w10:platform>ethics,w11:rewards>themes,w12:rules>table,w13:interface>rules,w14:deep>fusion,w15:table>themes,w16:subrel>relations,w17:actdyn>relations,w18:generator>length,w19:relations>gate,w20:themes>gate,w21:length>gate,w22:ethics>gate,w23:audit_new>gate,w24:gate>template,w25:template>templateA,w26:templateA>maint,w27:fusion>maint,w28:audit_old>audit_new]; FILE=[index→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/00_总控索引.md;genre→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/01_题材总库.md;subject→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/02_角色主体对象库.md;relation→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/03_关系对象库.md;objects→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/04_资源秘密场域对象库.md;actions→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/05_行为总库.md;chains→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/06_行为链母型库.md;rewards→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/07_情绪回报钩子库.md;generator→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/08_组合生成器.md;platform→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/11_平台标签与元数据层.md;speech→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/12_言语行为与微动作库.md;state→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/13_对象状态机与ID命名规范.md;rules→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/17_十元分类总纲与判定规则.md;table→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/18_64题材十元分类总表.md;subrel→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/19_主体关系对象十元分析.md;actdyn→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/20_行为与行为链十元动态分析.md;interface→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/09_十元理论映射接口.md;deep→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/23_十元深层补充与误判反证.md;fusion→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/24_原库与十元分析融合矩阵.md;themes→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/21_五大主题分类与显影分析.md;relations→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/22_十元生克补关系分析.md;length→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/15_篇幅节奏与覆盖验证.md;ethics→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/14_伦理风险与内容分级.md;audit_old→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/16_双角色10轮审计记录.md;audit_new→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/25_双角色10轮排版融合深度审计.md;template→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/10_条目模板与采矿表.md;templateA→013_AI用素材库/06B_韩漫题材对象行为库_十元分析版/10A_条目模板v1.1补充字段.md]; WIKI=[]; MD=[]; URL=[]; ISSUE=[]; GROUP=[g1,g2,g3,g4]; integrity{dupN=[],dupE=[],dangling=[]}.

### blob `ff5607f97913badf8186b4df8ddbca0e0ef55ed8`
- PATH=[02_给我用的知识凝结库/01_动态链条/00_动态链条总控_零件关系与完成度.canvas]; 50节点/25边；types{text:49,group:1}; N=[center,canonical,relation_comp,chain_core,hv,evaluator,classic,five_axis,style,relation_visual,visual_ops,auditor,dsl,world,lililong,archive,legend,topology_v1_gallery,topology_v1_intro,topology_v1_T01,topology_v1_T02,topology_v1_T03,topology_v1_T04,topology_v1_T05,topology_v1_T06,topology_v1_T07,topology_v1_T08,topology_v1_T09,topology_v1_T10,topology_v1_T11,topology_v1_T12,topology_v1_pipeline,topology_v1_five_head,topology_v1_five_classes,topology_v1_five_assignment,topology_v1_film_head,topology_v1_film_T01,topology_v1_film_T02,topology_v1_film_T03,topology_v1_film_T04,topology_v1_film_T05,topology_v1_film_T06,topology_v1_film_T07,topology_v1_film_T08,topology_v1_film_T09,topology_v1_film_T10,topology_v1_film_T11,topology_v1_film_T12,topology_v1_five_close,topology_v1_three_classes]; E=[e1:canonical>center,e2:relation_comp>center,e3:chain_core>center,e4:hv>center,e5:center>evaluator,e6:canonical>relation_comp,e7:relation_comp>chain_core,e8:classic>relation_comp,e9:center>relation_visual,e10:center>visual_ops,e11:style>visual_ops,e12:relation_visual>visual_ops,e13:visual_ops>auditor,e14:dsl>visual_ops,e15:five_axis>world,e16:center>world,e17:evaluator>lililong,e18:world>lililong,e19:lililong>archive,e20:auditor>archive,e21:archive>center,topology_v1_to_world:topology_v1_pipeline>world,topology_v1_nav_five_to_left:topology_v1_five_head>topology_v1_intro,topology_v1_nav_five_to_right:topology_v1_five_head>topology_v1_film_head,topology_v1_nav_five_to_table:topology_v1_five_head>topology_v1_five_classes]; FILE=[]; WIKI=[center→08-生克补动态链研究/README_生克补动态链研究总索引.md／研发总索引;center→08-生克补动态链研究/VERSION_动态链系列研发.yaml／机器版本状态;center→08-生克补动态链研究/DAILY_20260916-17_动态链系列研究知识包.md／9/16→17知识包;canonical→01-十元系统/动态母型.md／动态母型;canonical→01-十元系统/关系五对校验包_v0.1.md／关系五对校验包;evaluator→08-生克补动态链研究/动态链质量评估器_v1.0_20260917.md／质量评估器;classic→05-银矿库/电影进度台账#2026-11-25｜WATCH-031 三角克逐边复核／WATCH-031 三角克逐边复核;visual_ops→02_给我用的知识凝结库/01_动态链条/视觉化/README.md／Dynamic Visual Operations v1;topology_v1_pipeline→01-十元系统/动态母型;topology_v1_pipeline→01-十元系统/十元生补克表;topology_v1_pipeline→08-生克补动态链研究/README_生克补动态链研究总索引]; MD=[]; URL=[topology_v1_film_T01→https://catalog.afi.com/Catalog/MovieDetails/57224;topology_v1_film_T02→https://www.bfi.org.uk/sight-and-sound/reviews/films-charm-lies-balance-between-poetry-everyday-before-sunrise-reviewed-1995;topology_v1_film_T03→https://www.bfi.org.uk/film/52b45f51-7f3b-56e6-991d-eae1443c0e77/the-lord-of-the-rings-the-fellowship-of-the-ring;topology_v1_film_T04→https://filmsandfestivals.britishcouncil.org/projects/sliding-doors;topology_v1_film_T05→https://www.warnerbros.co.jp/home_entertainment/eul0k3fic/;topology_v1_film_T06→https://www.bfi.org.uk/sight-and-sound/reviews/marriage-story-review-noah-baumbachs-divorce-tale-has-rueful-ring-truth;topology_v1_film_T07→https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/33f14212-7925-48da-8a27-921f30e31ec1/content;topology_v1_film_T08→https://www.imdb.com/title/tt0060196/plotsummary/;topology_v1_film_T09→https://d23.com/a-to-z/incredibles-the-film/;topology_v1_film_T10→https://www.paramount.com/movies/the-godfather;topology_v1_film_T11→https://www.sonypictures.com/movies/groundhogday;topology_v1_film_T12→https://d23.com/a-to-z/prestige-the-film/]; ISSUE=[]; GROUP=[topology_v1_gallery]; integrity{dupN=[],dupE=[],dangling=[]}.

### blob `9af76a278f0f9da0478a28278d864b6dc3471fb6`
- PATH=[02_给我用的知识凝结库/01_动态链条/00_十元链电影卡片.canvas]; 118节点/55边；types{group:14,text:53,file:51}; N=[GROUP_TENYUAN_MOVIE_CASES,TENYUAN_MOVIE_CASES_INDEX,REL_MOTHER_CARD_01_DOUBLE_COMPLEMENT,REL_MOTHER_CARD_02_RECURSIVE_COMPLEMENT,REL_MOTHER_CARD_03_KE_BU_SHENG,REL_MOTHER_CARD_04_LATENT_COMPLEMENT_RELEASE,REL_MOTHER_CARD_05_DUAL_BRIDGE_LOVELETTER,REL_MOTHER_CARD_06_YOUR_NAME_RETRO_RESCUE,REL_MOTHER_CARD_07_TRUMAN_WORLD_SHELL_EXIT,TENYUAN_FILM_WATCH007_TOKYO_GODFATHERS_2003,TENYUAN_FILM_WATCH005_GROUNDHOG_DAY_1993,TENYUAN_FILM_WATCH011_MILLENNIUM_ACTRESS_SOUL_2001,TENYUAN_FILM_WATCH027_CUCKOOS_NEST_SOUL_1975,TENYUAN_FILM_WATCH026_TRAIN_TO_BUSAN_2016,TENYUAN_FILM_WATCH029_AMERICAN_PSYCHO_2000,TENYUAN_FILM_WATCH014_BEFORE_SUNRISE_1995,TENYUAN_FILM_WATCH020_DOCTOR_ZHIVAGO_1965,THEME_ZONE_TIME,THEME_ZONE_ONTOLOGY,THEME_ZONE_SPACE,TENYUAN_FILM_CAUSALITY_NOTE,THEME_ZONE_CAUSALITY,THEME_ZONE_FATE,TENYUAN_FILM_WATCH013_SHAWSHANK_REDEMPTION_1994,GROUP_FILM_CLASSIFICATION_THINKING,FILM_CLASSIFICATION_HUB_HEADER,FILM_CLASS_G_A,FILM_CLASS_A_THEME,FILM_CLASS_A_CHARACTER,FILM_CLASS_A_THEME_DUAL,FILM_CLASS_A_DUAL_LAYER,FILM_CLASS_G_B,FILM_CLASS_B_THREE,FILM_CLASS_B_TRIANGLE,FILM_CLASS_B_BRIDGE,FILM_CLASS_B_OTHER,FILM_CLASS_G_C,FILM_CLASS_C_EQUAL,FILM_CLASS_C_AGAINST,FILM_CLASS_C_ALIGN,FILM_CLASS_C_TRANSFORM,FILM_CLASS_G_D,FILM_CLASS_D_SCOPE,FILM_CLASS_D_TEST,FILM_CLASS_D_EXAMPLES,TENYUAN_FILM_WATCH004_INTERSTELLAR_2014,TENCHAIN_UNIFIED_CENTER,TENCHAIN_UNIFIED_NORTH,TENCHAIN_UNIFIED_EAST,TENCHAIN_UNIFIED_HUB,TENCHAIN_NORTH_HEAD,TENCHAIN_METHOD_L1,TENCHAIN_METHOD_L2,TENCHAIN_METHOD_L3,TENCHAIN_NORTH_STATE,TENCHAIN_NORTH_EVIDENCE,TENCHAIN_NORTH_OWNER,TENCHAIN_NORTH_LANES,TENCHAIN_NORTH_GATES,TENCHAIN_EAST_HEAD,TENCHAIN_EAST_NODE,TENCHAIN_EAST_CHAIN,TENCHAIN_EAST_AUDIT,TENCHAIN_topology_v1_T01,TENCHAIN_topology_v1_T02,TENCHAIN_topology_v1_T03,TENCHAIN_topology_v1_T04,TENCHAIN_topology_v1_T05,TENCHAIN_topology_v1_T06,TENCHAIN_topology_v1_T07,TENCHAIN_topology_v1_T08,TENCHAIN_topology_v1_T09,TENCHAIN_topology_v1_T10,TENCHAIN_topology_v1_T11,TENCHAIN_topology_v1_T12,TENCHAIN_EAST_END,TENYUAN_FILM_WATCH024_DEAD_POETS_SOCIETY_1989,TENYUAN_FILM_EDGERUNNERS_S1_AG09_2022,TENYUAN_FILM_WATCH006_PREDESTINATION_2014,TENCHAIN_MAIN_THEME_GROUP_TIME,TENCHAIN_MAIN_THEME_GROUP_ONTOLOGY,TENCHAIN_MAIN_THEME_GROUP_SPACE,TENCHAIN_MAIN_THEME_GROUP_CAUSALITY,TENCHAIN_MAIN_THEME_GROUP_FATE,TENCHAIN_MAIN_THEME_GROUP_PENDING,TENYUAN_FILM_WATCH012_BOUQUET_2021,TENYUAN_FILM_WATCH022_SPIRITED_AWAY_2001,TENYUAN_FILM_WATCH019_RASHOMON_1950,TENYUAN_NEW100_R01_INDEX,TENYUAN_NEW_R01_C25_MONSTER_2023,TENYUAN_NEW_R01_C26_A_SUN_2019,TENYUAN_NEW_R01_C27_MAY_DECEMBER_2023,TENYUAN_NEW_R01_C28_JOURNEY_WEST_2021,TENYUAN_NEW_R01_C32_NOMADLAND_2020,TENYUAN_NEW_R01_C33_PASSENGERS_NIGHT_2022,TENYUAN_NEW_R01_C30_WHEEL_FORTUNE_2021,TENYUAN_NEW_R01_C31_ONLY_RIVER_2023,TENYUAN_NEW_R01_C24_ROBOT_DREAMS_2023,TENYUAN_NEW_R01_C29_STILL_TOMORROW_2023,TENYUAN_NEW100_R02_INDEX,TENYUAN_NEW_R02_C34_HOLDOVERS_2023,TENYUAN_NEW_R02_C43_SACRED_FIG_2024,TENYUAN_NEW_R02_C36_WILD_ROBOT_2024,TENYUAN_NEW_R02_C38_DIFFERENT_MAN_2024,TENYUAN_NEW_R02_C39_SUBSTANCE_2024,TENYUAN_NEW_R02_C40_TIME_STILL_TURNS_PAGES_2023,TENYUAN_NEW_R02_C37_TEACHERS_LOUNGE_2023,TENYUAN_NEW_R02_C35_CLOSE_2022,TENYUAN_NEW_R02_C41_LAST_DANCE_2024,TENYUAN_NEW_R02_C42_HER_STORY_2024,TENYUAN_NEW_R03_C44_QUIET_GIRL_2022,TENYUAN_NEW_R03_C45_YUMA_COUNTY_2023,TENYUAN_NEW_R03_C46_THE_GUILTY_2018,TENYUAN_NEW_R03_C47_THE_FAREWELL_2019,TENYUAN_NEW_R03_C48_THE_VAST_OF_NIGHT_2019,TENYUAN_NEW_R03_C49_DROSTE_2020,TENYUAN_NEW_R03_C50_MAN_FROM_EARTH_2007,TENYUAN_NEW_R03_C51_THE_INFINITE_MAN_2014]; E=[edge_REL_MOTHER_03_to_04_LATENT_RELEASE:REL_MOTHER_CARD_03_KE_BU_SHENG>REL_MOTHER_CARD_04_LATENT_COMPLEMENT_RELEASE,edge_tenchain_hub_north:TENCHAIN_UNIFIED_HUB>TENCHAIN_UNIFIED_NORTH,edge_tenchain_hub_west:TENCHAIN_UNIFIED_HUB>GROUP_FILM_CLASSIFICATION_THINKING,edge_tenchain_hub_east:TENCHAIN_UNIFIED_HUB>TENCHAIN_UNIFIED_EAST,edge_tenchain_hub_south:TENCHAIN_UNIFIED_HUB>GROUP_TENYUAN_MOVIE_CASES,theme_index_20261105_TIME_REL_MOTHER_CARD_05_DUAL_BRIDGE_LOVELETTER:TENCHAIN_MAIN_THEME_GROUP_TIME>REL_MOTHER_CARD_05_DUAL_BRIDGE_LOVELETTER,theme_index_20261105_TIME_TENYUAN_FILM_WATCH005_GROUNDHOG_DAY_1993:TENCHAIN_MAIN_THEME_GROUP_TIME>TENYUAN_FILM_WATCH005_GROUNDHOG_DAY_1993,theme_index_20261105_TIME_TENYUAN_FILM_WATCH011_MILLENNIUM_ACTRESS_SOUL_2001:TENCHAIN_MAIN_THEME_GROUP_TIME>TENYUAN_FILM_WATCH011_MILLENNIUM_ACTRESS_SOUL_2001,theme_index_20261105_TIME_TENYUAN_FILM_WATCH014_BEFORE_SUNRISE_1995:TENCHAIN_MAIN_THEME_GROUP_TIME>TENYUAN_FILM_WATCH014_BEFORE_SUNRISE_1995,theme_index_20261105_TIME_TENYUAN_FILM_WATCH004_INTERSTELLAR_2014:TENCHAIN_MAIN_THEME_GROUP_TIME>TENYUAN_FILM_WATCH004_INTERSTELLAR_2014,theme_index_20261105_TIME_REL_MOTHER_CARD_02_RECURSIVE_COMPLEMENT:TENCHAIN_MAIN_THEME_GROUP_TIME>REL_MOTHER_CARD_02_RECURSIVE_COMPLEMENT,theme_index_20261105_ONTOLOGY_TENYUAN_FILM_WATCH029_AMERICAN_PSYCHO_2000:TENCHAIN_MAIN_THEME_GROUP_ONTOLOGY>TENYUAN_FILM_WATCH029_AMERICAN_PSYCHO_2000,theme_index_20261105_ONTOLOGY_TENYUAN_FILM_WATCH006_PREDESTINATION_2014:TENCHAIN_MAIN_THEME_GROUP_ONTOLOGY>TENYUAN_FILM_WATCH006_PREDESTINATION_2014,theme_index_20261105_TIME_REL_MOTHER_CARD_01_DOUBLE_COMPLEMENT:TENCHAIN_MAIN_THEME_GROUP_TIME>REL_MOTHER_CARD_01_DOUBLE_COMPLEMENT,theme_index_20261105_ONTOLOGY_TENYUAN_FILM_WATCH020_DOCTOR_ZHIVAGO_1965:TENCHAIN_MAIN_THEME_GROUP_ONTOLOGY>TENYUAN_FILM_WATCH020_DOCTOR_ZHIVAGO_1965,theme_index_20261105_SPACE_REL_MOTHER_CARD_07_TRUMAN_WORLD_SHELL_EXIT:TENCHAIN_MAIN_THEME_GROUP_SPACE>REL_MOTHER_CARD_07_TRUMAN_WORLD_SHELL_EXIT,theme_index_20261105_SPACE_TENYUAN_FILM_WATCH027_CUCKOOS_NEST_SOUL_1975:TENCHAIN_MAIN_THEME_GROUP_SPACE>TENYUAN_FILM_WATCH027_CUCKOOS_NEST_SOUL_1975,theme_index_20261105_FATE_REL_MOTHER_CARD_03_KE_BU_SHENG:TENCHAIN_MAIN_THEME_GROUP_FATE>REL_MOTHER_CARD_03_KE_BU_SHENG,theme_index_20261105_SPACE_TENYUAN_FILM_WATCH026_TRAIN_TO_BUSAN_2016:TENCHAIN_MAIN_THEME_GROUP_SPACE>TENYUAN_FILM_WATCH026_TRAIN_TO_BUSAN_2016,theme_index_20261105_SPACE_TENYUAN_FILM_WATCH013_SHAWSHANK_REDEMPTION_1994:TENCHAIN_MAIN_THEME_GROUP_SPACE>TENYUAN_FILM_WATCH013_SHAWSHANK_REDEMPTION_1994,theme_index_20261105_FATE_REL_MOTHER_CARD_06_YOUR_NAME_RETRO_RESCUE:TENCHAIN_MAIN_THEME_GROUP_FATE>REL_MOTHER_CARD_06_YOUR_NAME_RETRO_RESCUE,theme_index_20261105_FATE_TENYUAN_FILM_EDGERUNNERS_S1_AG09_2022:TENCHAIN_MAIN_THEME_GROUP_FATE>TENYUAN_FILM_EDGERUNNERS_S1_AG09_2022,theme_index_20261105_FATE_TENYUAN_FILM_WATCH007_TOKYO_GODFATHERS_2003:TENCHAIN_MAIN_THEME_GROUP_FATE>TENYUAN_FILM_WATCH007_TOKYO_GODFATHERS_2003,theme_index_20261105_ONTOLOGY_TENYUAN_FILM_WATCH024_DEAD_POETS_SOCIETY_1989:TENCHAIN_MAIN_THEME_GROUP_ONTOLOGY>TENYUAN_FILM_WATCH024_DEAD_POETS_SOCIETY_1989,theme_index_20261105_FATE_TENYUAN_FILM_WATCH012_BOUQUET_2021:TENCHAIN_MAIN_THEME_GROUP_FATE>TENYUAN_FILM_WATCH012_BOUQUET_2021,theme_index_20261105_ONTOLOGY_TENYUAN_FILM_WATCH022_SPIRITED_AWAY_2001:TENCHAIN_MAIN_THEME_GROUP_ONTOLOGY>TENYUAN_FILM_WATCH022_SPIRITED_AWAY_2001,theme_index_20261105_CAUSALITY_TENYUAN_FILM_WATCH019_RASHOMON_1950:TENCHAIN_MAIN_THEME_GROUP_CAUSALITY>TENYUAN_FILM_WATCH019_RASHOMON_1950,theme_index_NEW100_R01_C25:TENCHAIN_MAIN_THEME_GROUP_ONTOLOGY>TENYUAN_NEW_R01_C25_MONSTER_2023,theme_index_NEW100_R01_C26:TENCHAIN_MAIN_THEME_GROUP_ONTOLOGY>TENYUAN_NEW_R01_C26_A_SUN_2019,theme_index_NEW100_R01_C27:TENCHAIN_MAIN_THEME_GROUP_ONTOLOGY>TENYUAN_NEW_R01_C27_MAY_DECEMBER_2023,theme_index_NEW100_R01_C28:TENCHAIN_MAIN_THEME_GROUP_ONTOLOGY>TENYUAN_NEW_R01_C28_JOURNEY_WEST_2021,theme_index_NEW100_R01_C32:TENCHAIN_MAIN_THEME_GROUP_SPACE>TENYUAN_NEW_R01_C32_NOMADLAND_2020,theme_index_NEW100_R01_C33:TENCHAIN_MAIN_THEME_GROUP_TIME>TENYUAN_NEW_R01_C33_PASSENGERS_NIGHT_2022,theme_index_NEW100_R01_C30:TENCHAIN_MAIN_THEME_GROUP_CAUSALITY>TENYUAN_NEW_R01_C30_WHEEL_FORTUNE_2021,theme_index_NEW100_R01_C31:TENCHAIN_MAIN_THEME_GROUP_CAUSALITY>TENYUAN_NEW_R01_C31_ONLY_RIVER_2023,theme_index_NEW100_R01_C24:TENCHAIN_MAIN_THEME_GROUP_FATE>TENYUAN_NEW_R01_C24_ROBOT_DREAMS_2023,theme_index_NEW100_R01_C29:TENCHAIN_MAIN_THEME_GROUP_FATE>TENYUAN_NEW_R01_C29_STILL_TOMORROW_2023,theme_index_NEW100_R02_C34:TENCHAIN_MAIN_THEME_GROUP_SPACE>TENYUAN_NEW_R02_C34_HOLDOVERS_2023,theme_index_NEW100_R02_C43:TENCHAIN_MAIN_THEME_GROUP_SPACE>TENYUAN_NEW_R02_C43_SACRED_FIG_2024,theme_index_NEW100_R02_C36:TENCHAIN_MAIN_THEME_GROUP_ONTOLOGY>TENYUAN_NEW_R02_C36_WILD_ROBOT_2024,theme_index_NEW100_R02_C38:TENCHAIN_MAIN_THEME_GROUP_ONTOLOGY>TENYUAN_NEW_R02_C38_DIFFERENT_MAN_2024,theme_index_NEW100_R02_C39:TENCHAIN_MAIN_THEME_GROUP_ONTOLOGY>TENYUAN_NEW_R02_C39_SUBSTANCE_2024,theme_index_NEW100_R02_C40:TENCHAIN_MAIN_THEME_GROUP_TIME>TENYUAN_NEW_R02_C40_TIME_STILL_TURNS_PAGES_2023,theme_index_NEW100_R02_C37:TENCHAIN_MAIN_THEME_GROUP_CAUSALITY>TENYUAN_NEW_R02_C37_TEACHERS_LOUNGE_2023,theme_index_NEW100_R02_C35:TENCHAIN_MAIN_THEME_GROUP_FATE>TENYUAN_NEW_R02_C35_CLOSE_2022,theme_index_NEW100_R02_C41:TENCHAIN_MAIN_THEME_GROUP_ONTOLOGY>TENYUAN_NEW_R02_C41_LAST_DANCE_2024,theme_index_NEW100_R02_C42:TENCHAIN_MAIN_THEME_GROUP_ONTOLOGY>TENYUAN_NEW_R02_C42_HER_STORY_2024,theme_index_NEW100_R03_C44:TENCHAIN_MAIN_THEME_GROUP_FATE>TENYUAN_NEW_R03_C44_QUIET_GIRL_2022,theme_index_NEW100_R03_C45:TENCHAIN_MAIN_THEME_GROUP_CAUSALITY>TENYUAN_NEW_R03_C45_YUMA_COUNTY_2023,theme_index_NEW100_R03_C46:TENCHAIN_MAIN_THEME_GROUP_CAUSALITY>TENYUAN_NEW_R03_C46_THE_GUILTY_2018,EDGE_THEME_ONTOLOGY_C47_THE_FAREWELL_2019:THEME_ZONE_ONTOLOGY>TENYUAN_NEW_R03_C47_THE_FAREWELL_2019,EDGE_THEME_SPACE_C48_VAST_NIGHT_2019:TENCHAIN_MAIN_THEME_GROUP_SPACE>TENYUAN_NEW_R03_C48_THE_VAST_OF_NIGHT_2019,EDGE_THEME_TIME_C49_DROSTE_2020:TENCHAIN_MAIN_THEME_GROUP_TIME>TENYUAN_NEW_R03_C49_DROSTE_2020,EDGE_THEME_ONTOLOGY_C50_MAN_FROM_EARTH:THEME_ZONE_ONTOLOGY>TENYUAN_NEW_R03_C50_MAN_FROM_EARTH_2007,EDGE_THEME_ONTOLOGY_C51_INFINITE_MAN:THEME_ZONE_ONTOLOGY>TENYUAN_NEW_R03_C51_THE_INFINITE_MAN_2014]; FILE=[REL_MOTHER_CARD_01_DOUBLE_COMPLEMENT→02_给我用的知识凝结库/01_动态链条/电影卡/C01_我们一起摇太阳.md;REL_MOTHER_CARD_02_RECURSIVE_COMPLEMENT→02_给我用的知识凝结库/01_动态链条/电影卡/C02_超时空辉耀姬.md;REL_MOTHER_CARD_03_KE_BU_SHENG→02_给我用的知识凝结库/01_动态链条/电影卡/C03_钢琴家.md;REL_MOTHER_CARD_04_LATENT_COMPLEMENT_RELEASE→02_给我用的知识凝结库/01_动态链条/电影卡/C04_钢琴家_蓄补爆发子机制.md;REL_MOTHER_CARD_05_DUAL_BRIDGE_LOVELETTER→02_给我用的知识凝结库/01_动态链条/电影卡/C05_情书.md;REL_MOTHER_CARD_06_YOUR_NAME_RETRO_RESCUE→02_给我用的知识凝结库/01_动态链条/电影卡/C06_你的名字.md;REL_MOTHER_CARD_07_TRUMAN_WORLD_SHELL_EXIT→02_给我用的知识凝结库/01_动态链条/电影卡/C07_楚门的世界.md;TENYUAN_FILM_WATCH007_TOKYO_GODFATHERS_2003→02_给我用的知识凝结库/01_动态链条/电影卡/C08_东京教父.md;TENYUAN_FILM_WATCH005_GROUNDHOG_DAY_1993→02_给我用的知识凝结库/01_动态链条/电影卡/C09_土拨鼠之日.md;TENYUAN_FILM_WATCH011_MILLENNIUM_ACTRESS_SOUL_2001→02_给我用的知识凝结库/01_动态链条/电影卡/C10_千年女优.md;TENYUAN_FILM_WATCH027_CUCKOOS_NEST_SOUL_1975→02_给我用的知识凝结库/01_动态链条/电影卡/C11_飞越疯人院.md;TENYUAN_FILM_WATCH026_TRAIN_TO_BUSAN_2016→02_给我用的知识凝结库/01_动态链条/电影卡/C12_釜山行.md;TENYUAN_FILM_WATCH029_AMERICAN_PSYCHO_2000→02_给我用的知识凝结库/01_动态链条/电影卡/C13_美国精神病人.md;TENYUAN_FILM_WATCH014_BEFORE_SUNRISE_1995→02_给我用的知识凝结库/01_动态链条/电影卡/C14_爱在黎明破晓前.md;TENYUAN_FILM_WATCH020_DOCTOR_ZHIVAGO_1965→02_给我用的知识凝结库/01_动态链条/电影卡/C15_日瓦戈医生.md;TENYUAN_FILM_WATCH013_SHAWSHANK_REDEMPTION_1994→02_给我用的知识凝结库/01_动态链条/电影卡/C16_肖申克的救赎.md;TENYUAN_FILM_WATCH004_INTERSTELLAR_2014→02_给我用的知识凝结库/01_动态链条/电影卡/C17_星际穿越.md;TENYUAN_FILM_WATCH024_DEAD_POETS_SOCIETY_1989→02_给我用的知识凝结库/01_动态链条/电影卡/C18_死亡诗社.md;TENYUAN_FILM_EDGERUNNERS_S1_AG09_2022→02_给我用的知识凝结库/01_动态链条/电影卡/C19_赛博朋克边缘行者_S1.md;TENYUAN_FILM_WATCH006_PREDESTINATION_2014→02_给我用的知识凝结库/01_动态链条/电影卡/C20_前目的地.md;TENYUAN_FILM_WATCH012_BOUQUET_2021→02_给我用的知识凝结库/01_动态链条/电影卡/C21_花束般的恋爱.md;TENYUAN_FILM_WATCH022_SPIRITED_AWAY_2001→02_给我用的知识凝结库/01_动态链条/电影卡/C22_千与千寻.md;TENYUAN_FILM_WATCH019_RASHOMON_1950→02_给我用的知识凝结库/01_动态链条/电影卡/C23_罗生门.md;TENYUAN_NEW_R01_C25_MONSTER_2023→02_给我用的知识凝结库/01_动态链条/电影卡/C25_怪物.md;TENYUAN_NEW_R01_C26_A_SUN_2019→02_给我用的知识凝结库/01_动态链条/电影卡/C26_阳光普照.md;TENYUAN_NEW_R01_C27_MAY_DECEMBER_2023→02_给我用的知识凝结库/01_动态链条/电影卡/C27_五月十二月.md;TENYUAN_NEW_R01_C28_JOURNEY_WEST_2021→02_给我用的知识凝结库/01_动态链条/电影卡/C28_宇宙探索编辑部.md;TENYUAN_NEW_R01_C32_NOMADLAND_2020→02_给我用的知识凝结库/01_动态链条/电影卡/C32_无依之地.md;TENYUAN_NEW_R01_C33_PASSENGERS_NIGHT_2022→02_给我用的知识凝结库/01_动态链条/电影卡/C33_巴黎夜旅人.md;TENYUAN_NEW_R01_C30_WHEEL_FORTUNE_2021→02_给我用的知识凝结库/01_动态链条/电影卡/C30_偶然与想象.md;TENYUAN_NEW_R01_C31_ONLY_RIVER_2023→02_给我用的知识凝结库/01_动态链条/电影卡/C31_河边的错误.md;TENYUAN_NEW_R01_C24_ROBOT_DREAMS_2023→02_给我用的知识凝结库/01_动态链条/电影卡/C24_机器人之梦.md;TENYUAN_NEW_R01_C29_STILL_TOMORROW_2023→02_给我用的知识凝结库/01_动态链条/电影卡/C29_还有明天.md;TENYUAN_NEW_R02_C34_HOLDOVERS_2023→02_给我用的知识凝结库/01_动态链条/电影卡/C34_留校联盟.md;TENYUAN_NEW_R02_C43_SACRED_FIG_2024→02_给我用的知识凝结库/01_动态链条/电影卡/C43_神圣无花果之种.md;TENYUAN_NEW_R02_C36_WILD_ROBOT_2024→02_给我用的知识凝结库/01_动态链条/电影卡/C36_荒野机器人.md;TENYUAN_NEW_R02_C38_DIFFERENT_MAN_2024→02_给我用的知识凝结库/01_动态链条/电影卡/C38_不同的男人.md;TENYUAN_NEW_R02_C39_SUBSTANCE_2024→02_给我用的知识凝结库/01_动态链条/电影卡/C39_某种物质.md;TENYUAN_NEW_R02_C40_TIME_STILL_TURNS_PAGES_2023→02_给我用的知识凝结库/01_动态链条/电影卡/C40_年少日记.md;TENYUAN_NEW_R02_C37_TEACHERS_LOUNGE_2023→02_给我用的知识凝结库/01_动态链条/电影卡/C37_教师休息室.md;TENYUAN_NEW_R02_C35_CLOSE_2022→02_给我用的知识凝结库/01_动态链条/电影卡/C35_亲密.md;TENYUAN_NEW_R02_C41_LAST_DANCE_2024→02_给我用的知识凝结库/01_动态链条/电影卡/C41_破·地狱.md;TENYUAN_NEW_R02_C42_HER_STORY_2024→02_给我用的知识凝结库/01_动态链条/电影卡/C42_好东西.md;TENYUAN_NEW_R03_C44_QUIET_GIRL_2022→02_给我用的知识凝结库/01_动态链条/电影卡/C44_安静的女孩.md;TENYUAN_NEW_R03_C45_YUMA_COUNTY_2023→02_给我用的知识凝结库/01_动态链条/电影卡/C45_尤马县的最后一站.md;TENYUAN_NEW_R03_C46_THE_GUILTY_2018→02_给我用的知识凝结库/01_动态链条/电影卡/C46_罪人_2018.md;TENYUAN_NEW_R03_C47_THE_FAREWELL_2019→02_给我用的知识凝结库/01_动态链条/电影卡/C47_别告诉她_2019.md;TENYUAN_NEW_R03_C48_THE_VAST_OF_NIGHT_2019→02_给我用的知识凝结库/01_动态链条/电影卡/C48_浩瀚的夜晚_2019.md;TENYUAN_NEW_R03_C49_DROSTE_2020→02_给我用的知识凝结库/01_动态链条/电影卡/C49_超越无限两分钟_2020.md;TENYUAN_NEW_R03_C50_MAN_FROM_EARTH_2007→02_给我用的知识凝结库/01_动态链条/电影卡/C50_这个男人来自地球_2007.md;TENYUAN_NEW_R03_C51_THE_INFINITE_MAN_2014→02_给我用的知识凝结库/01_动态链条/电影卡/C51_The_Infinite_Man_2014.md]; WIKI=[TENYUAN_MOVIE_CASES_INDEX→05-银矿库/五大主题仓库/02-时间 xn+z/时间主题电影分析.canvas／现有时间主题研究Canvas（原45条研究保留）;TENYUAN_MOVIE_CASES_INDEX→00_十元链电影卡片_研究详档#CASE-WATCH012-BOUQUET-2021-USER／MD卡树/主主题索引;TENYUAN_MOVIE_CASES_INDEX→05-银矿库/电影采矿流水线_囷霜钧阿白_AG09／囷霜钧阿白主题采片链;FILM_CLASSIFICATION_HUB_HEADER→00_十元链电影卡片_研究详档#CURRENT-PRIMARY-THEME-INDEX-20261105／📖 主主题电影导航;FILM_CLASS_C_EQUAL→02_给我用的知识凝结库/01_动态链条/02_主题与人物关系分析.canvas／打开专题Canvas｜中心横纵对照;FILM_CLASS_D_EXAMPLES→00_十元链电影卡片_研究详档#CURRENT-CLASSIFICATION-20261103／→ 15片分类表;TENCHAIN_UNIFIED_HUB→02_给我用的知识凝结库/00_点这里_电影与五大主题／00_点这里_电影与五大主题.md;TENCHAIN_NORTH_HEAD→07-Codex大脑库/Agent系统/02_目标/GOAL-Z_电影十元链分析／GOAL-Z 正本;TENCHAIN_NORTH_LANES→黎黎隆项目/20_Agent系统/04_协议/STORY_TENYUAN_CROSS_VERTICAL_PROTOCOL／三级编译方法正本;TENCHAIN_MAIN_THEME_GROUP_TIME→05-银矿库/五大主题仓库/02-时间 xn+z/时间主题电影分析.canvas／时间专题Canvas（旧研究索引）;TENCHAIN_MAIN_THEME_GROUP_ONTOLOGY→05-银矿库/五大主题仓库/04-本体 zn+x/本体主题电影可视化／↗ 本体专题 Canvas;TENCHAIN_MAIN_THEME_GROUP_SPACE→05-银矿库/五大主题仓库/05-空间 x并z+n/空间主题电影可视化／↗ 空间专题 Canvas;TENCHAIN_MAIN_THEME_GROUP_CAUSALITY→05-银矿库/五大主题仓库/03-因果 zx+nx/因果主题电影可视化／↗ 因果专题 Canvas;TENCHAIN_MAIN_THEME_GROUP_FATE→05-银矿库/五大主题仓库/01-命运 xz+nz/命运主题电影可视化／↗ 命运专题 Canvas]; MD=[]; URL=[TENCHAIN_NORTH_HEAD→https://linear.app/674/issue/674-105]; ISSUE=[674-105,674-324]; GROUP=[GROUP_TENYUAN_MOVIE_CASES,THEME_ZONE_TIME,THEME_ZONE_ONTOLOGY,THEME_ZONE_SPACE,THEME_ZONE_CAUSALITY,THEME_ZONE_FATE,GROUP_FILM_CLASSIFICATION_THINKING,FILM_CLASS_G_A,FILM_CLASS_G_B,FILM_CLASS_G_C,FILM_CLASS_G_D,TENCHAIN_UNIFIED_CENTER,TENCHAIN_UNIFIED_NORTH,TENCHAIN_UNIFIED_EAST]; integrity{dupN=[],dupE=[],dangling=[]}.

### blob `4cb7478679653322482babe29fa15a38c9d80db7`
- PATH=[02_给我用的知识凝结库/01_动态链条/01_十元故事三级构成_图形横纵分幕视听.canvas]; 204节点/62边；types{group:23,text:179,file:2}; N=[G_01,intro,L1,L2,L3,create_path,study_path,G_02,topo_head,topo_T01,topo_T02,topo_T03,topo_T04,topo_T05,topo_T06,topo_T07,topo_T08,topo_T09,topo_T10,topo_T11,topo_T12,topo_footer,G_03,r3_head,r3_diagram,event_ep201,event_ep202,event_ep303,event_ep304,r3_checks,r3_caption,G_04,mapping_head,map_ep201,map_ep202,map_ep303,map_ep304,mapping_review,G_05,round_head,round_R4,round_R5,round_R6,round_R7,round_R8,round_foot,G_R4,R4_header,R4_A02-C01,R4_A02-C02,R4_A03-C03,R4_A03-C04,R4_footer,G_R5,R5_head,R5_PIANIST,R5_LOVELETTER,R5_foot,G_A_ANCESTOR_01,A_NOTE,A_MAIN_VERTICAL,A_L1,A_SYMBOL,A_COMPARE,A_CARD_31,A_CARD_33,A_CARD_35,A_CARD_BRIDGE,A_FOOTER,G_MOVIEDB_01,MOVIEDB_HEAD,MOVIEDB_MAP,MOVIEDB_NARRATIVE,MOVIEDB_VISUAL,MOVIEDB_SEARCH,MOVIEDB_FOOT,G_R6_FILM,R6_TOP,R6_FILM_0,R6_FILM_1,R6_FILM_2,DB_C1_GROUP,DB_C1_TOP,DB_C1_1,DB_C1_2,DB_C1_3,DB_C1_4,DB_C1_5,DB_C1_6,DB_C1_7,DB_C1_8,DB_C1_FOOT,DB_C2_GROUP,DB_C2_HEAD,DB_C2_MAP,DB_C2_MND,DB_C2_MG,DB_C2_FA,DB_C2_JOIN,DB_C2_FOOT,G_R7,R7_head,R7_network,R7_A01-C01,R7_A01-C02,R7_A02-C01,R7_A02-C02,R7_A02-C03,R7_A03-C01,R7_A03-C02,R7_A03-C03,R7_note,R7_bottom,DB_C3_GROUP,DB_C3_HEAD,DB_C3_MAP,DB_C3_PASS,DB_C3_NEG,DB_C3_REJECT,DB_C3_FOOT,G_R8_LIGHTHOUSE,R8_HEAD,R8_NETWORK,R8_A01-C01,R8_A01-C02,R8_A02-C01,R8_A02-C02,R8_A03-C01,R8_A03-C02,R8_CLOSE,DB_C4_GROUP,DB_C4_HEAD,DB_C4_MAP,DB_C4_C01,DB_C4_C02,DB_C4_C03,DB_C4_FA,DB_C4_FOOT,DB_C5_GROUP,DB_C5_HEAD,DB_C5_MAP,DB_C5_Q_FILM,DB_C5_Q_EVENT,DB_C5_Q_VIS,DB_C5_Q_FEEL,DB_C5_R_FILM,DB_C5_R_EVENT,DB_C5_R_VIS,DB_C5_R_FEEL,DB_C5_FOOT,L1_HEAD,L1_ENTITIES,L1_SHAPE,L1_SPECTRUM,GROUP_STEP1,L2_HEAD,L2_GRAPH,L2_SYMBOL,L2_NEGATIVE,GROUP_STEP2,L3_HEAD,A01_C01,A01_C02,A02_C01,A02_C02,A03_C01,A03_C02,L3_GATE,GROUP_STEP3,FOOT_FORWARD,FOOT_REVERSE,FILE_MAIN_CANVAS,FILE_PROTOCOL,FOOT_TOPO,FOOT_GATES,FOOT_AUDIT,GROUP_READING,GROUP_PSYCHO_BARRIER,PB_HEAD_L1,PB_HEAD_L2,PB_HEAD_L3,PB_L1_EVENTS,PB_L2_GRAPH,PB_L3_CARDS,PB_L1_FOOT,PB_L2_FOOT,PB_L3_FOOT,GROUP_RASHOMON,RA_L1_HEAD,RA_L1_EVENT,RA_L1_ENGINES,RA_L1_TOPO,RA_L1_GATE,RA_L2_HEAD,RA_L2_GRAPH,RA_L2_SYMBOL,RA_L2_ABLATE,RA_L3_HEAD,RA_L3_ACT1,RA_L3_ACT2,RA_L3_ACT3,RA_L3_VIS,RA_L3_AUDIT,CORE_TEN_YUAN_CHAIN_ENTRY]; E=[edge_l1_l2:L1>L2,edge_l2_l3:L2>L3,edge_l2_create:L2>create_path,edge_l3_study:L3>study_path,r3_event1:event_ep201>event_ep202,r3_event2:event_ep202>event_ep303,r3_event3:event_ep303>event_ep304,R4_edge_1:R4_A02-C01>R4_A02-C02,R4_edge_2:R4_A02-C02>R4_A03-C03,R4_edge_3:R4_A03-C03>R4_A03-C04,e_r5_h_p:R5_head>R5_PIANIST,e_r5_h_l:R5_head>R5_LOVELETTER,e_r5_p_f:R5_PIANIST>R5_foot,e_r5_l_f:R5_LOVELETTER>R5_foot,A_EDGE_1:A_CARD_31>A_CARD_33,A_EDGE_2:A_CARD_33>A_CARD_35,A_EDGE_3:A_CARD_35>A_CARD_BRIDGE,R7_ED_1:R7_A01-C01>R7_A01-C02,R7_ED_3:R7_A02-C01>R7_A02-C02,R7_ED_4:R7_A02-C02>R7_A02-C03,R7_ED_6:R7_A03-C01>R7_A03-C02,R7_ED_7:R7_A03-C02>R7_A03-C03,DB_C5_EDGE_1:DB_C5_Q_FILM>DB_C5_R_FILM,DB_C5_EDGE_2:DB_C5_Q_EVENT>DB_C5_R_EVENT,DB_C5_EDGE_3:DB_C5_Q_VIS>DB_C5_R_VIS,DB_C5_EDGE_4:DB_C5_Q_FEEL>DB_C5_R_FEEL,edge_L1_HEAD_L1_ENTITIES:L1_HEAD>L1_ENTITIES,edge_L1_ENTITIES_L1_SHAPE:L1_ENTITIES>L1_SHAPE,edge_L1_SHAPE_L1_SPECTRUM:L1_SHAPE>L1_SPECTRUM,edge_L2_HEAD_L2_GRAPH:L2_HEAD>L2_GRAPH,edge_L2_GRAPH_L2_SYMBOL:L2_GRAPH>L2_SYMBOL,edge_L2_SYMBOL_L2_NEGATIVE:L2_SYMBOL>L2_NEGATIVE,edge_L3_HEAD_A01_C01:L3_HEAD>A01_C01,edge_L3_HEAD_A01_C02:L3_HEAD>A01_C02,edge_A01_C01_A02_C01:A01_C01>A02_C01,edge_A02_C01_A03_C01:A02_C01>A03_C01,edge_A01_C02_A02_C02:A01_C02>A02_C02,edge_A02_C02_A03_C02:A02_C02>A03_C02,edge_FOOT_FORWARD_FOOT_REVERSE:FOOT_FORWARD>FOOT_REVERSE,edge_FOOT_TOPO_FOOT_AUDIT:FOOT_TOPO>FOOT_AUDIT,edge_PB_L1_HEAD_MAIN:PB_HEAD_L1>PB_L1_EVENTS,edge_PB_L2_HEAD_MAIN:PB_HEAD_L2>PB_L2_GRAPH,edge_PB_L3_HEAD_MAIN:PB_HEAD_L3>PB_L3_CARDS,edge_PB_L1_MAIN_FOOT:PB_L1_EVENTS>PB_L1_FOOT,edge_PB_L2_MAIN_FOOT:PB_L2_GRAPH>PB_L2_FOOT,edge_PB_L3_MAIN_FOOT:PB_L3_CARDS>PB_L3_FOOT,edge_PB_L1_TO_L2:PB_L1_EVENTS>PB_L2_GRAPH,edge_PB_L2_TO_L3:PB_L2_GRAPH>PB_L3_CARDS,edge_RA_L1_HEAD_to_RA_L1_EVENT:RA_L1_HEAD>RA_L1_EVENT,edge_RA_L1_EVENT_to_RA_L1_ENGINES:RA_L1_EVENT>RA_L1_ENGINES,edge_RA_L1_ENGINES_to_RA_L1_TOPO:RA_L1_ENGINES>RA_L1_TOPO,edge_RA_L1_TOPO_to_RA_L1_GATE:RA_L1_TOPO>RA_L1_GATE,edge_RA_L2_HEAD_to_RA_L2_GRAPH:RA_L2_HEAD>RA_L2_GRAPH,edge_RA_L2_GRAPH_to_RA_L2_SYMBOL:RA_L2_GRAPH>RA_L2_SYMBOL,edge_RA_L2_SYMBOL_to_RA_L2_ABLATE:RA_L2_SYMBOL>RA_L2_ABLATE,edge_RA_L3_HEAD_to_RA_L3_ACT1:RA_L3_HEAD>RA_L3_ACT1,edge_RA_L3_ACT1_to_RA_L3_ACT2:RA_L3_ACT1>RA_L3_ACT2,edge_RA_L3_ACT2_to_RA_L3_ACT3:RA_L3_ACT2>RA_L3_ACT3,edge_RA_L3_ACT3_to_RA_L3_VIS:RA_L3_ACT3>RA_L3_VIS,edge_RA_L3_VIS_to_RA_L3_AUDIT:RA_L3_VIS>RA_L3_AUDIT,edge_RA_L1_TOPO_to_RA_L2_GRAPH:RA_L1_TOPO>RA_L2_GRAPH,edge_RA_L2_ABLATE_to_RA_L3_VIS:RA_L2_ABLATE>RA_L3_VIS]; FILE=[FILE_MAIN_CANVAS→02_给我用的知识凝结库/01_动态链条/01_十元故事三级构成_图形横纵分幕视听.canvas;FILE_PROTOCOL→黎黎隆项目/20_Agent系统/04_协议/STORY_TENYUAN_CROSS_VERTICAL_PROTOCOL.md]; WIKI=[intro→黎黎隆项目/20_Agent系统/04_协议/STORY_TENYUAN_CROSS_VERTICAL_PROTOCOL;topo_head→02_给我用的知识凝结库/01_动态链条/00_动态链条总控_零件关系与完成度.canvas;mapping_review→黎黎隆项目/20_Agent系统/04_协议/STORY_TENYUAN_CROSS_VERTICAL_PROTOCOL;round_R6→07-Codex大脑库/skills/ten-yuan-film-analysis/SKILL／十元电影拉片Skill;round_foot→黎黎隆项目/20_Agent系统/04_协议/STORY_TENYUAN_CROSS_VERTICAL_PROTOCOL;R4_header→黎黎隆项目/20_Agent系统/04_协议/STORY_TENYUAN_CROSS_VERTICAL_PROTOCOL;A_NOTE→10-创作/二手书店的时间信封/01_任务卡/卡3-1_祖母遭遇重大困境;A_NOTE→10-创作/二手书店的时间信封/01_任务卡/卡3-3_祖父的Z与NX帮助;A_NOTE→10-创作/二手书店的时间信封/01_任务卡/卡3-5_祖母最终Z的释放;MOVIEDB_HEAD→黎黎隆项目/20_Agent系统/04_协议/STORY_TENYUAN_CROSS_VERTICAL_PROTOCOL#674-324｜现成电影分析库接入索引（USER纠偏｜2026-11-02）／唯一协议索引;R6_TOP→黎黎隆项目/20_Agent系统/04_协议/STORY_TENYUAN_CROSS_VERTICAL_PROTOCOL;DB_C1_FOOT→黎黎隆项目/20_Agent系统/04_协议/STORY_TENYUAN_CROSS_VERTICAL_PROTOCOL／原协议索引;DB_C2_FOOT→黎黎隆项目/20_Agent系统/04_协议/STORY_TENYUAN_CROSS_VERTICAL_PROTOCOL#DB-C2/5｜三源真实电影分析记录入库（2026-11-02）／原协议R2证据表;R7_head→黎黎隆项目/20_Agent系统/04_协议/STORY_TENYUAN_CROSS_VERTICAL_PROTOCOL#674-324｜R7 《时间信封》三幕八卡正向编译（2026-11-02｜创作候选）／R7文字总稿;R8_HEAD→黎黎隆项目/20_Agent系统/04_协议/STORY_TENYUAN_CROSS_VERTICAL_PROTOCOL;DB_C5_R_FEEL→黎黎隆项目/20_Agent系统/04_协议/STORY_TENYUAN_CROSS_VERTICAL_PROTOCOL／三级编译方法正本;CORE_TEN_YUAN_CHAIN_ENTRY→07-Codex大脑库/skills/ten-yuan-chain/SKILL;CORE_TEN_YUAN_CHAIN_ENTRY→02_给我用的知识凝结库/01_动态链条/00_十元链电影卡片.canvas／点击打开独立电影卡片库]; MD=[]; URL=[MOVIEDB_NARRATIVE→https://github.com/katha-ai/MovieGraphs-Dataset-CVPR2018;MOVIEDB_NARRATIVE→https://github.com/llafcode/The-Movie-Narrative-Dataset-MND;MOVIEDB_NARRATIVE→https://nlds.soe.ucsc.edu/narrativecausality;MOVIEDB_VISUAL→https://github.com/husky-helen/FilmAnnotation;MOVIEDB_VISUAL→https://movienet.github.io/;MOVIEDB_VISUAL→https://data.mendeley.com/datasets/th46h4vdwd/1;MOVIEDB_SEARCH→https://datareel.distantviewing.org/;MOVIEDB_SEARCH→https://www.kinolab.org/;DB_C1_1→https://datareel.distantviewing.org/;DB_C1_2→https://github.com/katha-ai/MovieGraphs-Dataset-CVPR2018;DB_C1_3→https://github.com/llafcode/The-Movie-Narrative-Dataset-MND;DB_C1_4→https://github.com/husky-helen/FilmAnnotation;DB_C1_5→https://www.kinolab.org/;DB_C1_6→https://movienet.github.io/;DB_C1_7→https://data.mendeley.com/datasets/th46h4vdwd/1;DB_C1_8→https://nlds.soe.ucsc.edu/narrativecausality;DB_C2_MND→https://github.com/llafcode/The-Movie-Narrative-Dataset-MND/tree/main/Scene_Classification/labels;DB_C2_MND→https://github.com/llafcode/The-Movie-Narrative-Dataset-MND/tree/main/Scene_Classification/scene_timestamps;DB_C2_MG→https://github.com/katha-ai/MovieGraphs-Dataset-CVPR2018/blob/main/py3loader_new/tutorial.ipynb;DB_C2_FA→https://github.com/husky-helen/FilmAnnotation/blob/master/forrest.xml;DB_C2_JOIN→https://github.com/katha-ai/MovieGraphs-Dataset-CVPR2018/blob/main/movies_list.txt;DB_C3_PASS→https://github.com/llafcode/The-Movie-Narrative-Dataset-MND/blob/main/Scene_Classification/labels/tt0109830_forrest%20gump.csv;DB_C3_PASS→https://github.com/katha-ai/MovieGraphs-Dataset-CVPR2018/blob/main/movies_list.txt;DB_C3_NEG→https://github.com/husky-helen/FilmAnnotation/blob/master/forrest.xml;DB_C3_REJECT→https://github.com/katha-ai/MovieGraphs-Dataset-CVPR2018/blob/main/py3loader_new/tutorial.ipynb;DB_C4_HEAD→https://openaccess.thecvf.com/content_cvpr_2018/papers/Vicol_MovieGraphs_Towards_Understanding_CVPR_2018_paper.pdf;DB_C4_C01→https://openaccess.thecvf.com/content_cvpr_2018/papers/Vicol_MovieGraphs_Towards_Understanding_CVPR_2018_paper.pdf;DB_C4_C02→https://openaccess.thecvf.com/content_cvpr_2018/papers/Vicol_MovieGraphs_Towards_Understanding_CVPR_2018_paper.pdf;DB_C4_C03→https://openaccess.thecvf.com/content_cvpr_2018/papers/Vicol_MovieGraphs_Towards_Understanding_CVPR_2018_paper.pdf;DB_C4_FA→https://github.com/husky-helen/FilmAnnotation/blob/master/forrest.xml;DB_C5_Q_FILM→https://github.com/katha-ai/MovieGraphs-Dataset-CVPR2018/blob/main/movies_list.txt;DB_C5_Q_FILM→https://github.com/llafcode/The-Movie-Narrative-Dataset-MND/tree/main/Scene_Classification/labels;DB_C5_Q_EVENT→https://openaccess.thecvf.com/content_cvpr_2018/papers/Vicol_MovieGraphs_Towards_Understanding_CVPR_2018_paper.pdf;DB_C5_Q_VIS→https://github.com/husky-helen/FilmAnnotation/blob/master/forrest.xml;DB_C5_R_FILM→https://github.com/llafcode/The-Movie-Narrative-Dataset-MND/tree/main/Scene_Classification;DB_C5_R_FILM→https://github.com/katha-ai/MovieGraphs-Dataset-CVPR2018/blob/main/py3loader_new/tutorial.ipynb;DB_C5_R_EVENT→https://openaccess.thecvf.com/content_cvpr_2018/papers/Vicol_MovieGraphs_Towards_Understanding_CVPR_2018_paper.pdf;DB_C5_R_VIS→https://github.com/husky-helen/FilmAnnotation/blob/master/forrest.xml;PB_L3_FOOT→https://github.com/lukunanaron674-stack/-ten-yuan-vault/blob/main/05-银矿库/心理屏障_霸王别姬与炎拳_四轮收口研究_20261102.md;RA_L1_GATE→https://www.criterion.com/films/307-rashomon;RA_L1_GATE→https://www.criterion.com/current/posts/195-the-rashomon-effect;RA_L1_GATE→https://www.criterion.com/current/posts/920;RA_L1_GATE→https://www.bfi.org.uk/features/rashomon-effect-akira-kurosawa;RA_L3_AUDIT→https://linear.app/674/issue/674-325]; ISSUE=[674-324,674-313,674-325,674-105]; GROUP=[G_01,G_02,G_03,G_04,G_05,G_R4,G_R5,G_A_ANCESTOR_01,G_MOVIEDB_01,G_R6_FILM,DB_C1_GROUP,DB_C2_GROUP,G_R7,DB_C3_GROUP,G_R8_LIGHTHOUSE,DB_C4_GROUP,DB_C5_GROUP,GROUP_STEP1,GROUP_STEP2,GROUP_STEP3,GROUP_READING,GROUP_PSYCHO_BARRIER,GROUP_RASHOMON]; integrity{dupN=[],dupE=[],dangling=[]}.

### blob `919cbc4becf29ee91ae1ea685469e8a235bfcc58`
- PATH=[02_给我用的知识凝结库/01_动态链条/02_主题与人物关系分析.canvas]; 64节点/10边；types{group:9,text:54,file:1}; N=[G_CASE_KIMINONA,G_METHOD_COMPARE,K_H,K_AXES,K_ROLE,K_CROSS,K_THEME,K_ROLE_EVENTS,K_CROSS_EVENTS,K_THEME_EVENTS,K_END,K_CONFLICT,K_LINKS,M_HEAD,M_A,M_B,M_R,M_C,M_FLOWER,M_TRUMAN,M_COMPARE,M_TEST,M_OPEN,B100_STATUS,B100_PROGRESS,B100_MASTER_MD,B100_LEGEND,B100_USER_LOCKS,B100_LEGACY,B100_NEXT,B100_G_FATE_OLD,B100_HEAD_FATE_OLD,B100_LIST_FATE_OLD_1,B100_LIST_FATE_OLD_2,B100_LIST_FATE_OLD_3,B100_LIST_FATE_OLD_4,B100_G_TIME_OLD,B100_HEAD_TIME_OLD,B100_LIST_TIME_OLD_1,B100_LIST_TIME_OLD_2,B100_LIST_TIME_OLD_3,B100_LIST_TIME_OLD_4,B100_G_CAUSAL_OLD,B100_HEAD_CAUSAL_OLD,B100_LIST_CAUSAL_OLD_1,B100_LIST_CAUSAL_OLD_2,B100_LIST_CAUSAL_OLD_3,B100_LIST_CAUSAL_OLD_4,B100_G_ONTO_OLD,B100_HEAD_ONTO_OLD,B100_LIST_ONTO_OLD_1,B100_LIST_ONTO_OLD_2,B100_LIST_ONTO_OLD_3,B100_LIST_ONTO_OLD_4,B100_G_SPACE_OLD,B100_HEAD_SPACE_OLD,B100_LIST_SPACE_OLD_1,B100_LIST_SPACE_OLD_2,B100_LIST_SPACE_OLD_3,B100_LIST_SPACE_OLD_4,B100_G_COMPARE,B100_HEAD_COMPARE,B100_COMPARE_A,B100_COMPARE_B]; E=[K_E_R2C:K_ROLE>K_CROSS,K_E_C2B:K_CROSS>K_THEME,K_E_R_DOWN:K_ROLE>K_ROLE_EVENTS,K_E_C_DOWN:K_CROSS>K_CROSS_EVENTS,K_E_T_DOWN:K_THEME>K_THEME_EVENTS,K_E_ROLE_TO_CROSS:K_ROLE_EVENTS>K_CROSS_EVENTS,K_E_CROSS_TO_THEME:K_CROSS_EVENTS>K_THEME_EVENTS,K_E_ROLE_END:K_ROLE_EVENTS>K_END,K_E_CROSS_AUDIT:K_CROSS_EVENTS>K_CONFLICT,K_E_THEME_LINK:K_THEME_EVENTS>K_LINKS]; FILE=[B100_MASTER_MD→02_给我用的知识凝结库/01_动态链条/02_主题与人物关系_百片横纵预筛索引.md]; WIKI=[K_LINKS→02_给我用的知识凝结库/01_动态链条/电影卡/C06_你的名字／⑥《你的名字。》完整电影MD;K_LINKS→05-银矿库/五大主题仓库/01-命运 xz+nz/奶白素材/你的名字-结构分析／旧版双轴与事件证据;K_LINKS→05-银矿库/角色库的/详细卡/立花瀧／立花泷;K_LINKS→05-银矿库/角色库的/详细卡/宫水三叶／宫水三叶;B100_HEAD_FATE_OLD→02_给我用的知识凝结库/01_动态链条/02_主题与人物关系_百片横纵预筛索引／100部预筛明细;B100_LIST_FATE_OLD_1→02_给我用的知识凝结库/01_动态链条/电影卡/C21_花束般的恋爱／花束般的恋爱;B100_LIST_FATE_OLD_1→02_给我用的知识凝结库/01_动态链条/电影卡/C06_你的名字／你的名字;B100_LIST_FATE_OLD_1→02_给我用的知识凝结库/01_动态链条/电影卡/C14_爱在黎明破晓前／爱在黎明破晓前;B100_LIST_FATE_OLD_3→02_给我用的知识凝结库/01_动态链条/电影卡/C05_情书／情书;B100_HEAD_TIME_OLD→02_给我用的知识凝结库/01_动态链条/02_主题与人物关系_百片横纵预筛索引／100部预筛明细;B100_LIST_TIME_OLD_1→02_给我用的知识凝结库/01_动态链条/电影卡/C17_星际穿越／星际穿越;B100_LIST_TIME_OLD_1→02_给我用的知识凝结库/01_动态链条/电影卡/C09_土拨鼠之日／土拨鼠之日;B100_LIST_TIME_OLD_2→02_给我用的知识凝结库/01_动态链条/电影卡/C20_前目的地／前目的地;B100_HEAD_CAUSAL_OLD→02_给我用的知识凝结库/01_动态链条/02_主题与人物关系_百片横纵预筛索引／100部预筛明细;B100_LIST_CAUSAL_OLD_3→02_给我用的知识凝结库/01_动态链条/电影卡/C23_罗生门／罗生门;B100_HEAD_ONTO_OLD→02_给我用的知识凝结库/01_动态链条/02_主题与人物关系_百片横纵预筛索引／100部预筛明细;B100_LIST_ONTO_OLD_1→02_给我用的知识凝结库/01_动态链条/电影卡/C15_日瓦戈医生／日瓦戈医生;B100_LIST_ONTO_OLD_4→02_给我用的知识凝结库/01_动态链条/电影卡/C07_楚门的世界／楚门的世界;B100_HEAD_SPACE_OLD→02_给我用的知识凝结库/01_动态链条/02_主题与人物关系_百片横纵预筛索引／100部预筛明细;B100_COMPARE_A→02_给我用的知识凝结库/01_动态链条/电影卡/C06_你的名字／你的名字;B100_COMPARE_A→02_给我用的知识凝结库/01_动态链条/电影卡/C21_花束般的恋爱／花束般的恋爱;B100_COMPARE_A→02_给我用的知识凝结库/01_动态链条/电影卡/C05_情书／情书;B100_COMPARE_A→02_给我用的知识凝结库/01_动态链条/电影卡/C09_土拨鼠之日／土拨鼠之日;B100_COMPARE_A→02_给我用的知识凝结库/01_动态链条/电影卡/C07_楚门的世界／楚门的世界;B100_COMPARE_B→02_给我用的知识凝结库/01_动态链条/电影卡/C14_爱在黎明破晓前／爱在黎明破晓前;B100_COMPARE_B→02_给我用的知识凝结库/01_动态链条/电影卡/C17_星际穿越／星际穿越;B100_COMPARE_B→02_给我用的知识凝结库/01_动态链条/电影卡/C20_前目的地／前目的地;B100_COMPARE_B→02_给我用的知识凝结库/01_动态链条/电影卡/C23_罗生门／罗生门;B100_COMPARE_B→02_给我用的知识凝结库/01_动态链条/电影卡/C15_日瓦戈医生／日瓦戈医生]; MD=[]; URL=[]; ISSUE=[]; GROUP=[G_CASE_KIMINONA,G_METHOD_COMPARE,B100_STATUS,B100_G_FATE_OLD,B100_G_TIME_OLD,B100_G_CAUSAL_OLD,B100_G_ONTO_OLD,B100_G_SPACE_OLD,B100_G_COMPARE]; integrity{dupN=[],dupE=[],dangling=[]}.

### blob `49de72c0ed6d9cb4659b1d2390de83943f1a3624`
- PATH=[02-五大主题/电影主题研究/五维主题感受词库_V1.canvas]; 9节点/8边；types{text:8,file:1}; N=[intro,dimension0,dimension1,dimension2,dimension3,dimension4,topology,method,file]; E=[a0:intro>dimension0,a1:intro>dimension1,a2:intro>dimension2,a3:intro>dimension3,a4:intro>dimension4,toTopology:intro>topology,methodlink:intro>method,doclink:method>file]; FILE=[file→02-五大主题/电影主题研究/五维主题感受词库_V1_20位置_20261106.md]; WIKI=[]; MD=[]; URL=[]; ISSUE=[]; GROUP=[]; integrity{dupN=[],dupE=[],dangling=[]}.

### blob `66d0db31a845110d4e55ef76bcaf3e4f13edf0d7`
- PATH=[05-银矿库/五大主题仓库/01-命运 xz+nz/命运主题电影可视化.canvas]; 17节点/15边；types{group:1,text:9,file:7}; N=[FATE_GROUP,FATE_HUB,FATE_REL_HEAD,FATE_FILM_HEAD,FATE_RESEARCH,FATE_INDEX,FATE_FOOT,FATE_REL_0,FATE_REL_1,FATE_REL_2,FATE_REL_3,FATE_REL_4,FATE_FILM_C3,FATE_FILM_C6,FATE_FILM_C8,FATE_FILM_C19,FATE_FILM_C21]; E=[FATE_FATE_HUB_FATE_REL_HEAD:FATE_HUB>FATE_REL_HEAD,FATE_FATE_HUB_FATE_FILM_HEAD:FATE_HUB>FATE_FILM_HEAD,FATE_FATE_HUB_FATE_RESEARCH:FATE_HUB>FATE_RESEARCH,FATE_FATE_RESEARCH_FATE_INDEX:FATE_RESEARCH>FATE_INDEX,FATE_FATE_INDEX_FATE_FOOT:FATE_INDEX>FATE_FOOT,FATE_FATE_REL_HEAD_FATE_REL_0:FATE_REL_HEAD>FATE_REL_0,FATE_FATE_REL_HEAD_FATE_REL_1:FATE_REL_HEAD>FATE_REL_1,FATE_FATE_REL_HEAD_FATE_REL_2:FATE_REL_HEAD>FATE_REL_2,FATE_FATE_REL_HEAD_FATE_REL_3:FATE_REL_HEAD>FATE_REL_3,FATE_FATE_REL_HEAD_FATE_REL_4:FATE_REL_HEAD>FATE_REL_4,FATE_FATE_FILM_HEAD_FATE_FILM_C3:FATE_FILM_HEAD>FATE_FILM_C3,FATE_FATE_FILM_HEAD_FATE_FILM_C6:FATE_FILM_HEAD>FATE_FILM_C6,FATE_FATE_FILM_HEAD_FATE_FILM_C8:FATE_FILM_HEAD>FATE_FILM_C8,FATE_FATE_FILM_HEAD_FATE_FILM_C19:FATE_FILM_HEAD>FATE_FILM_C19,FATE_FATE_FILM_HEAD_FATE_FILM_C21:FATE_FILM_HEAD>FATE_FILM_C21]; FILE=[FATE_RESEARCH→05-银矿库/五大主题仓库/01-命运 xz+nz/命运主题结构与事件零件.md;FATE_INDEX→05-银矿库/五大主题仓库/01-命运 xz+nz/命运主题索引.md;FATE_FILM_C3→02_给我用的知识凝结库/01_动态链条/电影卡/C03_钢琴家.md;FATE_FILM_C6→02_给我用的知识凝结库/01_动态链条/电影卡/C06_你的名字.md;FATE_FILM_C8→02_给我用的知识凝结库/01_动态链条/电影卡/C08_东京教父.md;FATE_FILM_C19→02_给我用的知识凝结库/01_动态链条/电影卡/C19_赛博朋克边缘行者_S1.md;FATE_FILM_C21→02_给我用的知识凝结库/01_动态链条/电影卡/C21_花束般的恋爱.md]; WIKI=[FATE_FOOT→02_给我用的知识凝结库/01_动态链条/00_十元链电影卡片／返回五维总图]; MD=[]; URL=[]; ISSUE=[]; GROUP=[FATE_GROUP]; integrity{dupN=[],dupE=[],dangling=[]}.

### blob `23a7412bebb352ff275160fdbaa4b662c9fe8d58`
- PATH=[05-银矿库/五大主题仓库/02-时间 xn+z/时间主题电影分析.canvas]; 216节点/77边；types{group:12,text:196,file:8}; N=[G_rule,rule_h,rule_c,rule_m,rule_d,rule_l,G_films,films_h,hubA,f5,f7,f9,f19,hubB,f6,f10,f16,f18,hubC,f11,f12,f13,f14,hubD,f2,f3,f4,f15,hubE,f1,f8,f17,f20,G_audit,audit_h,audit_2,audit_3,audit_4,audit_5,G_R2,r2_title,r2_deep_0,r2_deep_1,r2_deep_2,r2_deep_3,r2_deep_4,r2_deep_5,G_R2_FILMS,r2_explain,r2_film_0,r2_film_1,r2_film_2,r2_film_3,r2_film_4,r2_film_5,r2_film_6,r2_film_7,r2_film_8,r2_film_9,r2_film_10,r2_film_11,r2_film_12,r2_film_13,r2_film_14,r2_film_15,r2_film_16,r2_film_17,r2_film_18,r2_film_19,r2_film_20,r2_film_21,r2_film_22,r2_film_23,r2_film_24,G_R2_VER,r2_gate_a,r2_gate_b,Pianist_R1_group,Pianist_R1_head,Pianist_R1_P-01,Pianist_R1_P-02,Pianist_R1_P-03,Pianist_R1_P-04,Pianist_R1_P-05,Pianist_R1_P-06,Pianist_R1_P-07,Pianist_R1_P-08,Pianist_R3_title,Pianist_R3_A,Pianist_R3_B,Pianist_R3_C,Pianist_R3_Roles,Pianist_R3_Variables,Pianist_R3_Craft,Pianist_R3_Counter,Pianist_R3_Theme,Pianist_R3_Evidence,Pianist_R3_Fang_Object,Pianist_R3_Fang_Themes,Pianist_R3_Fang_Relations,Pianist_R4_title,Pianist_R4_symbols,Pianist_R4_themes,Pianist_R4_chain,Pianist_R4_R01,Pianist_R4_R02,Pianist_R4_R03,Pianist_R4_R04,Pianist_R4_R05,Pianist_R4_R06,Pianist_R4_R07,Pianist_R4_R08,Pianist_R4_R09,Pianist_R4_R10,Pianist_R4_R11,Pianist_R4_R12,Pianist_R4_transfer,Pianist_R4_test,Pianist_R4_gate,G_time_graph_45_20261102,topology_time_title_20261102,time_graph_f01_20261102,time_graph_f02_20261102,time_graph_f03_20261102,time_graph_f04_20261102,time_graph_f05_20261102,time_graph_f06_20261102,time_graph_f07_20261102,time_graph_f08_20261102,time_graph_f09_20261102,time_graph_f10_20261102,time_graph_f11_20261102,time_graph_f12_20261102,time_graph_f13_20261102,time_graph_f14_20261102,time_graph_f15_20261102,time_graph_f16_20261102,time_graph_f17_20261102,time_graph_f18_20261102,time_graph_f19_20261102,time_graph_f20_20261102,time_graph_f21_20261102,time_graph_f22_20261102,time_graph_f23_20261102,time_graph_f24_20261102,time_graph_f25_20261102,time_graph_f26_20261102,time_graph_f27_20261102,time_graph_f28_20261102,time_graph_f29_20261102,time_graph_f30_20261102,time_graph_f31_20261102,time_graph_f32_20261102,time_graph_f33_20261102,time_graph_f34_20261102,time_graph_f35_20261102,time_graph_f36_20261102,time_graph_f37_20261102,time_graph_f38_20261102,time_graph_f39_20261102,time_graph_f40_20261102,time_graph_f41_20261102,time_graph_f42_20261102,time_graph_f43_20261102,time_graph_f44_20261102,time_graph_f45_20261102,time_graph_summary_20261102,TIME_MAIN_MD_FAN_GROUP_20261105,TIME_MAIN_MD_FAN_HUB_20261105,TIME_MAIN_FILE_C05_20261105,TIME_MAIN_FILE_C09_20261105,TIME_MAIN_FILE_C10_20261105,TIME_MAIN_FILE_C14_20261105,TIME_MAIN_FILE_C17_20261105,TIME_MAIN_FILE_C02_20261105,TIME_MAIN_FILE_C01_20261105,TIME_CAUSE_100_GROUP,TIME_CAUSE_100_HUB,TIME_CAUSE_100_LEFT,TIME_CAUSE_100_RIGHT,TIME_CAUSE_100_DATA,TIME_CAUSE_100_MECHANISM,TIME_CAUSE_100_EVIDENCE,TIME_CAUSE_100_BACK,TIME_CAUSE_FIVE_CLASS_20261105_HUB,TIME_CAUSE_FIVE_CLASS_20261105_TYPE_A,TIME_CAUSE_FIVE_CLASS_20261105_TYPE_B,TIME_CAUSE_FIVE_CLASS_20261105_TYPE_C,TIME_CAUSE_FIVE_CLASS_20261105_PENALTY,TIME_CAUSE_FIVE_CLASS_20261105_RIVER,TIME_CAUSE_FIVE_CLASS_20261105_LOVE,TIME_CAUSE_FIVE_CLASS_20261105_GATE,TIME_CAUSE_FIVE_CLASS_20261105_SOURCE,TIME_CAUSE_FIVE_CLASS_20261105_BEFORE,TIME_CAUSE_FIVE_CLASS_20261105_ROLES,TIME_CAUSE_FIVE_CLASS_20261105_ORIGINAL,TIME_CAUSE_FIVE_CLASS_20261105_VERDICT,TIME_CAUSE_FIVE_CLASS_20261105_REFS,TIME_CAUSE_FIVE_CLASS_20261105_TEST,TIME_CAUSE_FIVE_CLASS_20261105_STOP,DUAL_SELF_RESTRAINT_PRIORITY_20261105_GROUP,DUAL_SELF_RESTRAINT_PRIORITY_20261105_HEADER,DUAL_SELF_RESTRAINT_PRIORITY_20261105_MAP,DUAL_SELF_RESTRAINT_PRIORITY_20261105_PALM,DUAL_SELF_RESTRAINT_PRIORITY_20261105_CHECK,PRIORITY_DUALLOOP_20261105_TOP,PRIORITY_DUALLOOP_20261105_PALM,PRIORITY_DUALLOOP_20261105_MAP,PRIORITY_DUALLOOP_20261105_CHECK,ROLE_FIRST_TENYUAN_20261105_G,ROLE_FIRST_TENYUAN_20261105_H,ROLE_FIRST_TENYUAN_20261105_F,ROLE_FIRST_TENYUAN_20261105_M,ROLE_FIRST_TENYUAN_20261105_L,ROLE_FIRST_TENYUAN_20261105_R,ROLE_FIRST_TENYUAN_20261105_C]; E=[r1:rule_h>rule_c,r2:rule_c>rule_m,r3:rule_m>rule_d,r4:rule_d>rule_l,e_5:hubA>f5,e_7:hubA>f7,e_9:hubA>f9,e_19:hubA>f19,e_6:hubB>f6,e_10:hubB>f10,e_16:hubB>f16,e_18:hubB>f18,e_11:hubC>f11,e_12:hubC>f12,e_13:hubC>f13,e_14:hubC>f14,e_2:hubD>f2,e_3:hubD>f3,e_4:hubD>f4,e_15:hubD>f15,e_1:hubE>f1,e_8:hubE>f8,e_17:hubE>f17,e_20:hubE>f20,audit0:audit_h>audit_2,audit1:audit_2>audit_3,audit2:audit_3>audit_4,audit3:audit_4>audit_5,Pianist_R3_edge_A_B:Pianist_R3_A>Pianist_R3_B,Pianist_R3_edge_B_C:Pianist_R3_B>Pianist_R3_C,Pianist_R3_edge_C_Craft:Pianist_R3_C>Pianist_R3_Craft,Pianist_R3_Fang_edge_0:Pianist_R3_Fang_Object>Pianist_R3_Fang_Themes,Pianist_R3_Fang_edge_1:Pianist_R3_Fang_Themes>Pianist_R3_Fang_Relations,Pianist_R4_title_to_symbols:Pianist_R4_title>Pianist_R4_symbols,Pianist_R4_title_to_themes:Pianist_R4_title>Pianist_R4_themes,Pianist_R4_title_to_chain:Pianist_R4_title>Pianist_R4_chain,Pianist_R4_symbol_theme:Pianist_R4_symbols>Pianist_R4_themes,Pianist_R4_theme_chain:Pianist_R4_themes>Pianist_R4_chain,TIME_MAIN_EDGE_C05_20261105:TIME_MAIN_MD_FAN_HUB_20261105>TIME_MAIN_FILE_C05_20261105,TIME_MAIN_EDGE_C09_20261105:TIME_MAIN_MD_FAN_HUB_20261105>TIME_MAIN_FILE_C09_20261105,TIME_MAIN_EDGE_C10_20261105:TIME_MAIN_MD_FAN_HUB_20261105>TIME_MAIN_FILE_C10_20261105,TIME_MAIN_EDGE_C14_20261105:TIME_MAIN_MD_FAN_HUB_20261105>TIME_MAIN_FILE_C14_20261105,TIME_MAIN_EDGE_C17_20261105:TIME_MAIN_MD_FAN_HUB_20261105>TIME_MAIN_FILE_C17_20261105,TIME_MAIN_EDGE_C02_20261105:TIME_MAIN_MD_FAN_HUB_20261105>TIME_MAIN_FILE_C02_20261105,TIME_MAIN_EDGE_C01_20261105:TIME_MAIN_MD_FAN_HUB_20261105>TIME_MAIN_FILE_C01_20261105,TIME_CAUSE_100_E_TIME_CAUSE_100_HUB_TIME_CAUSE_100_LEFT:TIME_CAUSE_100_HUB>TIME_CAUSE_100_LEFT,TIME_CAUSE_100_E_TIME_CAUSE_100_HUB_TIME_CAUSE_100_RIGHT:TIME_CAUSE_100_HUB>TIME_CAUSE_100_RIGHT,TIME_CAUSE_100_E_TIME_CAUSE_100_HUB_TIME_CAUSE_100_DATA:TIME_CAUSE_100_HUB>TIME_CAUSE_100_DATA,TIME_CAUSE_100_E_TIME_CAUSE_100_DATA_TIME_CAUSE_100_MECHANISM:TIME_CAUSE_100_DATA>TIME_CAUSE_100_MECHANISM,TIME_CAUSE_100_E_TIME_CAUSE_100_LEFT_TIME_CAUSE_100_EVIDENCE:TIME_CAUSE_100_LEFT>TIME_CAUSE_100_EVIDENCE,TIME_CAUSE_100_E_TIME_CAUSE_100_RIGHT_TIME_CAUSE_100_BACK:TIME_CAUSE_100_RIGHT>TIME_CAUSE_100_BACK,TIME_CAUSE_FIVE_CLASS_20261105_E_H_A:TIME_CAUSE_FIVE_CLASS_20261105_HUB>TIME_CAUSE_FIVE_CLASS_20261105_TYPE_A,TIME_CAUSE_FIVE_CLASS_20261105_E_H_B:TIME_CAUSE_FIVE_CLASS_20261105_HUB>TIME_CAUSE_FIVE_CLASS_20261105_TYPE_B,TIME_CAUSE_FIVE_CLASS_20261105_E_H_C:TIME_CAUSE_FIVE_CLASS_20261105_HUB>TIME_CAUSE_FIVE_CLASS_20261105_TYPE_C,TIME_CAUSE_FIVE_CLASS_20261105_E_A_P:TIME_CAUSE_FIVE_CLASS_20261105_TYPE_A>TIME_CAUSE_FIVE_CLASS_20261105_PENALTY,TIME_CAUSE_FIVE_CLASS_20261105_E_B_R:TIME_CAUSE_FIVE_CLASS_20261105_TYPE_B>TIME_CAUSE_FIVE_CLASS_20261105_RIVER,TIME_CAUSE_FIVE_CLASS_20261105_E_B_S:TIME_CAUSE_FIVE_CLASS_20261105_RIVER>TIME_CAUSE_FIVE_CLASS_20261105_SOURCE,TIME_CAUSE_FIVE_CLASS_20261105_E_C_L:TIME_CAUSE_FIVE_CLASS_20261105_TYPE_C>TIME_CAUSE_FIVE_CLASS_20261105_LOVE,TIME_CAUSE_FIVE_CLASS_20261105_E_C_B:TIME_CAUSE_FIVE_CLASS_20261105_LOVE>TIME_CAUSE_FIVE_CLASS_20261105_BEFORE,TIME_CAUSE_FIVE_CLASS_20261105_E_P_G:TIME_CAUSE_FIVE_CLASS_20261105_PENALTY>TIME_CAUSE_FIVE_CLASS_20261105_GATE,TIME_CAUSE_FIVE_CLASS_20261105_E_S_O:TIME_CAUSE_FIVE_CLASS_20261105_SOURCE>TIME_CAUSE_FIVE_CLASS_20261105_ORIGINAL,TIME_CAUSE_FIVE_CLASS_20261105_E_L_V:TIME_CAUSE_FIVE_CLASS_20261105_BEFORE>TIME_CAUSE_FIVE_CLASS_20261105_VERDICT,TIME_CAUSE_FIVE_CLASS_20261105_E_O_T:TIME_CAUSE_FIVE_CLASS_20261105_ORIGINAL>TIME_CAUSE_FIVE_CLASS_20261105_TEST,DUAL_SELF_RESTRAINT_PRIORITY_20261105_E1:DUAL_SELF_RESTRAINT_PRIORITY_20261105_HEADER>DUAL_SELF_RESTRAINT_PRIORITY_20261105_MAP,DUAL_SELF_RESTRAINT_PRIORITY_20261105_E2:DUAL_SELF_RESTRAINT_PRIORITY_20261105_HEADER>DUAL_SELF_RESTRAINT_PRIORITY_20261105_PALM,DUAL_SELF_RESTRAINT_PRIORITY_20261105_E3:DUAL_SELF_RESTRAINT_PRIORITY_20261105_MAP>DUAL_SELF_RESTRAINT_PRIORITY_20261105_CHECK,DUAL_SELF_RESTRAINT_PRIORITY_20261105_E4:DUAL_SELF_RESTRAINT_PRIORITY_20261105_PALM>DUAL_SELF_RESTRAINT_PRIORITY_20261105_CHECK,PRIORITY_DUALLOOP_20261105_E1:PRIORITY_DUALLOOP_20261105_TOP>PRIORITY_DUALLOOP_20261105_PALM,PRIORITY_DUALLOOP_20261105_E2:PRIORITY_DUALLOOP_20261105_TOP>PRIORITY_DUALLOOP_20261105_MAP,PRIORITY_DUALLOOP_20261105_E3:PRIORITY_DUALLOOP_20261105_PALM>PRIORITY_DUALLOOP_20261105_CHECK,PRIORITY_DUALLOOP_20261105_E4:PRIORITY_DUALLOOP_20261105_MAP>PRIORITY_DUALLOOP_20261105_CHECK,ROLE_FIRST_TENYUAN_20261105_E1:ROLE_FIRST_TENYUAN_20261105_H>ROLE_FIRST_TENYUAN_20261105_F,ROLE_FIRST_TENYUAN_20261105_E2:ROLE_FIRST_TENYUAN_20261105_H>ROLE_FIRST_TENYUAN_20261105_M,ROLE_FIRST_TENYUAN_20261105_E3:ROLE_FIRST_TENYUAN_20261105_F>ROLE_FIRST_TENYUAN_20261105_L,ROLE_FIRST_TENYUAN_20261105_E4:ROLE_FIRST_TENYUAN_20261105_M>ROLE_FIRST_TENYUAN_20261105_R,ROLE_FIRST_TENYUAN_20261105_E5:ROLE_FIRST_TENYUAN_20261105_L>ROLE_FIRST_TENYUAN_20261105_C,ROLE_FIRST_TENYUAN_20261105_E6:ROLE_FIRST_TENYUAN_20261105_R>ROLE_FIRST_TENYUAN_20261105_C]; FILE=[TIME_MAIN_FILE_C05_20261105→02_给我用的知识凝结库/01_动态链条/电影卡/C05_情书.md;TIME_MAIN_FILE_C09_20261105→02_给我用的知识凝结库/01_动态链条/电影卡/C09_土拨鼠之日.md;TIME_MAIN_FILE_C10_20261105→02_给我用的知识凝结库/01_动态链条/电影卡/C10_千年女优.md;TIME_MAIN_FILE_C14_20261105→02_给我用的知识凝结库/01_动态链条/电影卡/C14_爱在黎明破晓前.md;TIME_MAIN_FILE_C17_20261105→02_给我用的知识凝结库/01_动态链条/电影卡/C17_星际穿越.md;TIME_MAIN_FILE_C02_20261105→02_给我用的知识凝结库/01_动态链条/电影卡/C02_超时空辉耀姬.md;TIME_MAIN_FILE_C01_20261105→02_给我用的知识凝结库/01_动态链条/电影卡/C01_我们一起摇太阳.md;TIME_CAUSE_100_DATA→05-银矿库/五大主题仓库/02-时间 xn+z/时间克因果_100片结构预分析台账.md]; WIKI=[rule_l→时间主题索引;rule_l→奶白素材/时间型-20部聚合;rule_l→02-五大主题/时间xn+z;Pianist_R1_head→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合#07C+｜《钢琴家》方志敏式十元全案 R3（2026-11-01）;Pianist_R1_head→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/钢琴家_8卡实截任务单_R1;Pianist_R3_Evidence→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/钢琴家_8卡实截任务单_R1;Pianist_R4_title→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合#VII｜R4 可复用零件库：十元 × 五维主题 × 8卡证据 × 创作接口（2026-11-01）;topology_time_title_20261102→02_给我用的知识凝结库/01_动态链条/00_动态链条总控_零件关系与完成度.canvas;time_graph_f01_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f02_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f03_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f04_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f05_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f06_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f07_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f08_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f09_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f10_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f11_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f12_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f13_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f14_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f15_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f16_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f17_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f18_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f19_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f20_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f21_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f22_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f23_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f24_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f25_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f26_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f27_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f28_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f29_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f30_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f31_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f32_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f33_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f34_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f35_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f36_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f37_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f38_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f39_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f40_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f41_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f42_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f43_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f44_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;time_graph_f45_20261102→05-银矿库/五大主题仓库/02-时间 xn+z/奶白素材/时间型-20部聚合;TIME_MAIN_MD_FAN_HUB_20261105→02_给我用的知识凝结库/01_动态链条/00_十元链电影卡片.canvas／↗ 五大主题总索引;TIME_MAIN_MD_FAN_HUB_20261105→05-银矿库/五大主题仓库/02-时间 xn+z/时间主题结构与事件零件／时间主题MD：含钢琴家空间生时间对照;TIME_CAUSE_100_BACK→05-银矿库/五大主题仓库/02-时间 xn+z/时间主题结构与事件零件／时间主题结构与事件零件MD;TIME_CAUSE_100_BACK→02_给我用的知识凝结库/01_动态链条/00_十元链电影卡片／返回五维总电影图;TIME_CAUSE_FIVE_CLASS_20261105_LOVE→02_给我用的知识凝结库/01_动态链条/电影卡/C05_情书;TIME_CAUSE_FIVE_CLASS_20261105_REFS→05-银矿库/五大主题仓库/02-时间 xn+z/人在环外_100步自主审查_20261105／100步审查;TIME_CAUSE_FIVE_CLASS_20261105_REFS→05-银矿库/五大主题仓库/02-时间 xn+z/时间克因果_100片结构预分析台账／100部F0台账;TIME_CAUSE_FIVE_CLASS_20261105_REFS→05-银矿库/五大主题仓库/02-时间 xn+z/时间主题结构与事件零件／时间主题MD;TIME_CAUSE_FIVE_CLASS_20261105_REFS→02_给我用的知识凝结库/01_动态链条/电影卡/C05_情书／《情书》唯一原卡;DUAL_SELF_RESTRAINT_PRIORITY_20261105_MAP→05-银矿库/五大主题仓库/02-时间 xn+z/时间克因果_100片结构预分析台账／100片台账·双自克复核;ROLE_FIRST_TENYUAN_20261105_C→05-银矿库/五大主题仓库/02-时间 xn+z/时间克因果_100片结构预分析台账／详细台账]; MD=[]; URL=[]; ISSUE=[]; GROUP=[G_rule,G_films,G_audit,G_R2,G_R2_FILMS,G_R2_VER,Pianist_R1_group,G_time_graph_45_20261102,TIME_MAIN_MD_FAN_GROUP_20261105,TIME_CAUSE_100_GROUP,DUAL_SELF_RESTRAINT_PRIORITY_20261105_GROUP,ROLE_FIRST_TENYUAN_20261105_G]; integrity{dupN=[],dupE=[],dangling=[]}.
<!-- CANVAS-V4-FULL-BATCH-02-END -->

## Canvas V4 节点定位增量｜2026-12-09 R06-A33
<!-- CANVAS-V4-BATCH-A33-BEGIN -->
承接现行物理清单456/456；此前精确登记345行（256个唯一blob），本批读取13个未登记blob，覆盖路径 13；失败 0。原Canvas只读；group不升格语义父子，边不升格理论关系，674仅原文引用。

### `14-角色库/十元发型Canvas/01_十元形状与轴变换总览.canvas`
- blob `f4d7e18fcdf93519e0ecdb3c3b506e0c08ee057e`; 24节点/15边；types{text:14,group:10}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `title`、`axis`、`g-x`、`x`、`g-zn`、`zn`、`g-n`、`n`、`g-nx`、`nx`、`g-nz`、`nz`、`g-z`、`z`、`g-zx`、`zx`、`g-xz`、`xz`、`g-xn`、`xn`、`g-xbz`、`xbz`、`danger`、`workflow`.
- V4 edges: `e-title-x:title>x`、`e-title-zn:title>zn`、`e-title-n:title>n`、`e-title-nx:title>nx`、`e-title-nz:title>nz`、`e-title-z:title>z`、`e-title-zx:title>zx`、`e-title-xz:title>xz`、`e-title-xn:title>xn`、`e-title-xbz:title>xbz`、`e-x-danger:x>danger`、`e-xz-danger:xz>danger`、`e-zx-danger:zx>danger`、`e-nx-workflow:nx>workflow`、`e-xz-workflow:xz>workflow`.
- File refs: 。
- Wikilinks: title→01-十元系统/05-十元语义空间/狭义视觉库/00_十元形状感受与轴变换上游正本_v0.3.md／形状上游正本；title→01-十元系统/05-十元语义空间/狭义视觉库/README_狭义视觉库总索引_v0.1.md／狭义视觉库总索引；workflow→01-十元系统/05-十元语义空间/狭义视觉库/发型98种十元形状映射接口_v0.2.md／打开复审接口。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: g-x、g-zn、g-n、g-nx、g-nz、g-z、g-zx、g-xz、g-xn、g-xbz。

### `14-角色库/十元发型Canvas/X/X_9种发型_图片定义.canvas`
- blob `5e89e3a23934d6ebe9aa64313bc3a1b29637901a`; 16节点/0边；types{text:13,group:2,file:1}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `title`、`group-main`、`definition`、`image-grid`、`core-proof`、`group-nine`、`item-01`、`item-02`、`item-03`、`item-04`、`item-05`、`item-06`、`item-07`、`item-08`、`item-09`、`audit`.
- V4 edges: ``.
- File refs: image-grid→14-角色库/X/assets/x_bangs_9_grid.png。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: group-main、group-nine。

### `14-角色库/发散引擎/十元发散引擎.canvas`
- blob `8f6d6440cbbd8d49b4bac293b0118deea698494e`; 51节点/89边；types{text:51}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `core`、`rule`、`input`、`lock_problem`、`find_variable`、`single_deep`、`horizontal`、`combine`、`verify`、`outputs`、`zx`、`nx`、`zn`、`x`、`n`、`x_parallel_z`、`xn`、`z`、`xz`、`nz`、`automation_protocol`、`runlog`、`assets`、`x_scope_pending_20260905`、`run_20260905_1632_xscope`、`nz_conflict_repair_20260905`、`run_20260905_1832_nzrepair`、`generator_contract_20260905`、`run_20260905_1933_generator_contract`、`x_protected_range_topology_20260905`、`run_20260905_2034_xprotected`、`xz_nz_false_same_layer_guard_20260905`、`run_20260905_2232_water_guard`、`x_strict_precondition_guard_20260906`、`run_20260906_0033_xstrictguard`、`generator_resolved_request_stability_20260906`、`run_20260906_0130_generator_provenance`、`xz_nz_same_layer_false_convergence_20260906`、`run_20260906_0233_water_same_layer_guard`、`zn_x_strict_cross_mechanism_20260906`、`run_20260906_0432_znx_schindler`、`xz_return_path_decrement_guard_20260906`、`generator_subject_joiner_normalization_20260906`、`run_20260906_0932_backlog_mirror`、`xz_complete_path_audit_guard_20260906`、`x_path_set_exhaustion_positive_20260906`、`run_20260906_1034_pathset_exhaustion`、`generator_malformed_connector_guard_20260906`、`xz_xiapi_complete_path_positive_20260906`、`x_false_exhaustion_tmi_guard_20260906`、`run_20260906_1431_pathset_controls`.
- V4 edges: `e_input_lock:input>lock_problem`、`e_lock_var:lock_problem>find_variable`、`e_var_core:find_variable>core`、`e_core_single:core>single_deep`、`e_core_horizontal:core>horizontal`、`e_single_combine:single_deep>combine`、`e_horizontal_combine:horizontal>combine`、`e_combine_verify:combine>verify`、`e_verify_output:verify>outputs`、`e_rule_core:rule>core`、`e_core_zx:core>zx`、`e_core_nx:core>nx`、`e_core_zn:core>zn`、`e_core_z:core>z`、`e_core_n:core>n`、`e_core_xpz:core>x_parallel_z`、`e_core_xn:core>xn`、`e_core_x:core>x`、`e_core_xz:core>xz`、`e_core_nz:core>nz`、`e_protocol_runlog:automation_protocol>runlog`、`e_runlog_core:runlog>core`、`e_output_assets:outputs>assets`、`e_x_pending:x>x_scope_pending_20260905`、`e_x_pending_verify:x_scope_pending_20260905>verify`、`e_runlog_20260905:runlog>run_20260905_1632_xscope`、`e_run_xscope:run_20260905_1632_xscope>x_scope_pending_20260905`、`e_nz_conflict_repair:nz>nz_conflict_repair_20260905`、`e_nz_conflict_verify:nz_conflict_repair_20260905>verify`、`e_runlog_nzrepair:runlog>run_20260905_1832_nzrepair`、`e_run_nzrepair:run_20260905_1832_nzrepair>nz_conflict_repair_20260905`、`e_assets_generator_contract:assets>generator_contract_20260905`、`e_generator_contract_verify:generator_contract_20260905>verify`、`e_runlog_generator_contract:runlog>run_20260905_1933_generator_contract`、`e_run_generator_contract:run_20260905_1933_generator_contract>generator_contract_20260905`、`e_x_protected_topology:x>x_protected_range_topology_20260905`、`e_x_protected_verify:x_protected_range_topology_20260905>verify`、`e_runlog_xprotected:runlog>run_20260905_2034_xprotected`、`e_run_xprotected:run_20260905_2034_xprotected>x_protected_range_topology_20260905`、`e_xz_false_same_layer:xz>xz_nz_false_same_layer_guard_20260905`、`e_nz_false_same_layer:nz>xz_nz_false_same_layer_guard_20260905`、`e_false_same_layer_combine:xz_nz_false_same_layer_guard_20260905>combine`、`e_false_same_layer_verify:xz_nz_false_same_layer_guard_20260905>verify`、`e_runlog_water_guard:runlog>run_20260905_2232_water_guard`、`e_run_water_guard:run_20260905_2232_water_guard>xz_nz_false_same_layer_guard_20260905`、`e_x_strict_guard:x>x_strict_precondition_guard_20260906`、`e_x_strict_guard_verify:x_strict_precondition_guard_20260906>verify`、`e_runlog_xstrictguard:runlog>run_20260906_0033_xstrictguard`、`e_run_xstrictguard:run_20260906_0033_xstrictguard>x_strict_precondition_guard_20260906`、`e_assets_resolved_stability:assets>generator_resolved_request_stability_20260906`、`e_resolved_stability_verify:generator_resolved_request_stability_20260906>verify`、`e_runlog_generator_provenance:runlog>run_20260906_0130_generator_provenance`、`e_run_generator_provenance:run_20260906_0130_generator_provenance>generator_resolved_request_stability_20260906`、`e_xz_same_layer_false_convergence:xz>xz_nz_same_layer_false_convergence_20260906`、`e_nz_same_layer_false_convergence:nz>xz_nz_same_layer_false_convergence_20260906`、`e_same_layer_false_convergence_combine:xz_nz_same_layer_false_convergence_20260906>combine`、`e_same_layer_false_convergence_verify:xz_nz_same_layer_false_convergence_20260906>verify`、`e_runlog_same_layer_false_convergence:runlog>run_20260906_0233_water_same_layer_guard`、`e_run_same_layer_false_convergence:run_20260906_0233_water_same_layer_guard>xz_nz_same_layer_false_convergence_20260906`、`e_zn_schindler:zn>zn_x_strict_cross_mechanism_20260906`、`e_x_schindler:x>zn_x_strict_cross_mechanism_20260906`、`e_schindler_combine:zn_x_strict_cross_mechanism_20260906>combine`、`e_schindler_verify:zn_x_strict_cross_mechanism_20260906>verify`、`e_runlog_schindler:runlog>run_20260906_0432_znx_schindler`、`e_run_schindler:run_20260906_0432_znx_schindler>zn_x_strict_cross_mechanism_20260906`、`e_xz_path_decrement_guard:xz>xz_return_path_decrement_guard_20260906`、`e_xz_path_decrement_verify:xz_return_path_decrement_guard_20260906>verify`、`e_assets_subject_joiner:assets>generator_subject_joiner_normalization_20260906`、`e_subject_joiner_verify:generator_subject_joiner_normalization_20260906>verify`、`e_runlog_0932_backlog:runlog>run_20260906_0932_backlog_mirror`、`e_run_0932_xz_guard:run_20260906_0932_backlog_mirror>xz_return_path_decrement_guard_20260906`、`e_run_0932_subject_joiner:run_20260906_0932_backlog_mirror>generator_subject_joiner_normalization_20260906`、`e_xz_complete_path_audit:xz>xz_complete_path_audit_guard_20260906`、`e_complete_path_audit_verify:xz_complete_path_audit_guard_20260906>verify`、`e_x_path_exhaustion_positive:x>x_path_set_exhaustion_positive_20260906`、`e_path_exhaustion_positive_verify:x_path_set_exhaustion_positive_20260906>verify`、`e_runlog_1034_pathset:runlog>run_20260906_1034_pathset_exhaustion`、`e_run_1034_xz_audit:run_20260906_1034_pathset_exhaustion>xz_complete_path_audit_guard_20260906`、`e_run_1034_x_positive:run_20260906_1034_pathset_exhaustion>x_path_set_exhaustion_positive_20260906`、`e_assets_connector_guard:assets>generator_malformed_connector_guard_20260906`、`e_connector_guard_verify:generator_malformed_connector_guard_20260906>verify`、`e_xz_xiapi_positive:xz>xz_xiapi_complete_path_positive_20260906`、`e_xiapi_positive_verify:xz_xiapi_complete_path_positive_20260906>verify`、`e_x_tmi_guard:x>x_false_exhaustion_tmi_guard_20260906`、`e_tmi_guard_verify:x_false_exhaustion_tmi_guard_20260906>verify`、`e_runlog_1431_pathset_controls:runlog>run_20260906_1431_pathset_controls`、`e_run_1431_generator:run_20260906_1431_pathset_controls>generator_malformed_connector_guard_20260906`、`e_run_1431_xiapi:run_20260906_1431_pathset_controls>xz_xiapi_complete_path_positive_20260906`、`e_run_1431_tmi:run_20260906_1431_pathset_controls>x_false_exhaustion_tmi_guard_20260906`.
- File refs: 。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。

### `15-总思路/72小时现金流救急_状态树_20261120.canvas`
- blob `b58ed92f1eb337a2866ecf4a823a5a8527e0bb15`; 8节点/9边；types{text:8}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `goal`、`prior`、`leads`、`product`、`proof`、`apply`、`contract`、`paid`.
- V4 edges: `edge0:goal>prior`、`edge1:prior>leads`、`edge2:prior>product`、`edge3:prior>proof`、`edge4:leads>apply`、`edge5:product>contract`、`edge6:proof>paid`、`edge7:apply>contract`、`edge8:contract>paid`.
- File refs: 。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。

### `15-总思路/BOSS求职.canvas`
- blob `1b07b11a3221dabfb6713c974970bdfc5bb6cfde`; 62节点/57边；types{group:6,text:54,file:2}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `group-a`、`group-b`、`group-c`、`group-d`、`group-e`、`group-f`、`map-title`、`map-center`、`map-flow`、`a-head`、`a-0`、`a-1`、`a-2`、`a-3`、`a-4`、`a-5`、`a-6`、`b-head`、`b-0`、`b-1`、`b-2`、`b-3`、`b-4`、`b-5`、`b-6`、`c-head`、`c-0`、`c-1`、`c-2`、`c-3`、`c-4`、`c-5`、`c-6`、`c-7`、`d-head`、`d-0`、`d-1`、`d-2`、`d-3`、`d-4`、`d-5`、`d-6`、`d-7`、`e-head`、`e-0`、`e-1`、`e-2`、`e-3`、`e-4`、`e-5`、`e-6`、`f-head`、`f-0`、`f-1`、`f-2`、`f-3`、`f-4`、`f-5`、`f-6`、`file-prev`、`file-main`、`links-guide`.
- V4 edges: `edge-000:map-title>map-center`、`edge-001:map-center>map-flow`、`edge-002:a-head>a-0`、`edge-003:a-0>a-1`、`edge-004:a-1>a-2`、`edge-005:a-2>a-3`、`edge-006:a-3>a-4`、`edge-007:a-4>a-5`、`edge-008:a-5>a-6`、`edge-009:map-flow>a-head`、`edge-010:b-head>b-0`、`edge-011:b-0>b-1`、`edge-012:b-1>b-2`、`edge-013:b-2>b-3`、`edge-014:b-3>b-4`、`edge-015:b-4>b-5`、`edge-016:b-5>b-6`、`edge-017:map-flow>b-head`、`edge-018:c-head>c-0`、`edge-019:c-0>c-1`、`edge-020:c-1>c-2`、`edge-021:c-2>c-3`、`edge-022:c-3>c-4`、`edge-023:c-4>c-5`、`edge-024:c-5>c-6`、`edge-025:c-6>c-7`、`edge-026:map-flow>c-head`、`edge-027:d-head>d-0`、`edge-028:d-0>d-1`、`edge-029:d-1>d-2`、`edge-030:d-2>d-3`、`edge-031:d-3>d-4`、`edge-032:d-4>d-5`、`edge-033:d-5>d-6`、`edge-034:d-6>d-7`、`edge-035:map-flow>d-head`、`edge-036:e-head>e-0`、`edge-037:e-0>e-1`、`edge-038:e-1>e-2`、`edge-039:e-2>e-3`、`edge-040:e-3>e-4`、`edge-041:e-4>e-5`、`edge-042:e-5>e-6`、`edge-043:map-flow>e-head`、`edge-044:f-head>f-0`、`edge-045:f-0>f-1`、`edge-046:f-1>f-2`、`edge-047:f-2>f-3`、`edge-048:f-3>f-4`、`edge-049:f-4>f-5`、`edge-050:f-5>f-6`、`edge-051:map-flow>f-head`、`edge-052:file-prev>links-guide`、`edge-053:file-main>links-guide`、`edge-054:d-0>c-0`、`edge-055:b-4>c-3`、`edge-056:e-6>f-0`.
- File refs: file-prev→15-总思路/就业.canvas；file-main→15-总思路/总思路.canvas。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: 674-302、674-303；group IDs: group-a、group-b、group-c、group-d、group-e、group-f。

### `15-总思路/BOSS求职方向与岗位线索.canvas`
- blob `7cd7d93550172ea45db9e65866681d4eea331a81`; 191节点/147边；types{group:24,text:167}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `zone-narrative-20261014`、`zone-video-20261014`、`zone-visual-20261014`、`zone-review-20261014`、`zone-creative-20261014`、`v2-category-narrative-director`、`v2-category-narrative-comic`、`v2-category-narrative-writer`、`v2-category-visual-gameart`、`v2-category-visual-marketing`、`v2-category-video-game`、`v2-category-video-product`、`v2-category-video-unknown`、`v2-category-creative-drama`、`v2-category-creative-brand`、`v2-category-review-adjacent`、`v2-category-review-governance`、`portfolio-center-674`、`portfolio-group-fz`、`portfolio-group-ll`、`portfolio-group-independent`、`portfolio-group-method`、`61a660aecd664165`、`bbd3d1cad24d48af`、`4a6dde039f09424d`、`hub-narrative-20261014`、`hub-visual-20261014`、`hub-video-20261014`、`hub-creative-20261014`、`hub-review-20261014`、`f612a91eb6594c1b`、`mitang-boss-shortdrama-20261014`、`a652fcb2a20e4c73`、`thunderbird-ai-director-2027`、`fdded174c4ca4abe`、`a7af251ff13046a4`、`boss-ai-premium-storyboard-watch`、`duoyi-game-art-2027`、`dreamsky-ai-game-art-intern-20261014`、`c819b24119d9444b`、`a724c921-9377-video`、`silkroad-aigc-2027`、`perfect-world-ai-video-2027`、`huyavisual20261014`、`649d190a200d450c`、`yuzhou-ai-visual-intern`、`lighthub-ai-video-watch`、`usmile-ai-content-2027`、`centurygames-ai-video-sh-2027`、`yuzhou-ai-visual-fulltime`、`21ad5ef611e144b6`、`momentculture-aigc-video-watch`、`tuyoo-ai-video-2027`、`4399-game-video-2027`、`xiangrui-ai-manhua-design-20261014`、`quwan-ai-content-intern-20261014`、`bluefocus-ai-creator-2027`、`b04a8a1dc8594cfe`、`bgi-newmedia-2027`、`c819b24119d9444d`、`deepblue-storyboard-2027`、`damenglongtu-ae-video-2027-shenzhen`、`2858461238e141d0`、`kuro-storyboard-2027`、`d2c171e446484ac5`、`insta360-ai-visual-designer-2027`、`wondershare-ai-video-designer-intern-2027`、`moke-aigc-ad-video-2027`、`v2-root`、`v2-key-0`、`v2-key-1`、`v2-key-2`、`v2-key-3`、`v2-key-4`、`v2-key-5`、`v2-role-narrative-director`、`v2-proof-narrative-director`、`v2-check-narrative-director`、`v2-role-narrative-comic`、`v2-proof-narrative-comic`、`v2-check-narrative-comic`、`v2-role-narrative-writer`、`v2-proof-narrative-writer`、`v2-check-narrative-writer`、`v2-role-visual-gameart`、`v2-proof-visual-gameart`、`v2-check-visual-gameart`、`v2-role-visual-marketing`、`v2-proof-visual-marketing`、`v2-check-visual-marketing`、`v2-role-video-game`、`v2-proof-video-game`、`v2-check-video-game`、`v2-role-video-product`、`v2-proof-video-product`、`v2-check-video-product`、`v2-role-video-unknown`、`v2-proof-video-unknown`、`v2-check-video-unknown`、`v2-role-creative-drama`、`v2-proof-creative-drama`、`v2-check-creative-drama`、`v2-role-creative-brand`、`v2-proof-creative-brand`、`v2-check-creative-brand`、`v2-role-review-adjacent`、`v2-proof-review-adjacent`、`v2-check-review-adjacent`、`v2-role-review-governance`、`v2-proof-review-governance`、`v2-check-review-governance`、`v3-star-digital`、`v3-fangcun`、`v3-tengyu`、`v3-zhining`、`v3-kuaigou`、`v3-outcome-narrative`、`v3-outcome-visual`、`v3-outcome-video`、`v3-outcome-creative`、`v3-outcome-review`、`portfolio-hub`、`portfolio-links`、`portfolio-principles`、`portfolio-reading`、`portfolio-colhead-fz`、`portfolio-fz-level-1`、`portfolio-fz-level-2`、`portfolio-fz-level-3`、`portfolio-fz-level-4`、`portfolio-fz-level-5`、`portfolio-colhead-ll`、`portfolio-ll-level-1`、`portfolio-ll-level-2`、`portfolio-ll-level-3`、`portfolio-ll-level-4`、`portfolio-ll-level-5`、`portfolio-colhead-independent`、`portfolio-independent-level-1`、`portfolio-independent-level-2`、`portfolio-independent-level-3`、`portfolio-independent-level-4`、`portfolio-independent-level-5`、`portfolio-colhead-method`、`portfolio-method-level-1`、`portfolio-method-level-2`、`portfolio-method-level-3`、`portfolio-method-level-4`、`portfolio-method-level-5`、`portfolio-summary`、`xn-hub-route-visual`、`xn-hub-route-creative`、`xn-hub-route-review`、`compact-narrative-director-1`、`compact-narrative-comic-1`、`compact-narrative-comic-2`、`compact-visual-gameart-1`、`compact-visual-gameart-2`、`compact-visual-gameart-3`、`compact-video-game-1`、`compact-video-game-2`、`compact-video-game-3`、`compact-video-product-1`、`compact-video-product-2`、`compact-video-product-3`、`compact-video-unknown-1`、`compact-creative-drama-1`、`compact-creative-brand-1`、`compact-review-adjacent-1`、`compact-review-adjacent-2`、`compact-review-governance-1`、`compact-review-governance-2`、`zone-ops-20261017`、`hub-ops-20261017`、`ops-index`、`ops-keywords`、`ops-city`、`ops-gap`、`ops-safety`、`ops-deadline`、`ops-newleads`、`zone-pa-20261017`、`hub-pa-20261017`、`pa-files`、`pa-score`、`pa-salary`、`pa-direction`、`pa-gaps`、`pa-emotion`、`pa-archiveindex`、`pa-usb`.
- V4 edges: `fit-001:hub-narrative-20261014>v2-role-narrative-director`、`fit-002:v2-role-narrative-director>v2-proof-narrative-director`、`fit-003:v2-proof-narrative-director>v2-check-narrative-director`、`fit-004:v2-role-narrative-director>compact-narrative-director-1`、`fit-005:compact-narrative-director-1>a652fcb2a20e4c73`、`fit-006:compact-narrative-director-1>thunderbird-ai-director-2027`、`fit-007:compact-narrative-director-1>v3-star-digital`、`fit-008:hub-narrative-20261014>v2-role-narrative-comic`、`fit-009:v2-role-narrative-comic>v2-proof-narrative-comic`、`fit-010:v2-proof-narrative-comic>v2-check-narrative-comic`、`fit-011:v2-role-narrative-comic>compact-narrative-comic-1`、`fit-012:compact-narrative-comic-1>f612a91eb6594c1b`、`fit-013:compact-narrative-comic-1>fdded174c4ca4abe`、`fit-014:v2-role-narrative-comic>compact-narrative-comic-2`、`fit-015:compact-narrative-comic-2>mitang-boss-shortdrama-20261014`、`fit-016:compact-narrative-comic-2>boss-ai-premium-storyboard-watch`、`fit-017:hub-narrative-20261014>v2-role-narrative-writer`、`fit-018:v2-role-narrative-writer>v2-proof-narrative-writer`、`fit-019:v2-proof-narrative-writer>v2-check-narrative-writer`、`fit-020:v2-role-narrative-writer>a7af251ff13046a4`、`fit-021:hub-narrative-20261014>v3-outcome-narrative`、`fit-022:hub-visual-20261014>v2-role-visual-gameart`、`fit-023:v2-role-visual-gameart>v2-proof-visual-gameart`、`fit-024:v2-proof-visual-gameart>v2-check-visual-gameart`、`fit-025:v2-role-visual-gameart>compact-visual-gameart-1`、`fit-026:compact-visual-gameart-1>duoyi-game-art-2027`、`fit-027:compact-visual-gameart-1>v3-fangcun`、`fit-028:compact-visual-gameart-1>v3-kuaigou`、`fit-029:v2-role-visual-gameart>compact-visual-gameart-2`、`fit-030:compact-visual-gameart-2>dreamsky-ai-game-art-intern-20261014`、`fit-031:compact-visual-gameart-2>v3-tengyu`、`fit-032:v2-role-visual-gameart>compact-visual-gameart-3`、`fit-033:compact-visual-gameart-3>c819b24119d9444b`、`fit-034:compact-visual-gameart-3>v3-zhining`、`fit-035:hub-visual-20261014>v2-role-visual-marketing`、`fit-036:v2-role-visual-marketing>v2-proof-visual-marketing`、`fit-037:v2-proof-visual-marketing>v2-check-visual-marketing`、`fit-038:v2-role-visual-marketing>huyavisual20261014`、`fit-039:hub-visual-20261014>v3-outcome-visual`、`fit-040:hub-visual-20261014>xn-hub-route-visual`、`fit-041:hub-video-20261014>v2-role-video-game`、`fit-042:v2-role-video-game>v2-proof-video-game`、`fit-043:v2-proof-video-game>v2-check-video-game`、`fit-044:v2-role-video-game>compact-video-game-1`、`fit-045:compact-video-game-1>a724c921-9377-video`、`fit-046:compact-video-game-1>tuyoo-ai-video-2027`、`fit-047:v2-role-video-game>compact-video-game-2`、`fit-048:compact-video-game-2>perfect-world-ai-video-2027`、`fit-049:compact-video-game-2>4399-game-video-2027`、`fit-050:v2-role-video-game>compact-video-game-3`、`fit-051:compact-video-game-3>centurygames-ai-video-sh-2027`、`fit-052:compact-video-game-3>moke-aigc-ad-video-2027`、`fit-053:hub-video-20261014>v2-role-video-product`、`fit-054:v2-role-video-product>v2-proof-video-product`、`fit-055:v2-proof-video-product>v2-check-video-product`、`fit-056:v2-role-video-product>compact-video-product-1`、`fit-057:compact-video-product-1>silkroad-aigc-2027`、`fit-058:compact-video-product-1>usmile-ai-content-2027`、`fit-059:v2-role-video-product>compact-video-product-2`、`fit-060:compact-video-product-2>yuzhou-ai-visual-intern`、`fit-061:compact-video-product-2>momentculture-aigc-video-watch`、`fit-062:v2-role-video-product>compact-video-product-3`、`fit-063:compact-video-product-3>yuzhou-ai-visual-fulltime`、`fit-064:compact-video-product-3>wondershare-ai-video-designer-intern-2027`、`fit-065:hub-video-20261014>v2-role-video-unknown`、`fit-066:v2-role-video-unknown>v2-proof-video-unknown`、`fit-067:v2-proof-video-unknown>v2-check-video-unknown`、`fit-068:v2-role-video-unknown>compact-video-unknown-1`、`fit-069:compact-video-unknown-1>649d190a200d450c`、`fit-070:compact-video-unknown-1>lighthub-ai-video-watch`、`fit-071:compact-video-unknown-1>21ad5ef611e144b6`、`fit-072:hub-video-20261014>v3-outcome-video`、`fit-073:hub-creative-20261014>v2-role-creative-drama`、`fit-074:v2-role-creative-drama>v2-proof-creative-drama`、`fit-075:v2-proof-creative-drama>v2-check-creative-drama`、`fit-076:v2-role-creative-drama>compact-creative-drama-1`、`fit-077:compact-creative-drama-1>xiangrui-ai-manhua-design-20261014`、`fit-078:compact-creative-drama-1>quwan-ai-content-intern-20261014`、`fit-079:hub-creative-20261014>v2-role-creative-brand`、`fit-080:v2-role-creative-brand>v2-proof-creative-brand`、`fit-081:v2-proof-creative-brand>v2-check-creative-brand`、`fit-082:v2-role-creative-brand>compact-creative-brand-1`、`fit-083:compact-creative-brand-1>bluefocus-ai-creator-2027`、`fit-084:compact-creative-brand-1>insta360-ai-visual-designer-2027`、`fit-085:hub-creative-20261014>v3-outcome-creative`、`fit-086:hub-creative-20261014>xn-hub-route-creative`、`fit-087:hub-review-20261014>v2-role-review-adjacent`、`fit-088:v2-role-review-adjacent>v2-proof-review-adjacent`、`fit-089:v2-proof-review-adjacent>v2-check-review-adjacent`、`fit-090:v2-role-review-adjacent>compact-review-adjacent-1`、`fit-091:compact-review-adjacent-1>bgi-newmedia-2027`、`fit-092:compact-review-adjacent-1>damenglongtu-ae-video-2027-shenzhen`、`fit-093:v2-role-review-adjacent>compact-review-adjacent-2`、`fit-094:compact-review-adjacent-2>deepblue-storyboard-2027`、`fit-095:compact-review-adjacent-2>kuro-storyboard-2027`、`fit-096:hub-review-20261014>v2-role-review-governance`、`fit-097:v2-role-review-governance>v2-proof-review-governance`、`fit-098:v2-proof-review-governance>v2-check-review-governance`、`fit-099:v2-role-review-governance>compact-review-governance-1`、`fit-100:compact-review-governance-1>b04a8a1dc8594cfe`、`fit-101:compact-review-governance-1>2858461238e141d0`、`fit-102:v2-role-review-governance>compact-review-governance-2`、`fit-103:compact-review-governance-2>c819b24119d9444d`、`fit-104:compact-review-governance-2>d2c171e446484ac5`、`fit-105:hub-review-20261014>v3-outcome-review`、`fit-106:hub-review-20261014>xn-hub-route-review`、`fit-107:portfolio-hub>portfolio-colhead-fz`、`fit-108:portfolio-colhead-fz>portfolio-fz-level-1`、`fit-109:portfolio-fz-level-1>portfolio-fz-level-2`、`fit-110:portfolio-fz-level-2>portfolio-fz-level-3`、`fit-111:portfolio-fz-level-3>portfolio-fz-level-4`、`fit-112:portfolio-fz-level-4>portfolio-fz-level-5`、`fit-113:portfolio-hub>portfolio-colhead-ll`、`fit-114:portfolio-colhead-ll>portfolio-ll-level-1`、`fit-115:portfolio-ll-level-1>portfolio-ll-level-2`、`fit-116:portfolio-ll-level-2>portfolio-ll-level-3`、`fit-117:portfolio-ll-level-3>portfolio-ll-level-4`、`fit-118:portfolio-ll-level-4>portfolio-ll-level-5`、`fit-119:portfolio-hub>portfolio-colhead-independent`、`fit-120:portfolio-colhead-independent>portfolio-independent-level-1`、`fit-121:portfolio-independent-level-1>portfolio-independent-level-2`、`fit-122:portfolio-independent-level-2>portfolio-independent-level-3`、`fit-123:portfolio-independent-level-3>portfolio-independent-level-4`、`fit-124:portfolio-independent-level-4>portfolio-independent-level-5`、`fit-125:portfolio-hub>portfolio-colhead-method`、`fit-126:portfolio-colhead-method>portfolio-method-level-1`、`fit-127:portfolio-method-level-1>portfolio-method-level-2`、`fit-128:portfolio-method-level-2>portfolio-method-level-3`、`fit-129:portfolio-method-level-3>portfolio-method-level-4`、`fit-130:portfolio-method-level-4>portfolio-method-level-5`、`e-ops-hub-index:hub-ops-20261017>ops-index`、`e-ops-hub-keywords:hub-ops-20261017>ops-keywords`、`e-ops-hub-city:hub-ops-20261017>ops-city`、`e-ops-hub-gap:hub-ops-20261017>ops-gap`、`e-ops-hub-safety:hub-ops-20261017>ops-safety`、`e-ops-hub-deadline:hub-ops-20261017>ops-deadline`、`e-ops-hub-newleads:hub-ops-20261017>ops-newleads`、`e-ops-hub-rubric:hub-ops-20261017>c819b24119d9444d`、`e-pa-hub-files:hub-pa-20261017>pa-files`、`e-pa-hub-score:hub-pa-20261017>pa-score`、`e-pa-hub-salary:hub-pa-20261017>pa-salary`、`e-pa-hub-direction:hub-pa-20261017>pa-direction`、`e-pa-hub-gaps:hub-pa-20261017>pa-gaps`、`e-pa-hub-emotion:hub-pa-20261017>pa-emotion`、`e-pa-hub-index:hub-pa-20261017>pa-archiveindex`、`e-pa-hub-to-portfolio:hub-pa-20261017>portfolio-hub`、`e-pa-hub-usb:hub-pa-20261017>pa-usb`.
- File refs: 。
- Wikilinks: f612a91eb6594c1b→BOSS求职_公司十元感受证据.md#深圳阅视传媒／深圳阅视传媒；f612a91eb6594c1b→BOSS求职_公司十元感受证据.md#吉比特／吉比特；f612a91eb6594c1b→BOSS求职_公司十元感受证据.md#冰川网络／冰川网络；mitang-boss-shortdrama-20261014→BOSS求职_公司十元感受证据.md#蜜糖网络／蜜糖网络；a652fcb2a20e4c73→BOSS求职_公司十元感受证据.md#TCL雷鸟科技／TCL雷鸟；a652fcb2a20e4c73→BOSS求职_公司十元感受证据.md#深圳市媒体研究会／媒体研究会；a652fcb2a20e4c73→BOSS求职_公司十元感受证据.md#幻希赛隆／幻希赛隆；fdded174c4ca4abe→BOSS求职_公司十元感受证据.md#FutureLink Media（宇欣文化品牌）／FutureLink；boss-ai-premium-storyboard-watch→BOSS求职_公司十元感受证据.md#趣火鑫行文化传媒／趣火鑫行文化传媒；duoyi-game-art-2027→BOSS求职_公司十元感受证据.md#多益网络／多益网络；dreamsky-ai-game-art-intern-20261014→BOSS求职_公司十元感受证据.md#创梦天地／创梦天地；c819b24119d9444b→BOSS求职_公司十元感受证据.md#三七互娱／三七互娱；c819b24119d9444b→BOSS求职_公司十元感受证据.md#诗悦网络／诗悦网络；a724c921-9377-video→BOSS求职_公司十元感受证据.md#9377游戏／9377；silkroad-aigc-2027→BOSS求职_公司十元感受证据.md#丝路视觉／丝路视觉；perfect-world-ai-video-2027→BOSS求职_公司十元感受证据.md#完美世界／完美世界；huyavisual20261014→BOSS求职_公司十元感受证据.md#虎牙／虎牙；yuzhou-ai-visual-intern→BOSS求职_公司十元感受证据.md#雨舟科技／雨舟科技；lighthub-ai-video-watch→BOSS求职_公司十元感受证据.md#光盒动力／光盒动力；usmile-ai-content-2027→BOSS求职_公司十元感受证据.md#星际悦动 usmile／usmile；centurygames-ai-video-sh-2027→BOSS求职_公司十元感受证据.md#点点互动（Century Games）／点点互动；momentculture-aigc-video-watch→BOSS求职_公司十元感受证据.md#时刻文化／时刻文化；tuyoo-ai-video-2027→BOSS求职_公司十元感受证据.md#途游／途游；4399-game-video-2027→BOSS求职_公司十元感受证据.md#4399游戏／4399；xiangrui-ai-manhua-design-20261014→BOSS求职_公司十元感受证据.md#享瑞电子商务／享瑞；quwan-ai-content-intern-20261014→BOSS求职_公司十元感受证据.md#趣丸科技／趣丸科技；bluefocus-ai-creator-2027→BOSS求职_公司十元感受证据.md#蓝色光标 BlueFocus／蓝色光标；b04a8a1dc8594cfe→BOSS求职_公司十元感受证据.md#幻实科技／幻实科技；b04a8a1dc8594cfe→BOSS求职_公司十元感受证据.md#浪险声动／浪险声动；b04a8a1dc8594cfe→BOSS求职_公司十元感受证据.md#深耕数字影像／深耕数字影像；b04a8a1dc8594cfe→BOSS求职_公司十元感受证据.md#优达诺（招聘名待核）／优达诺；b04a8a1dc8594cfe→BOSS求职_公司十元感受证据.md#海象文化／海象文化；bgi-newmedia-2027→BOSS求职_公司十元感受证据.md#华大智造／华大智造；deepblue-storyboard-2027→BOSS求职_公司十元感受证据.md#深蓝互动／深蓝互动；damenglongtu-ae-video-2027-shenzhen→BOSS求职_公司十元感受证据.md#大梦龙途／大梦龙途；2858461238e141d0→BOSS公司介绍与工资追踪表／打开公司、介绍与工资追踪表；kuro-storyboard-2027→BOSS求职_公司十元感受证据.md#库洛游戏／库洛游戏；insta360-ai-visual-designer-2027→BOSS求职_公司十元感受证据.md#影石 Insta360／影石；wondershare-ai-video-designer-intern-2027→BOSS求职_公司十元感受证据.md#万兴科技／万兴科技；moke-aigc-ad-video-2027→BOSS求职_公司十元感受证据.md#梦可网络／梦可网络；v3-star-digital→BOSS求职_公司十元感受证据.md#星动数娱／星动数娱；v3-fangcun→BOSS求职_公司十元感受证据.md#方寸互娱／方寸互娱；v3-tengyu→BOSS求职_公司十元感受证据.md#腾娱互动／腾娱互动；v3-zhining→BOSS求职_公司十元感受证据.md#致宁互动／致宁互动；v3-kuaigou→BOSS求职_公司十元感受证据.md#快狗互动科技／快狗互动。
- Markdown refs: 。
- URLs: f612a91eb6594c1b→https://campus.niuqizp.com/job-vU85ZMCnC.html；f612a91eb6594c1b→https://www.nowcoder.com/jobs/detail/464996；f612a91eb6594c1b→https://www.bluefocusgroup.com/about/；f612a91eb6594c1b→https://arashivision.jobs.feishu.cn/campus/m/position/7663464224874268982/detail；f612a91eb6594c1b→https://www.insta360.com/jobs；f612a91eb6594c1b→https://www.shushuqiuzhi.com/position/422949；f612a91eb6594c1b→https://www.scfai.edu.cn/xsc/info/1015/20732.htm；f612a91eb6594c1b→https://watchjobs.net/zh/explore/job/c291-8a82ac07a061e74b01a06212b51b0062/%E7%BE%8E%E5%AE%A3%E8%A7%86%E8%A7%89%E8%AE%BE%E8%AE%A1-%E5%90%89%E6%AF%94%E7%89%B9；mitang-boss-shortdrama-20261014→https://m.zhipin.com/companys/315895d404a9026f1Hxz2du8GFU~.html；mitang-boss-shortdrama-20261014→https://m.zhipin.com/zhaopin/1f8d8f9ba262e9f41H193ti-Ew~~/；a652fcb2a20e4c73→https://zhaopin.tcl.com/industries；a652fcb2a20e4c73→https://m.zhipin.com/zhaopin/c9eec58818b6cb03031729u_Fg~~/；a652fcb2a20e4c73→https://www.szdmtt.com/；a652fcb2a20e4c73→https://m.zhipin.com/companys/a25207ef0e2fa8dd1HN-39m5ElI~.html；a652fcb2a20e4c73→https://www.zhipin.com/zhaopin/d235d15d1a040f9e1Xx73tq6FA~~/；a652fcb2a20e4c73→https://ent.china.com.cn/2026-02/10/content_43354784.shtml；a652fcb2a20e4c73→https://www.zhipin.com/zhaopin/0b64e4fc1a9eeaae0XB609S5/；thunderbird-ai-director-2027→https://hicv.cn/xiaozhao/thunderbird-2027-autumn-campus-shenzhen-14321-ea5c72；thunderbird-ai-director-2027→https://zhaopin.tcl.com/industries；fdded174c4ca4abe→https://m.zhipin.com/companys/0a807873ab630cfa03V_0925GVQ~.html；fdded174c4ca4abe→https://futurelinkmedia.com/entertainment-content；fdded174c4ca4abe→https://m.zhipin.com/zhaopin/3df112098b14c6ca1Xd93dS7FA~~/；fdded174c4ca4abe→https://www.zhipin.com/zhaopin/d235d15d1a040f9e1Xx73tq6FA~~/；a7af251ff13046a4→https://m.zhipin.com/zhaopin/68197fb1403ffc4c03Zz3d-_FA~~/；boss-ai-premium-storyboard-watch→https://m.zhipin.com/job_detail/c4648e127aeb849d0nF529-0EFBZ.html；boss-ai-premium-storyboard-watch→https://m.zhipin.com/gongsi/c5293fcd86a7754903x939y5EVY~.html；boss-ai-premium-storyboard-watch→https://m.zhipin.com/zhaopin/a86c16564bcfedb903d-3du4EQ~~/；duoyi-game-art-2027→https://job.tiangong.edu.cn/correcruit/content/id/55271.html；dreamsky-ai-game-art-intern-20261014→https://www.deizao.net/m/index/shixixq/jobid/93771；c819b24119d9444b→https://www.nowcoder.com/jobs/detail/460081；c819b24119d9444b→https://zhaopin.37.com/index.php?a=recruit&c=recruit&m=Home&recruit=1；c819b24119d9444b→https://gsut.bysjy.com.cn/detail/job?id=3229126&online_id=3375031；c819b24119d9444b→https://career.nankai.edu.cn/correcruit/content/id/117057.html；a724c921-9377-video→https://www.wondercv.com/xiaozhao/9377-games-2027-campus-art-guangzhou-17254-518208/；a724c921-9377-video→https://www.9377.cn/；silkroad-aigc-2027→https://wecruit.hotjob.cn/SU63181444bef57c71a910505b/pb/posDetail.html?postId=6aca0e98f0cfabf2b4e9a246&postType=campus；silkroad-aigc-2027→https://cg.silkroadcg.com/about；perfect-world-ai-video-2027→https://www.nowcoder.com/jobs/detail/463821；huyavisual20261014→https://www.nowcoder.com/jobs/detail/463659；huyavisual20261014→https://hr.huya.com/campusRecruit/index；huyavisual20261014→https://career.nankai.edu.cn/correcruit/content/id/119582.html；649d190a200d450c→https://www.zhipin.com/zhaopin/d235d15d1a040f9e1Xx73tq6FA~~/；649d190a200d450c→https://m.zhipin.com/zhaopin/7a8b922e5dcfc17d03Jz2NS5Fg~~/；yuzhou-ai-visual-intern→https://www.nowcoder.com/jobs/detail/463447；lighthub-ai-video-watch→https://m.sohu.com/a/1027058635_121124210/?_trans_=000014_bdss_dklzxbpcgP3p；lighthub-ai-video-watch→https://news.southcn.com/node_9a94bc2d4c/243fe7acfc.shtml；usmile-ai-content-2027→https://cn.linkedin.com/jobs/view/%E3%80%902027%E5%B1%8A%E6%A0%A1%E6%8B%9B%E3%80%91ai%E5%86%85%E5%AE%B9%E5%88%B6%E4%BD%9C%E5%B8%88-at-%E5%B9%BF%E5%B7%9E%E6%98%9F%E9%99%85%E6%82%A6%E5%8A%A8%E8%82%A1%E4%BB%BD%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8-4470108502；usmile-ai-content-2027→https://jobs.usmile.com/；centurygames-ai-video-sh-2027→https://www.nowcoder.com/jobs/detail/465405；centurygames-ai-video-sh-2027→https://job.hust.edu.cn/zpinfo1/2407295.htm；centurygames-ai-video-sh-2027→https://career.centurygames.cn/campus/jobs；yuzhou-ai-visual-fulltime→https://www.nowcoder.com/jobs/detail/463446；21ad5ef611e144b6→https://www.zhipin.com/zhaopin/4d5231deb6abdebc1Hx62t26GQ~~/；momentculture-aigc-video-watch→https://m.zhipin.com/zhaopin/5a867a1e4aa760301H163du7FA~~/；momentculture-aigc-video-watch→https://www.momentculture.com/；tuyoo-ai-video-2027→https://www.nowcoder.com/jobs/detail/463236；4399-game-video-2027→https://www.shushuqiuzhi.com/position/384592；4399-game-video-2027→https://career.gdufs.edu.cn/web/Index/jobs-brief-detail?id=VKUXSMR；xiangrui-ai-manhua-design-20261014→https://www.zhaopin.com/jobdetail/CCL1528393570J40887958409.htm；quwan-ai-content-intern-20261014→https://www.nowcoder.com/jobs/detail/469416；quwan-ai-content-intern-20261014→https://www.quwangroup.com/about；bluefocus-ai-creator-2027→https://www.nowcoder.com/jobs/detail/464995；b04a8a1dc8594cfe→https://career.gdufs.edu.cn/index.php/web/Index/job-detail?id=11180；b04a8a1dc8594cfe→https://www.dodjoy.com/；b04a8a1dc8594cfe→https://www.gzrecruit.com/jobs/recruit/detail/75F00A049AF23B477080E5AFC37A51DD；b04a8a1dc8594cfe→https://fancyar.com/join.html；b04a8a1dc8594cfe→https://career.nhic.edu.cn/web/index/jobs-brief-detail?id=TDUXSP6；b04a8a1dc8594cfe→https://www.liepin.com/job/1984999003.shtml；b04a8a1dc8594cfe→https://www.gzasc.edu.cn/yscm/info/1034/5531.htm；b04a8a1dc8594cfe→https://www.zhaopin.com/jobdetail/CCL1522141900J40891144413.htm；b04a8a1dc8594cfe→https://www.zhaopin.com/companydetail/jobs-CZL1512933740/；b04a8a1dc8594cfe→https://dwqys.scauzj.edu.cn/tzgg/webinfo/2026/03/1774387508675302.htm；b04a8a1dc8594cfe→https://www.shixiseng.com/intern/inn_k8sqng2qmxuw?pcm=pc_SearchList；b04a8a1dc8594cfe→https://jy.gzhu.edu.cn/index.php/web/index/jobs-brief-detail?id=SXUXSWA；bgi-newmedia-2027→https://www.shushuqiuzhi.com/job/650673；bgi-newmedia-2027→https://genomics.zhiye.com/；deepblue-storyboard-2027→https://www.shushuqiuzhi.com/position/454902；deepblue-storyboard-2027→https://career.nankai.edu.cn/correcruit/content/id/116767.html；damenglongtu-ae-video-2027-shenzhen→https://jy.gzhu.edu.cn/index.php/web/index/jobs-brief-detail?id=SXUXSWA；damenglongtu-ae-video-2027-shenzhen→https://app.mokahr.com/campus-recruitment/damenglongtu/36328；damenglongtu-ae-video-2027-shenzhen→https://www.dodjoy.com/；kuro-storyboard-2027→https://kurogame.jobs.feishu.cn/campus/position/7674878862292453695/detail；kuro-storyboard-2027→https://jy.gzhu.edu.cn/index.php/web/Index/jobs-brief-detail?id=18266；kuro-storyboard-2027→https://campus.niuqizp.com/job-vm85aNLML.html；insta360-ai-visual-designer-2027→https://arashivision.jobs.feishu.cn/campus/m/position/7663464224874268982/detail；wondershare-ai-video-designer-intern-2027→https://wondersharecampus.zhiye.com/jobs?1=%5B%7B%22id%22%3A%224%22%2C%22label%22%3A%22%E8%AE%BE%E8%AE%A1%E7%B1%BB%22%7D%5D；wondershare-ai-video-designer-intern-2027→https://www.wondershare.cn/about/join-us.html；moke-aigc-ad-video-2027→https://www.shushuqiuzhi.com/position/384060；v3-star-digital→https://www.liepin.com/job/1984999003.shtml；v3-fangcun→https://m.zhipin.com/zhaopin/4bd4ea16ae21587a1H163dS1Ew~~/；v3-tengyu→https://www.shushuqiuzhi.com/article/179709；v3-zhining→https://m.zhipin.com/zhaopin/bb3fc4ed635e63851H1_2t26GA~~/；v3-kuaigou→https://m.zhipin.com/zhaopin/9ec1472a98c2b9611Hd50tu-Fg~~/；portfolio-links→https://linear.app/674/issue/674-302；portfolio-links→https://linear.app/674/issue/674-303。
- 原文工单引用（非归属裁决）: 674-302、674-303；group IDs: zone-narrative-20261014、zone-video-20261014、zone-visual-20261014、zone-review-20261014、zone-creative-20261014、v2-category-narrative-director、v2-category-narrative-comic、v2-category-narrative-writer、v2-category-visual-gameart、v2-category-visual-marketing、v2-category-video-game、v2-category-video-product、v2-category-video-unknown、v2-category-creative-drama、v2-category-creative-brand、v2-category-review-adjacent、v2-category-review-governance、portfolio-center-674、portfolio-group-fz、portfolio-group-ll、portfolio-group-independent、portfolio-group-method、zone-ops-20261017、zone-pa-20261017。

### `15-总思路/世界观设计_社会组织与地点体量树_小说电影对比.canvas`
- blob `3f980aa48e45feb4c21818c74e6b692eaa800f88`; 27节点/21边；types{group:3,text:24}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `ac260b0000000016`、`ac260b0000000001`、`ac260b0000000002`、`ac260b0000000004`、`ac260b0000000006`、`ac260b0000000008`、`ac260b0000000010`、`ac260b0000000012`、`ac260b0000000014`、`ac260b0000000032`、`ac260b0000000017`、`ac260b0000000018`、`ac260b0000000020`、`ac260b0000000022`、`ac260b0000000024`、`ac260b0000000026`、`ac260b0000000028`、`ac260b0000000030`、`ac260b0000000048`、`ac260b0000000033`、`ac260b0000000034`、`ac260b0000000036`、`ac260b0000000038`、`ac260b0000000040`、`ac260b0000000042`、`ac260b0000000044`、`ac260b0000000046`.
- V4 edges: `ac260b0000000003:ac260b0000000001>ac260b0000000002`、`ac260b0000000005:ac260b0000000001>ac260b0000000004`、`ac260b0000000007:ac260b0000000001>ac260b0000000006`、`ac260b0000000009:ac260b0000000001>ac260b0000000008`、`ac260b0000000011:ac260b0000000001>ac260b0000000010`、`ac260b0000000013:ac260b0000000001>ac260b0000000012`、`ac260b0000000015:ac260b0000000001>ac260b0000000014`、`ac260b0000000019:ac260b0000000017>ac260b0000000018`、`ac260b0000000021:ac260b0000000017>ac260b0000000020`、`ac260b0000000023:ac260b0000000017>ac260b0000000022`、`ac260b0000000025:ac260b0000000017>ac260b0000000024`、`ac260b0000000027:ac260b0000000017>ac260b0000000026`、`ac260b0000000029:ac260b0000000017>ac260b0000000028`、`ac260b0000000031:ac260b0000000017>ac260b0000000030`、`ac260b0000000035:ac260b0000000033>ac260b0000000034`、`ac260b0000000037:ac260b0000000033>ac260b0000000036`、`ac260b0000000039:ac260b0000000033>ac260b0000000038`、`ac260b0000000041:ac260b0000000033>ac260b0000000040`、`ac260b0000000043:ac260b0000000033>ac260b0000000042`、`ac260b0000000045:ac260b0000000033>ac260b0000000044`、`ac260b0000000047:ac260b0000000033>ac260b0000000046`.
- File refs: 。
- Wikilinks: ac260b0000000004→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_武侠社会_包含树与世界影响体量.md／《青山》研究正本；ac260b0000000038→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/QS_334_R23_世界影响体量W分层总图_20261115.canvas／R23 W体量图；ac260b0000000038→07-Codex大脑库/skills/obsidian-canvas-layout/SKILL.md／Canvas排版 Skill v1.5.1；ac260b0000000038→15-总思路/总思路.canvas／返回总思路。
- Markdown refs: 。
- URLs: ac260b0000000038→https://linear.app/674/issue/674-334。
- 原文工单引用（非归属裁决）: 674-334；group IDs: ac260b0000000016、ac260b0000000032、ac260b0000000048。

### `15-总思路/就业.canvas`
- blob `5d2b1c257f0433008aac72be3c2d430f150c4b40`; 26节点/9边；types{group:1,file:4,text:21}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `0b4ee8fb9b64d573`、`8b23e363d34fa4a3`、`49e2828a1a28616d`、`facdf82be51ff8cb`、`ec7aa6b27cd31457`、`6889c9e4f36a8c94`、`becad38f1b40727a`、`c47963994946ecf7`、`02bdafe2deaeb061`、`3209370637dab6bb`、`146cde0456404c07`、`c4ed55fc600f60da`、`6e8feb65450abc66`、`e2a9766a11c59841`、`5a9e9d5dcb2c27c9`、`ceaa459c4389956b`、`2567f447fad11abc`、`c062a5d2ea583f6f`、`8890e3c3718bbc67`、`8d7bc465263ac67b`、`ff9f4ee5fc3cce02`、`7412f84626069a84`、`50330a2ae2d52d52`、`d7925bc27126436d`、`0befa1aaba43aaff`、`623cee54dc0cbefd`.
- V4 edges: `8b21c3374c975ca8:c47963994946ecf7>02bdafe2deaeb061`、`1482e682ec1d818e:c47963994946ecf7>ec7aa6b27cd31457`、`3abe373691282efa:3209370637dab6bb>146cde0456404c07`、`5cb2c552871e81fe:02bdafe2deaeb061>6889c9e4f36a8c94`、`eac03ffc6e4d5242:ec7aa6b27cd31457>facdf82be51ff8cb`、`a2026af3b65ac6a8:3209370637dab6bb>8d7bc465263ac67b`、`44f0e357fe492716:3209370637dab6bb>e2a9766a11c59841`、`e51d70793963145a:ff9f4ee5fc3cce02>8890e3c3718bbc67`、`c93d16f766fe63dd:c47963994946ecf7>becad38f1b40727a`.
- File refs: 8b23e363d34fa4a3→方/07_素材图/临时截图/Pasted image 20260915144548.png；49e2828a1a28616d→方/07_素材图/临时截图/Pasted image 20260915144518.png；50330a2ae2d52d52→方/07_素材图/临时截图/Pasted image 20260915160429.png；0befa1aaba43aaff→方/07_素材图/临时截图/Pasted image 20260915144208.png。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 0b4ee8fb9b64d573。

### `15-总思路/已看电影_GES世界体量与故事构成_15片研究.canvas`
- blob `d680f358293a792b46881bef1a7c3c3d64ad2a7b`; 34节点/5边；types{group:6,text:28}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `ges26000000000001`、`ges26000000000002`、`ges26000000000003`、`ges26000000000004`、`ges26000000000005`、`ges26000000000009`、`ges26000000000010`、`ges26000000000011`、`ges26000000000012`、`ges26000000000013`、`ges26000000000014`、`ges26000000000015`、`ges26000000000016`、`ges26000000000017`、`ges26000000000018`、`ges26000000000019`、`ges26000000000020`、`ges26000000000021`、`ges26000000000022`、`ges26000000000023`、`ges26000000000024`、`ges26000000000025`、`ges26000000000026`、`ges26000000000027`、`ges26000000000028`、`ges26000000000029`、`ges26000000000030`、`ges26000000000031`、`ges26000000000032`、`ges26000000000033`、`ges26000000000034`、`ges26000000000035`、`ges26000000000036`、`ges26000000000039`.
- V4 edges: `ges26000000000006:ges26000000000002>ges26000000000003`、`ges26000000000007:ges26000000000002>ges26000000000004`、`ges26000000000008:ges26000000000002>ges26000000000005`、`ges26000000000037:ges26000000000033>ges26000000000035`、`ges26000000000038:ges26000000000034>ges26000000000036`.
- File refs: 。
- Wikilinks: ges26000000000039→15-总思路/已看电影_GES世界体量与故事构成_15片研究_20261116.md／15片电影研究正本；ges26000000000039→15-总思路/世界观体量G与世界影响W_双标尺_跨作品比较_20261116.md／G＋W双标尺；ges26000000000039→15-总思路/总思路.canvas／总思路。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: ges26000000000001、ges26000000000009、ges26000000000015、ges26000000000021、ges26000000000027、ges26000000000032。

### `15-总思路/总思路.canvas`
- blob `43738a7a951cef80bac6c52baf337bd2ba97051e`; 169节点/36边；types{group:9,file:18,text:142}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `ccb2214a207a3c6f`、`dc9445b3eca21ab6`、`71e4bf4f287e7e32`、`d5d40aab0e924762`、`79df03f3529d74a5`、`1201bae8c9439bf0`、`977f5089d1fcaeba`、`12878bcdab4ecea3`、`586674e393f9f801`、`4f83fcc8a2f93410`、`f751c7fe253323d6`、`d70f78219ad56a39`、`577de47d67c886e9`、`ffad2a3b392724b7`、`152a3935649313af`、`bbfd953fd760b32a`、`dd46915542dda7ae`、`5946d11dc5019d3f`、`b00f45d61157dd92`、`fb4b45a6b01ab2d1`、`ba1716eb0f62cda9`、`0f06362496645275`、`ebc3852e1079024c`、`ce92d8dcc14e548b`、`c8337a7def5faedc`、`e401edda8a8924d6`、`31668caf0a255d87`、`186aeade3a7a4361`、`e8f538f9f947657a`、`aee8f4f710a09a35`、`b2821c4f0609f29a`、`e38c410f793fab3b`、`49432d23d5746371`、`36bfbd72d2a14dfb`、`a887dd853af8f043`、`0154f66fd1953988`、`e7b3ddb76e5f1ad4`、`57319bef2acaa222`、`2eb248a42b7d77ce`、`8a2a45e0a2fc1352`、`34b004ecf5bbe61b`、`e7d3c69ef515c9d3`、`b00db06b3b39f379`、`48c01cbeabce49e9`、`1517ac48e9eba62d`、`66de0deddc72b7a3`、`ae74b5b4ea32d894`、`1173b0c96e157b31`、`133adc5c3e25dad0`、`134f47838c9280bc`、`0f37b3342dbf4f72`、`7a6d8cf442582f04`、`ece1ba86ee81a9ea`、`98440c4f250c0801`、`f75d891bcec4fdab`、`642957cb21d2bbc3`、`c37f575ad3d09f89`、`969eb00242758794`、`d1c18b3264baa9c6`、`48d735303c318476`、`c1aa9e120f38ee73`、`29fe0b2bd10cc39f`、`6b97b1d2bb62b1bd`、`0ab9af80c0b4f2ce`、`61021a1e6cd0f0f6`、`6742e1cdb4c82a87`、`48771f718ed49520`、`407b106b0c345390`、`c4146c01662838cb`、`b2f9315e80eea7ee`、`39f9efa2ce5c9742`、`e334d550ffef3986`、`eb84ff4356f84457`、`17442690c6514e17`、`bfca6f77acc659b5`、`e450ffd1feb88ddc`、`e67b8818f683cfb9`、`1b35505bcf7f36f4`、`7f1e5bdbcf97c711`、`43745c503fafe950`、`ab3b2dc81fd1ab8d`、`5e672d8b091b4721`、`a0ac00c4c8764249`、`3eaadc8d628bf758`、`d62c1c8a9bbefabe`、`add5bfcbcd7ef531`、`784f7f7081d4ed4a`、`aa4bc1b4d18fcef8`、`92a3a442980a9cba`、`1de3130442ec3e83`、`e3f1c1748574c80f`、`41c6dcd7e0dff4ec`、`81483ef2cd543116`、`bc35916670dc7c43`、`55b154572c6c6d10`、`846778a36a1ce4c5`、`aff71d0a4663d834`、`3ce65074b26a8da1`、`ab60eed3bf34fb6f`、`ea47498c5f7db70f`、`115b082c0e8ef504`、`c195a1626386bafc`、`ec9160aa4a31356a`、`dcd37e29e099dc0c`、`05541e577b3bcf25`、`1a87345006ea12f5`、`cf13529199b676a0`、`678f22f8c3b8b5f0`、`f2e6909cfacc62a0`、`c548b2e592886fd8`、`ab52988c4cbb7970`、`6e3957f6f9e93490`、`6892237fd4913d74`、`00747374fee55ea1`、`8d2f8c48ef6d4025`、`9e4220ecca4980d8`、`8ba8b542bb853895`、`ee863ed65aa5e7f8`、`585a526a4f7326ab`、`77c1aafa641dd250`、`74496e920c0e965e`、`f4af476207d85f10`、`00f76864ff8decea`、`b4128108f0605b48`、`b00fe251085ba33c`、`354bb0f2ec1b48b2`、`067d8b19937483fe`、`9ddbe1486c39dc65`、`3666dc06c5f5bed2`、`6de3d72833168d65`、`19f54022fad82d42`、`0d3cf0543afc5ed1`、`2ad88d5fc92bbca1`、`773e565ce31ce4b4`、`a0ba2783fdc38422`、`a53818ceeb94a31d`、`709f3b901aa367d8`、`9feb209055e658ce`、`de715c40423a8383`、`06f4e700990a0b6c`、`6cc85dfc9ab73c80`、`b33e84267d837130`、`cfb1d375df492953`、`1b9e2fe4675eef8f`、`6d42f25802f589bb`、`7ecac6ffdc1ef21f`、`05b5063c9e1cd7db`、`0d4e115cbec152d9`、`e73046c56ada15eb`、`981703e8c6bd111f`、`21537ae651698c25`、`3b3902aafffd4ff4`、`13b7341dc7fba496`、`f55f4b7d02922f28`、`431ccad30cda75e5`、`b4b67ff5e1b8de4c`、`c32e2ef36e0e201e`、`6b78d3460edc5030`、`a830f0cb82b41c41`、`1251463ccfac04e0`、`9d0755ded9a2866f`、`cc4ff7d6441fc551`、`66faca5c50a0ee0a`、`139722e30ac9c60a`、`f03e56078ea09f49`、`ac260b0000000049`、`a5d9e7c0b11424af`、`qsauto_main20261128`、`qsauto_link20261128`.
- V4 edges: `67f0ef3d3a75c35f:00f76864ff8decea>8d2f8c48ef6d4025`、`b0d39abea357b5e6:74496e920c0e965e>8ba8b542bb853895`、`7c16c787f5db4fa9:8ba8b542bb853895>00f76864ff8decea`、`88aaed0ee727e95c:8ba8b542bb853895>00747374fee55ea1`、`75e08a96f773aef2:ee863ed65aa5e7f8>aff71d0a4663d834`、`7fab072c4e921c5c:ee863ed65aa5e7f8>1a87345006ea12f5`、`b4b3b7e4e55588aa:1a87345006ea12f5>585a526a4f7326ab`、`0002ddd11958835f:aff71d0a4663d834>115b082c0e8ef504`、`c94e3b0f1380ba5f:aff71d0a4663d834>846778a36a1ce4c5`、`4fbf08ccd54bbb0a:aff71d0a4663d834>41c6dcd7e0dff4ec`、`7f8d8425b6384327:115b082c0e8ef504>dcd37e29e099dc0c`、`49f5e84351955710:586674e393f9f801>1201bae8c9439bf0`、`a30fff0016afb3bf:cf13529199b676a0>977f5089d1fcaeba`、`c030e8d3985122ee:977f5089d1fcaeba>ab60eed3bf34fb6f`、`88df0314c57eb8b6:a53818ceeb94a31d>7ecac6ffdc1ef21f`、`346ffed9984b29ca:7ecac6ffdc1ef21f>05b5063c9e1cd7db`、`374b41d2236e061c:7ecac6ffdc1ef21f>6d42f25802f589bb`、`d08bbd9430426714:f2e6909cfacc62a0>139722e30ac9c60a`、`2bf5c9f3b73271ca:139722e30ac9c60a>f03e56078ea09f49`、`a854f795499b5373:9feb209055e658ce>d5d40aab0e924762`、`e66d8ea31e81cd85:9feb209055e658ce>de715c40423a8383`、`1bbe8da812b168c0:ae74b5b4ea32d894>969eb00242758794`、`6a0364068016cefe:1173b0c96e157b31>ece1ba86ee81a9ea`、`f12e01196542a835:1173b0c96e157b31>98440c4f250c0801`、`d53428da66141152:98440c4f250c0801>969eb00242758794`、`fe477316f18c97da:98440c4f250c0801>48c01cbeabce49e9`、`d2607589914e7093:1173b0c96e157b31>8a2a45e0a2fc1352`、`29831d32df203dd2:969eb00242758794>5e672d8b091b4721`、`9d54b35a00774274:1173b0c96e157b31>642957cb21d2bbc3`、`56db494ddc508fb4:34b004ecf5bbe61b>e7d3c69ef515c9d3`、`35c667da5fbee365:0f06362496645275>ce92d8dcc14e548b`、`ca51463c550f11ca:b4128108f0605b48>19f54022fad82d42`、`65f51155d2396030:19f54022fad82d42>0d3cf0543afc5ed1`、`f5a91025d174968c:0d3cf0543afc5ed1>b00fe251085ba33c`、`a5d9e7c0b11424bf:ac260b0000000049>a5d9e7c0b11424af`、`qsauto_main_e20261128:qsauto_main20261128>qsauto_link20261128`.
- File refs: 4f83fcc8a2f93410→方/07_素材图/临时截图/Pasted image 20260912021220.png；f751c7fe253323d6→方/07_素材图/临时截图/Pasted image 20260912021224.png；fb4b45a6b01ab2d1→方/07_素材图/临时截图/Pasted image 20260912021408.png；e401edda8a8924d6→15-总思路/就业.canvas；0ab9af80c0b4f2ce→方/07_素材图/临时截图/Pasted image 20260912015159.png；e67b8818f683cfb9→方/07_素材图/临时截图/Pasted image 20260912012728.png；1b35505bcf7f36f4→方/07_素材图/临时截图/Pasted image 20260912021123.png；ab3b2dc81fd1ab8d→方/07_素材图/临时截图/Pasted image 20260912015558.png；a0ac00c4c8764249→方/07_素材图/临时截图/Pasted image 20260912015325.png；aa4bc1b4d18fcef8→方/07_素材图/临时截图/Pasted image 20260912011756.png；1de3130442ec3e83→方/07_素材图/临时截图/Pasted image 20260912012931.png；e3f1c1748574c80f→方/07_素材图/临时截图/Pasted image 20260912011454.png；9ddbe1486c39dc65→方/07_素材图/临时截图/Pasted image 20260913054317.jpg；3666dc06c5f5bed2→方/07_素材图/临时截图/Pasted image 20260913054319.jpg；e73046c56ada15eb→方/07_素材图/临时截图/Pasted image 20260913054321.jpg；ac260b0000000049→15-总思路/世界观设计_社会组织与地点体量树_小说电影对比.canvas；a5d9e7c0b11424af→15-总思路/青山_R24_全组织世界体量树_思维导图.canvas；qsauto_link20261128→青山库_十元版/问题状态总树.canvas。
- Wikilinks: 152a3935649313af→视觉化；31668caf0a255d87→aix3元；1517ac48e9eba62d→之后时间分配；66de0deddc72b7a3→任务整理；48771f718ed49520→十元作用。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: ccb2214a207a3c6f、dc9445b3eca21ab6、71e4bf4f287e7e32、d5d40aab0e924762、79df03f3529d74a5、1201bae8c9439bf0、977f5089d1fcaeba、12878bcdab4ecea3、586674e393f9f801。

### `15-总思路/想睡觉_15点发散.canvas`
- blob `edf15135cd0373ce0b3099d67265b1989e2ed30b`; 16节点/15边；types{text:16}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `center`、`n01`、`n02`、`n03`、`n04`、`n05`、`n06`、`n07`、`n08`、`n09`、`n10`、`n11`、`n12`、`n13`、`n14`、`n15`.
- V4 edges: `e01:center>n01`、`e02:center>n02`、`e03:center>n03`、`e04:center>n04`、`e05:center>n05`、`e06:center>n06`、`e07:center>n07`、`e08:center>n08`、`e09:center>n09`、`e10:center>n10`、`e11:center>n11`、`e12:center>n12`、`e13:center>n13`、`e14:center>n14`、`e15:center>n15`.
- File refs: 。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。

### `15-总思路/未命名 1/中心发散_十元标注_灰紫青机械生命_R1-R3参考图版.canvas`
- blob `a543816818f515d56c5d66cc4ec7d1bc690354a4`; 130节点/60边；types{link:61,file:4,text:65}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `cb3065ca38089f6a`、`839faf3e8274f876`、`center_img`、`center_core`、`legend`、`readme`、`ten_00`、`seed_00_00`、`seed_00_01`、`ten_01`、`seed_01_00`、`seed_01_01`、`ten_02`、`seed_02_00`、`seed_02_01`、`ten_03`、`seed_03_00`、`seed_03_01`、`ten_04`、`seed_04_00`、`seed_04_01`、`ten_05`、`seed_05_00`、`seed_05_01`、`ten_06`、`seed_06_00`、`seed_06_01`、`ten_07`、`seed_07_00`、`seed_07_01`、`ten_08`、`seed_08_00`、`seed_08_01`、`ten_09`、`seed_09_00`、`seed_09_01`、`rounds_status`、`ref_00_00`、`refnote_00_00`、`ref_00_01`、`refnote_00_01`、`ref_00_02`、`refnote_00_02`、`ref_01_00`、`refnote_01_00`、`refnote_01_01`、`refnote_01_02`、`ref_02_00`、`refnote_02_00`、`ref_02_01`、`refnote_02_01`、`ref_02_02`、`refnote_02_02`、`ref_03_00`、`refnote_03_00`、`refnote_04_00`、`ref_04_01`、`refnote_04_01`、`ref_04_02`、`refnote_04_02`、`ref_05_00`、`refnote_05_00`、`ref_05_01`、`refnote_05_01`、`ref_05_02`、`refnote_05_02`、`ref_06_00`、`refnote_06_00`、`ref_06_01`、`refnote_06_01`、`ref_06_02`、`refnote_06_02`、`ref_07_00`、`refnote_07_00`、`ref_07_01`、`refnote_07_01`、`ref_07_02`、`refnote_07_02`、`ref_08_00`、`refnote_08_00`、`refnote_08_01`、`ref_08_02`、`refnote_08_02`、`ref_09_00`、`refnote_09_00`、`ref_09_01`、`refnote_09_01`、`refnote_09_02`、`5455311bae5ddfad`、`e4a316c12fb7329a`、`ref_08_01`、`8834f53ffa7f77b6`、`5af4b0a7a912e878`、`dd74e31f22c07469`、`d72d6cdde76f4264`、`ca4925a1fe60aba0`、`3535bcd0168928b3`、`2e8f1611d083f892`、`ref_01_01`、`3065750c80750eb0`、`ref_09_02`、`e32e92569c43a08b`、`be229eb181aeb143`、`f36e4068fada21f7`、`0ce05530962af197`、`8691e33d76c079aa`、`9f60dbc4a0975f88`、`a90f71bb352115f7`、`cc576503cb467067`、`cfc6dc204ba51a95`、`ref_01_02`、`92cf9cf854a5ae4b`、`d5f205234cabb4ce`、`ref_03_01`、`c553a2d9e5c2eb48`、`refnote_03_02`、`ref_03_02`、`refnote_03_01`、`0289f0aa17d2e1ed`、`0f29e7035fd5384b`、`ref_04_00`、`fcf32c3e65679af5`、`eaae7e7a4b0f505a`、`33d96a6f72d971ce`、`0389136d9d3d81ab`、`8d19dccf5bd0926a`、`cc245d4807a418ee`、`ecdc003e1b0a14c2`、`f87009f75db71b5a`、`ef4f36d2d0a97304`.
- V4 edges: `e_center_00:center_core>ten_00`、`e_00_00:ten_00>seed_00_00`、`e_00_01:ten_00>seed_00_01`、`e_center_01:center_core>ten_01`、`e_01_00:ten_01>seed_01_00`、`e_01_01:ten_01>seed_01_01`、`e_center_02:center_core>ten_02`、`e_02_00:ten_02>seed_02_00`、`e_02_01:ten_02>seed_02_01`、`e_center_03:center_core>ten_03`、`e_03_00:ten_03>seed_03_00`、`e_03_01:ten_03>seed_03_01`、`e_center_04:center_core>ten_04`、`e_04_00:ten_04>seed_04_00`、`e_04_01:ten_04>seed_04_01`、`e_center_05:center_core>ten_05`、`e_05_00:ten_05>seed_05_00`、`e_05_01:ten_05>seed_05_01`、`e_center_06:center_core>ten_06`、`e_06_00:ten_06>seed_06_00`、`e_06_01:ten_06>seed_06_01`、`e_center_07:center_core>ten_07`、`e_07_00:ten_07>seed_07_00`、`e_07_01:ten_07>seed_07_01`、`e_center_08:center_core>ten_08`、`e_08_00:ten_08>seed_08_00`、`e_08_01:ten_08>seed_08_01`、`e_center_09:center_core>ten_09`、`e_09_00:ten_09>seed_09_00`、`e_09_01:ten_09>seed_09_01`、`eref_00_00:ten_00>ref_00_00`、`eref_00_01:ten_00>ref_00_01`、`eref_00_02:ten_00>ref_00_02`、`eref_01_00:ten_01>ref_01_00`、`eref_01_01:ten_01>ref_01_01`、`eref_01_02:ten_01>ref_01_02`、`eref_02_00:ten_02>ref_02_00`、`eref_02_01:ten_02>ref_02_01`、`eref_02_02:ten_02>ref_02_02`、`eref_03_00:ten_03>ref_03_00`、`eref_03_01:ten_03>ref_03_01`、`eref_03_02:ten_03>ref_03_02`、`eref_04_00:ten_04>ref_04_00`、`eref_04_01:ten_04>ref_04_01`、`eref_04_02:ten_04>ref_04_02`、`eref_05_00:ten_05>ref_05_00`、`eref_05_01:ten_05>ref_05_01`、`eref_05_02:ten_05>ref_05_02`、`eref_06_00:ten_06>ref_06_00`、`eref_06_01:ten_06>ref_06_01`、`eref_06_02:ten_06>ref_06_02`、`eref_07_00:ten_07>ref_07_00`、`eref_07_01:ten_07>ref_07_01`、`eref_07_02:ten_07>ref_07_02`、`eref_08_00:ten_08>ref_08_00`、`eref_08_01:ten_08>ref_08_01`、`eref_08_02:ten_08>ref_08_02`、`eref_09_00:ten_09>ref_09_00`、`eref_09_01:ten_09>ref_09_01`、`eref_09_02:ten_09>ref_09_02`.
- File refs: center_img→十元灵感墙_灰紫青机械生命_R1-R3参考图版/assets/灰紫青机械生命_参考图.png；fcf32c3e65679af5→方/07_素材图/临时截图/Pasted image 20260917120502.png；0389136d9d3d81ab→方/07_素材图/临时截图/Pasted image 20260917120534.jpg；8d19dccf5bd0926a→方/07_素材图/临时截图/Pasted image 20260917120550.png。
- Wikilinks: 。
- Markdown refs: 。
- URLs: cb3065ca38089f6a→https://www.pinterest.com/pin/1128644356623806351/；839faf3e8274f876→https://cdnb.artstation.com/p/assets/images/images/074/559/887/large/cristina-martinez-behemoth-2.jpg?1712345455；ref_00_00→https://gradshow.artcenter.edu/project/miles-ogden/project-parasite；ref_00_01→https://videogamesartwork.com/games/borderlands-2/mimics；ref_00_02→https://www.deviantart.com/madness8/art/Mecha-Sharkjira-Render-924157107；ref_01_00→https://www.creativeuncut.com/gallery-38/ow2-null-sector-behemoth-concept.html；ref_02_00→https://www.pablander.com/project/the-ovars；ref_02_01→https://miguelmartinez.artstation.com/projects/oPv6q；ref_02_02→https://www.beastsofwar.com/scifi/mighty-hq-models-olmecs-the-drowned-earth-soon/；ref_03_00→https://note.com/books_channel/n/n59e0c75c5093；ref_04_01→https://www.artstation.com/artwork/yJ45XO；ref_04_02→https://ar.pinterest.com/estefyub0/bajoterra/；ref_05_00→https://promptbase.com/prompt/robotic-animal-blueprints；ref_05_01→https://steamcommunity.com/sharedfiles/filedetails/?id=3092439068；ref_05_02→https://mail.creativeuncut.com/gallery-31/na-medium-quadruped-machine.html；ref_06_00→https://www.therookies.co/entries/7959；ref_06_01→https://www.cgtrader.com/3d-models/animal/mammal/damaged-robot-dog-sculpture；ref_06_02→https://www.pinterest.com/pin/blade-wolf-concept-art-metal-gear-rising-revengeance-art-gallery-in-2025--902549581585753241/；ref_07_00→https://deinyz.artstation.com/projects/aolrlR；ref_07_01→https://ucomproductions.artstation.com/projects/nQkoB9；ref_07_02→https://www.deviantart.com/lestoidea2/art/Mechanical-Dragon-978353073；ref_08_00→https://alejandro_xyz.artstation.com/projects/9Bmxro；ref_08_02→https://www.artstation.com/artwork/WmxO6N；ref_09_00→https://onedeskcreations3.artstation.com/projects/mARdaY；ref_09_01→https://alejandro_xyz.artstation.com/projects/b0KL4o；5455311bae5ddfad→https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/10f356f3-2af7-45f1-95d9-3146812dcd90/dg6hi29-57b79a2e-854a-4534-aa4b-38464e4b65d9.jpg/v1/fill/w_1280,h_631,q_75,strp/mechanical_dragon_by_lestoidea2_dg6hi29-fullview.jpg?token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ1cm46YXBwOjdlMGQxODg5ODIyNjQzNzNhNWYwZDQxNWVhMGQyNmUwIiwiaXNzIjoidXJuOmFwcDo3ZTBkMTg4OTgyMjY0MzczYTVmMGQ0MTVlYTBkMjZlMCIsIm9iaiI6W1t7ImhlaWdodCI6Ijw9NjMxIiwicGF0aCI6Ii9mLzEwZjM1NmYzLTJhZjctNDVmMS05NWQ5LTMxNDY4MTJkY2Q5MC9kZzZoaTI5LTU3Yjc5YTJlLTg1NGEtNDUzNC1hYTRiLTM4NDY0ZTRiNjVkOS5qcGciLCJ3aWR0aCI6Ijw9MTI4MCJ9XV0sImF1ZCI6WyJ1cm46c2VydmljZTppbWFnZS5vcGVyYXRpb25zIl19.PDCXrh9snhl2FmGgqTauEsHejkeofNEyUW_LCdSmvLs；e4a316c12fb7329a→https://cdnb.artstation.com/p/assets/images/images/101/514/293/large/alejandro-mendez-giga-mecha-14-06-standard-v2-2x.jpg?1786476056；ref_08_01→https://www.pinterest.com/pin/125889752078329545/；8834f53ffa7f77b6→https://cdna.artstation.com/p/assets/images/images/024/047/996/large/ulysse-murray-futuristic-raptor-man-concept-blue-w-grey-background.jpg?1581151443；5af4b0a7a912e878→https://cdna.artstation.com/p/assets/images/images/074/559/854/large/cristina-martinez-behemoth.jpg?1712345335；dd74e31f22c07469→https://images.beastsofwar.com/2024/06/Screenshot-2022-08-01-at-10.54.22.png；d72d6cdde76f4264→https://cdna.artstation.com/p/assets/images/images/005/821/092/large/miguel-angel-martinez-horizon-zero-dawn-shell-walker-concept-art-1.jpg?1493991566；ca4925a1fe60aba0→https://cdna.artstation.com/p/assets/images/images/005/821/098/large/miguel-angel-martinez-horizon-zero-dawn-shell-walker-concept-art-4.jpg?1493991600；3535bcd0168928b3→https://cdnb.artstation.com/p/assets/images/images/005/831/207/large/miguel-angel-martinez-horizon-zero-dawn-shell-walker-concept-art-7-miguel.jpg?1494073066；2e8f1611d083f892→https://cdnb.artstation.com/p/assets/images/images/005/821/125/large/miguel-angel-martinez-horizon-zero-dawn-shell-walker-concept-art-10.jpg?1493991727；ref_01_01→https://www.pinterest.com/pin/artstation-lies-of-p-concept-art-kim-seongcheol-in-2025--719872321727072140/；3065750c80750eb0→https://cdna.artstation.com/p/marketplace/presentation_assets/005/811/626/medium/file.jpg?1788333324；ref_09_02→https://www.artstation.com/marketplace/p/WjWb6/white-armor-robot-3d-model-cinematic-video-concept；e32e92569c43a08b→https://cdna.artstation.com/p/assets/images/images/101/514/502/large/alejandro-mendez-giga-mecha-39-06-standard-v2-2x.jpg?1786476489；be229eb181aeb143→https://cdnb.artstation.com/p/assets/images/images/092/494/801/large/one-desk-creations-dadsd.webp?1759827391；f36e4068fada21f7→https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/9ca893e3-6a4e-41ea-969e-60b2e6bc4315/dfa7w6r-fd3e0d6f-5b1a-405f-967e-c27d257ffa4f.png/v1/fit/w_767,h_671/mecha_sharkjira_render_by_madness8_dfa7w6r-414w-2x.png?token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ1cm46YXBwOjdlMGQxODg5ODIyNjQzNzNhNWYwZDQxNWVhMGQyNmUwIiwiaXNzIjoidXJuOmFwcDo3ZTBkMTg4OTgyMjY0MzczYTVmMGQ0MTVlYTBkMjZlMCIsIm9iaiI6W1t7ImhlaWdodCI6Ijw9NjcxIiwicGF0aCI6Ii9mLzljYTg5M2UzLTZhNGUtNDFlYS05NjllLTYwYjJlNmJjNDMxNS9kZmE3dzZyLWZkM2UwZDZmLTViMWEtNDA1Zi05NjdlLWMyN2QyNTdmZmE0Zi5wbmciLCJ3aWR0aCI6Ijw9NzY3In1dXSwiYXVkIjpbInVybjpzZXJ2aWNlOmltYWdlLm9wZXJhdGlvbnMiXX0.ouT6mgs6IrUFkIfH5CHXQrz28uZKhgKURzT9Inl6M9Y；0ce05530962af197→https://artcenter.media.cleancatalog.io/public/media/image/aefb8018-f042-43a1-98e3-5cca8f2adc56.jpg；8691e33d76c079aa→https://artcenter.media.cleancatalog.io/public/media/image/26e1cc95-3bfc-4746-90a4-2f844d68971d.jpg；9f60dbc4a0975f88→https://www.creativeuncut.com/gallery-38/art/ow2-null-sector-behemoth-concept.jpg；a90f71bb352115f7→https://www.artstation.com/artwork/ZlRZKX?utm_source=Pinterest&utm_medium=organic；cc576503cb467067→https://www.pinterest.com/pin/1107463364646116783/；cfc6dc204ba51a95→https://www.pinterest.com/pin/706361522847001325/；ref_01_02→https://www.pinterest.com/pin/741616263622756924/；92cf9cf854a5ae4b→https://www.deviantart.com/darth-biomech/art/Biomechanical-species-611473509；d5f205234cabb4ce→https://assets.st-note.com/img/1698662479656-cO9Qlpn2U0.jpg?width=2000&height=2000&fit=bounds&quality=85；ref_03_01→https://www.deviantart.com/pickgameru/art/Futuristic-horse-971525803；c553a2d9e5c2eb48→https://assets.st-note.com/production/uploads/images/120321715/rectangle_large_type_2_401ca5c67f15b70ddc36ec78997c87d0.jpeg?width=2000&height=2000&fit=bounds&quality=85；ref_03_02→https://felopatershawky7.artstation.com/projects/L440bk；0289f0aa17d2e1ed→https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/e36b69a2-a218-4f43-97c0-dd316a21c699/dhxqhfq-9b241393-f9a6-48b4-a11d-18a8ea55434d.jpg/v1/fill/w_1128,h_708,q_70,strp/futuristic_passenger_aircraft_by_pickgameru_dhxqhfq-pre.jpg?token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ1cm46YXBwOjdlMGQxODg5ODIyNjQzNzNhNWYwZDQxNWVhMGQyNmUwIiwiaXNzIjoidXJuOmFwcDo3ZTBkMTg4OTgyMjY0MzczYTVmMGQ0MTVlYTBkMjZlMCIsIm9iaiI6W1t7ImhlaWdodCI6Ijw9MjQxMSIsInBhdGgiOiIvZi9lMzZiNjlhMi1hMjE4LTRmNDMtOTdjMC1kZDMxNmEyMWM2OTkvZGh4cWhmcS05YjI0MTM5My1mOWE2LTQ4YjQtYTExZC0xOGE4ZWE1NTQzNGQuanBnIiwid2lkdGgiOiI8PTM4NDAifV1dLCJhdWQiOlsidXJuOnNlcnZpY2U6aW1hZ2Uub3BlcmF0aW9ucyJdfQ.flabTYQa5TK3WU7leUkGTqBZXjIs8gs923Al5f49SqQ；ref_04_00→https://www.pinterest.com/pin/1010213760152285894/；eaae7e7a4b0f505a→https://ar.pinterest.com/pin/604115737499221060/；33d96a6f72d971ce→https://ar.pinterest.com/pin/604115737499221074/；cc245d4807a418ee→https://www.creativeuncut.com/gallery-22/mgrr-blade-wolf-concept.html?utm_source=Pinterest&utm_medium=organic；ecdc003e1b0a14c2→https://www.creativeuncut.com/gallery-22/art/mgrr-blade-wolf-concept.jpg；f87009f75db71b5a→https://www.pinterest.com/pin/314618723987107192/；ef4f36d2d0a97304→https://www.pinterest.com/pin/620863498663032821/。
- 原文工单引用（非归属裁决）: ；group IDs: 。

### `15-总思路/未命名 1/中心发散_十元标注_灰紫青机械生命.canvas`
- blob `61bb77771f2f102e2d47a5dea35764fcdbd0c0f4`; 34节点/30边；types{file:1,text:33}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `center_img`、`center_core`、`legend`、`readme`、`ten_00`、`seed_00_00`、`seed_00_01`、`ten_01`、`seed_01_00`、`seed_01_01`、`ten_02`、`seed_02_00`、`seed_02_01`、`ten_03`、`seed_03_00`、`seed_03_01`、`ten_04`、`seed_04_00`、`seed_04_01`、`ten_05`、`seed_05_00`、`seed_05_01`、`ten_06`、`seed_06_00`、`seed_06_01`、`ten_07`、`seed_07_00`、`seed_07_01`、`ten_08`、`seed_08_00`、`seed_08_01`、`ten_09`、`seed_09_00`、`seed_09_01`.
- V4 edges: `e_center_00:center_core>ten_00`、`e_00_00:ten_00>seed_00_00`、`e_00_01:ten_00>seed_00_01`、`e_center_01:center_core>ten_01`、`e_01_00:ten_01>seed_01_00`、`e_01_01:ten_01>seed_01_01`、`e_center_02:center_core>ten_02`、`e_02_00:ten_02>seed_02_00`、`e_02_01:ten_02>seed_02_01`、`e_center_03:center_core>ten_03`、`e_03_00:ten_03>seed_03_00`、`e_03_01:ten_03>seed_03_01`、`e_center_04:center_core>ten_04`、`e_04_00:ten_04>seed_04_00`、`e_04_01:ten_04>seed_04_01`、`e_center_05:center_core>ten_05`、`e_05_00:ten_05>seed_05_00`、`e_05_01:ten_05>seed_05_01`、`e_center_06:center_core>ten_06`、`e_06_00:ten_06>seed_06_00`、`e_06_01:ten_06>seed_06_01`、`e_center_07:center_core>ten_07`、`e_07_00:ten_07>seed_07_00`、`e_07_01:ten_07>seed_07_01`、`e_center_08:center_core>ten_08`、`e_08_00:ten_08>seed_08_00`、`e_08_01:ten_08>seed_08_01`、`e_center_09:center_core>ten_09`、`e_09_00:ten_09>seed_09_00`、`e_09_01:ten_09>seed_09_01`.
- File refs: center_img→十元灵感墙_灰紫青机械生命/assets/灰紫青机械生命_参考图.png。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。
<!-- CANVAS-V4-BATCH-A33-END -->

## Canvas V4 节点定位增量｜2026-12-09 R06-A34
<!-- CANVAS-V4-BATCH-A34-BEGIN -->
本批唯一未登记blob 13；当前尚缺 105；覆盖路径 13；失败 0。原Canvas只读；group不升格语义父子，边不升格理论关系，674仅原文引用。

### `15-总思路/睡觉.canvas`
- blob `f3e2055c624a2c2bc08be84c7a8d37e802862967`; 16节点/3边；types{text:13,file:3}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `02b4ac10316b4ff0`、`d356ab5f62725012`、`1f7f20b74b2cd2ca`、`99de3ad319a330e0`、`5e766cb51ac2e3d7`、`82528ed7e268cf87`、`f52f7e0b5e6a6d9c`、`fa4c8bb094dd1853`、`657b340ff99d508f`、`ec2685fdd4dcc2be`、`9300f7e77c9e337f`、`55e196374045ce0e`、`6d3f62b6edc5a152`、`7e11db24dfad62a0`、`26f917fc29c39c19`、`255034da8ce4d49c`.
- V4 edges: `c0b7102eb22dce86:ec2685fdd4dcc2be>9300f7e77c9e337f`、`997e6ec3516d13b4:ec2685fdd4dcc2be>fa4c8bb094dd1853`、`c44707ee68c4b56f:ec2685fdd4dcc2be>f52f7e0b5e6a6d9c`.
- File refs: 7e11db24dfad62a0→方/07_素材图/临时截图/Pasted image 20260913192710.png；26f917fc29c39c19→方/07_素材图/临时截图/Pasted image 20260913192714.png；255034da8ce4d49c→方/07_素材图/临时截图/Pasted image 20260913193335.png。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。

### `15-总思路/视频生成管理_LibTV_ComfyUI_Spool_R2_总览_20261122.canvas`
- blob `2bb19aa7a498d7efb597d855e28f480add87322d`; 40节点/20边；types{text:34,group:6}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `root`、`status`、`g-libtv`、`libtv-0`、`libtv-1`、`libtv-2`、`libtv-3`、`libtv-4`、`g-spool`、`spool-0`、`spool-1`、`spool-2`、`spool-3`、`spool-4`、`g-studio`、`studio-0`、`studio-1`、`studio-2`、`studio-3`、`studio-4`、`g-other`、`other-0`、`other-1`、`other-2`、`other-3`、`other-4`、`g-local`、`local-0`、`local-1`、`local-2`、`local-3`、`local-4`、`g-learning`、`learn-0`、`learn-1`、`learn-2`、`learn-3`、`learn-4`、`learn-5`、`stop`.
- V4 edges: `edge-1:libtv-0>libtv-1`、`edge-2:libtv-1>libtv-2`、`edge-3:libtv-2>libtv-3`、`edge-4:libtv-3>libtv-4`、`edge-5:spool-0>spool-1`、`edge-6:spool-1>spool-2`、`edge-7:spool-2>spool-3`、`edge-8:spool-3>spool-4`、`edge-9:studio-0>studio-1`、`edge-10:studio-1>studio-2`、`edge-11:studio-2>studio-3`、`edge-12:studio-3>studio-4`、`edge-13:other-0>other-1`、`edge-14:other-1>other-2`、`edge-15:other-2>other-3`、`edge-16:other-3>other-4`、`edge-17:local-0>local-1`、`edge-18:local-1>local-2`、`edge-19:local-2>local-3`、`edge-20:local-3>local-4`.
- File refs: 。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: 674-341、674-286；group IDs: g-libtv、g-spool、g-studio、g-other、g-local、g-learning。

### `15-总思路/青山_R24_全组织世界体量树_思维导图.canvas`
- blob `6246fc78651bb921c3e86061adc8cf1e424ec708`; 57节点/39边；types{group:15,text:39,file:3}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `W-ZONE`、`W-HUB`、`W-SOURCE`、`W-B1`、`W-B1-H`、`W-B1-A`、`W-B1-B`、`W-B2`、`W-B2-H`、`W-B2-A`、`W-B2-B`、`W-B3`、`W-B3-H`、`W-B3-A`、`W-B3-B`、`W-B4`、`W-B4-H`、`W-B4-A`、`W-B4-B`、`R-ZONE`、`R-HUB`、`R-SOURCE`、`R-B1`、`R-B1-H`、`R-B1-A`、`R-B1-B`、`R-B2`、`R-B2-H`、`R-B2-A`、`R-B2-B`、`R-B3`、`R-B3-H`、`R-B3-A`、`R-B3-B`、`R-B4`、`R-B4-H`、`R-B4-A`、`R-B4-B`、`P-ZONE`、`P-HUB`、`P-SOURCE`、`P-B1`、`P-B1-H`、`P-B1-A`、`P-B1-B`、`P-B2`、`P-B2-H`、`P-B2-A`、`P-B2-B`、`P-B3`、`P-B3-H`、`P-B3-A`、`P-B3-B`、`P-B4`、`P-B4-H`、`P-B4-A`、`P-B4-B`.
- V4 edges: `W-E-SOURCE:W-HUB>W-SOURCE`、`W-B1-E0:W-HUB>W-B1-H`、`W-B1-E1:W-B1-H>W-B1-A`、`W-B1-E2:W-B1-A>W-B1-B`、`W-B2-E0:W-HUB>W-B2-H`、`W-B2-E1:W-B2-H>W-B2-A`、`W-B2-E2:W-B2-A>W-B2-B`、`W-B3-E0:W-HUB>W-B3-H`、`W-B3-E1:W-B3-H>W-B3-A`、`W-B3-E2:W-B3-A>W-B3-B`、`W-B4-E0:W-HUB>W-B4-H`、`W-B4-E1:W-B4-H>W-B4-A`、`W-B4-E2:W-B4-A>W-B4-B`、`R-E-SOURCE:R-HUB>R-SOURCE`、`R-B1-E0:R-HUB>R-B1-H`、`R-B1-E1:R-B1-H>R-B1-A`、`R-B1-E2:R-B1-A>R-B1-B`、`R-B2-E0:R-HUB>R-B2-H`、`R-B2-E1:R-B2-H>R-B2-A`、`R-B2-E2:R-B2-A>R-B2-B`、`R-B3-E0:R-HUB>R-B3-H`、`R-B3-E1:R-B3-H>R-B3-A`、`R-B3-E2:R-B3-A>R-B3-B`、`R-B4-E0:R-HUB>R-B4-H`、`R-B4-E1:R-B4-H>R-B4-A`、`R-B4-E2:R-B4-A>R-B4-B`、`P-E-SOURCE:P-HUB>P-SOURCE`、`P-B1-E0:P-HUB>P-B1-H`、`P-B1-E1:P-B1-H>P-B1-A`、`P-B1-E2:P-B1-A>P-B1-B`、`P-B2-E0:P-HUB>P-B2-H`、`P-B2-E1:P-B2-H>P-B2-A`、`P-B2-E2:P-B2-A>P-B2-B`、`P-B3-E0:P-HUB>P-B3-H`、`P-B3-E1:P-B3-H>P-B3-A`、`P-B3-E2:P-B3-A>P-B3-B`、`P-B4-E0:P-HUB>P-B4-H`、`P-B4-E1:P-B4-H>P-B4-A`、`P-B4-E2:P-B4-A>P-B4-B`.
- File refs: W-SOURCE→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/QS_334_R24_全组织世界社会体量总树_20261115.canvas；R-SOURCE→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_组织采集分片/QS_334_R22_108对象包含隶属关系审核总表_20261115.md；P-SOURCE→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_组织采集分片/QS_334_R24_全组织世界体量树_终局整合阅读版_20261115.md。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: W-ZONE、W-B1、W-B2、W-B3、W-B4、R-ZONE、R-B1、R-B2、R-B3、R-B4、P-ZONE、P-B1、P-B2、P-B3、P-B4。

### `15-总思路/青山_R25_人物组织关系_阶段思维导图.canvas`
- blob `f58c9e6ece7495b92bd7782045914cac39369957`; 48节点/35边；types{text:41,file:2,group:5}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `R25-TITLE`、`R25-DATA`、`R25-R24`、`grp-0`、`QSP-0001`、`QSP-0002`、`QSP-0003`、`QSP-0004`、`QSP-0011`、`QSP-0027`、`QSP-0028`、`QSP-0029`、`grp-660`、`QSP-0005`、`QSP-0006`、`QSP-0007`、`QSP-0008`、`QSP-0009`、`QSP-0010`、`QSP-0012`、`QSP-0013`、`QSP-0021`、`QSP-0025`、`grp-1320`、`QSP-0014`、`QSP-0015`、`QSP-0016`、`QSP-0017`、`QSP-0018`、`QSP-0019`、`QSP-0020`、`grp-1980`、`QSP-0022`、`QSP-0023`、`QSP-0024`、`QSP-0026`、`ORG-HEADER`、`ORG-GROUP`、`ORG-QS21-007`、`ORG-QS21-035`、`ORG-QS21-030`、`ORG-QS21-020`、`ORG-QS21-033`、`ORG-QS21-031`、`ORG-QS21-063`、`ORG-QS21-075`、`ORG-QS21-091`、`ORG-QS22-N002`.
- V4 edges: `QSPR-VIS-001:QSP-0003>QSP-0001`、`QSPR-VIS-002:QSP-0003>QSP-0004`、`QSPR-VIS-003:QSP-0003>QSP-0027`、`QSPR-VIS-004:QSP-0003>QSP-0028`、`QSPR-VIS-005:QSP-0003>QSP-0029`、`QSPR-VIS-006:QSP-0003>QSP-0002`、`QSPR-VIS-007:QSP-0011>QSP-0002`、`QSPR-VIS-008:QSP-0005>QSP-0001`、`QSPR-VIS-009:QSP-0007>QSP-0009`、`QSPR-VIS-010:QSP-0006>QSP-0001`、`QSPR-VIS-011:QSP-0005>QSP-0006`、`QSPR-VIS-012:QSP-0013>QSP-0006`、`QSPR-VIS-013:QSP-0002>QSP-0001`、`QSPR-VIS-014:QSP-0005>QSP-0008`、`QSPR-VIS-015:QSP-0008>QSP-0001`、`QSPR-VIS-016:QSP-0025>QSP-0001`、`QSPR-VIS-017:QSP-0017>QSP-0014`、`QSPR-VIS-018:QSP-0017>QSP-0001`、`QSPR-VIS-019:QSP-0014>QSP-0016`、`QSPR-VIS-020:QSP-0015>QSP-0019`、`QSPR-VIS-021:QSP-0018>QSP-0013`、`QSPR-VIS-022:QSP-0022>QSP-0023`、`QSPR-VIS-023:QSP-0022>QSP-0001`、`QSPA-VIS-001:QSP-0003>ORG-QS21-007`、`QSPA-VIS-002:QSP-0004>ORG-QS21-035`、`QSPA-VIS-003:QSP-0005>ORG-QS21-030`、`QSPA-VIS-004:QSP-0006>ORG-QS21-030`、`QSPA-VIS-005:QSP-0011>ORG-QS21-020`、`QSPA-VIS-006:QSP-0014>ORG-QS21-033`、`QSPA-VIS-007:QSP-0017>ORG-QS21-031`、`QSPA-VIS-008:QSP-0009>ORG-QS21-063`、`QSPA-VIS-009:QSP-0022>ORG-QS21-075`、`QSPA-VIS-010:QSP-0023>ORG-QS21-075`、`QSPA-VIS-011:QSP-0022>ORG-QS21-091`、`QSPA-VIS-012:QSP-0026>ORG-QS22-N002`.
- File refs: R25-DATA→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_人物采集/青山_R25_人物系统_阶段总表_20261121.md；R25-R24→15-总思路/青山_R24_全组织世界体量树_思维导图.canvas。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: grp-0、grp-660、grp-1320、grp-1980、ORG-GROUP。

### `15-总思路/青山_R26_人物组织关系_阶段总图.canvas`
- blob `11f41bb310d7d2a5a4d1c6ece4af6f1e6167b10a`; 275节点/273边；types{group:21,text:252,file:2}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `R31-CHARACTER-MAIN-HUB`、`R26-ROOT`、`R26-STATE`、`R26-LINK-R25`、`R26-GRP-0`、`QSP-0001`、`QSP-0002`、`QSP-0003`、`QSP-0004`、`QSP-0011`、`QSP-0012`、`QSP-0013`、`QSP-0019`、`QSP-0020`、`QSP-0025`、`QSP-0026`、`QSP-0027`、`QSP-0028`、`QSP-0029`、`R26-GRP-720`、`QSP-0005`、`QSP-0006`、`QSP-0007`、`QSP-0014`、`QSP-0015`、`QSP-0016`、`QSP-0017`、`QSP-0018`、`QSP-0030`、`QSP-0031`、`QSP-0032`、`QSP-0033`、`R26-GRP-1440`、`QSP-0008`、`QSP-0009`、`QSP-0010`、`QSP-0021`、`QSP-0034`、`QSP-0035`、`QSP-0036`、`QSP-0040`、`QSP-0041`、`R26-GRP-2160`、`QSP-0037`、`QSP-0038`、`QSP-0039`、`R26-GRP-2880`、`QSP-0022`、`QSP-0023`、`QSP-0024`、`R26-ORG-GROUP`、`R26-ORG-QS21-007`、`R26-ORG-QS21-035`、`R26-ORG-QS21-030`、`R26-ORG-QS21-020`、`R26-ORG-QS21-033`、`R26-ORG-QS21-031`、`R26-ORG-QS21-063`、`R26-ORG-QS21-075`、`R26-ORG-QS21-091`、`R26-ORG-QS22-N002`、`R26-ORG-QS21-049`、`R26-ORG-QS21-012`、`QSP-0065`、`QSP-0066`、`QSP-0069`、`QSP-0089`、`QSP-0092`、`QSP-0120`、`QSP-0042`、`QSP-0043`、`QSP-0050`、`QSP-0051`、`QSP-0062`、`QSP-0093`、`QSP-0101`、`QSP-0044`、`QSP-0045`、`QSP-0049`、`QSP-0060`、`QSP-0061`、`QSP-0071`、`QSP-0072`、`QSP-0073`、`QSP-0075`、`QSP-0076`、`QSP-0077`、`QSP-0078`、`QSP-0110`、`QSP-0124`、`QSP-0130`、`QSP-0131`、`QSP-0132`、`QSP-0063`、`QSP-0079`、`QSP-0102`、`QSP-0103`、`QSP-0107`、`QSP-0108`、`QSP-0109`、`QSP-0114`、`QSP-0116`、`QSP-0126`、`QSP-0046`、`QSP-0047`、`QSP-0048`、`QSP-0067`、`QSP-0068`、`QSP-0070`、`QSP-0083`、`QSP-0084`、`QSP-0085`、`QSP-0087`、`QSP-0088`、`QSP-0097`、`QSP-0098`、`QSP-0099`、`QSP-0100`、`QSP-0104`、`QSP-0105`、`QSP-0106`、`QSP-0111`、`QSP-0112`、`QSP-0113`、`R31-GRP-BORDER`、`QSP-0052`、`QSP-0053`、`QSP-0054`、`QSP-0055`、`QSP-0056`、`QSP-0057`、`QSP-0058`、`QSP-0059`、`QSP-0080`、`QSP-0094`、`QSP-0095`、`QSP-0096`、`QSP-0125`、`QSP-0127`、`R31-GRP-COURT`、`QSP-0064`、`QSP-0081`、`QSP-0082`、`QSP-0086`、`QSP-0090`、`QSP-0091`、`QSP-0117`、`QSP-0118`、`QSP-0119`、`QSP-0121`、`QSP-0122`、`QSP-0123`、`QSP-0128`、`QSP-0129`、`R31-GRP-OTHER`、`QSP-0074`、`QSP-0115`、`R31-CURRENT-DATA`、`R26-ORG-QS21-073`、`R26-ORG-QS21-036`、`R26-ORG-QS21-002`、`R26-ORG-QS21-008`、`R26-ORG-QS21-048`、`R26-ORG-QS21-074`、`R26-ORG-QS21-022`、`R26-ORG-QS21-016`、`R26-ORG-QS21-004`、`R26-ORG-QS21-041`、`R26-ORG-QS21-037`、`R26-ORG-QS21-076`、`R26-ORG-QS21-082`、`R26-ORG-QS21-058`、`R26-ORG-QS22-N001`、`QSP-0133`、`QSP-0134`、`QSP-0135`、`QSP-0136`、`QSP-0137`、`R26-ORG-QS21-032`、`R26-ORG-QS21-006`、`R26-ORG-QS21-056`、`QSP-0138`、`QSP-0139`、`QS21-078`、`QS21-053`、`QS21-075`、`QS21-007`、`QSP-0140`、`QSP-0141`、`QSP-0142`、`QS21-014`、`QS21-008`、`QS21-021`、`QSP-0143`、`QS21-012`、`QSP-0144`、`QSP-0145`、`QS21-026`、`QS21-068`、`QSP-0146`、`QSP-0147`、`QSP-0148`、`QSP-0149`、`QS21-032`、`QS22-N001`、`R43-IDENTITY-AUDIT`、`R44-AUDIT-223-227`、`QSP-0150`、`QSP-0151`、`QSP-0152`、`R47-STATE-NOTE`、`QSFE-R03-POC-GROUP`、`QSFE-POC-HUB`、`QSFE-0001-CANVAS`、`QSFE-0002-CANVAS`、`QSFE-0003-CANVAS`、`QSFE-R08-A`、`QSFE-R08-B`、`QSFE-R08-C`、`QSFE-SPLIT-ROLE-GROUP`、`QSFE-SPLIT-SCENE-GROUP`、`QSFE-SPLIT-ROLE-HEADER`、`QSFE-SPLIT-ROLE-CORE`、`QSFE-SPLIT-ROLE-REST`、`QSFE-SPLIT-SCENE-HEADER`、`QSFE-SPLIT-SCENE-MAIN`、`QSFE-SPLIT-SCENE-REST`、`QSFE-EV-CHAIN-GROUP`、`QSFE-EV-CHAIN-HEADER`、`QSFE-EV-PHASE-1`、`QSFE-EV-CARD-01`、`QSFE-EV-CARD-02`、`QSFE-EV-CARD-03`、`QSFE-EV-PHASE-2`、`QSFE-EV-CARD-04`、`QSFE-EV-CARD-05`、`QSFE-EV-CARD-06`、`QSFE-EV-PHASE-3`、`QSFE-EV-CARD-07`、`QSFE-EV-CARD-08`、`QSFE-EV-CARD-09`、`QSFE-EV-CARD-10`、`QSFE-EV-CHAIN-FOOTER`、`QSFE-3ROUND-R1-GROUP`、`QSFE-3ROUND-R1-HEADER`、`QSFE-3ROUND-R1-PAIR-A`、`QSFE-3ROUND-R1-PAIR-B`、`QSFE-3ROUND-R1-FOOTER`、`QSFE-TRPG-20261124-GROUP`、`QSFE-TRPG-20261124-HEADER`、`QSFE-TRPG-20261124-R1`、`QSFE-TRPG-20261124-R2`、`QSFE-TRPG-20261124-R3`、`QSFE-TRPG-20261124-FOOT`、`QSFE-TRPG-20261124-27B-UNDERSTANDING`、`QSFE-P01-P06-GROUP`、`QSFE-P01-P06-HEAD`、`QSFE-P-AS-01`、`QSFE-P-AS-02`、`QSFE-P-AS-03`、`QSFE-P-AS-04`、`QSFE-P-AS-05`、`QSFE-P01-P06-STOP`、`QSFE-P07-P12-GROUP`、`QSFE-P07-P12-HEAD`、`QSFE-P-EV-01`、`QSFE-P-EV-02`、`QSFE-P-EV-03`、`QSFE-P-EV-04`、`QSFE-P-EV-05`、`QSFE-P-EV-06`、`QSFE-P-EV-07`、`QSFE-P-EV-08`、`QSFE-P-EV-09`、`QSFE-P-EV-10`.
- V4 edges: `VIS-QSPR-0001:QSP-0003>QSP-0001`、`VIS-QSPR-0002:QSP-0003>QSP-0004`、`VIS-QSPR-0003:QSP-0003>QSP-0027`、`VIS-QSPR-0004:QSP-0003>QSP-0028`、`VIS-QSPR-0005:QSP-0003>QSP-0029`、`VIS-QSPR-0006:QSP-0003>QSP-0002`、`VIS-QSPR-0007:QSP-0011>QSP-0002`、`VIS-QSPR-0008:QSP-0005>QSP-0001`、`VIS-QSPR-0009:QSP-0007>QSP-0009`、`VIS-QSPR-0010:QSP-0006>QSP-0001`、`VIS-QSPR-0011:QSP-0005>QSP-0006`、`VIS-QSPR-0012:QSP-0013>QSP-0006`、`VIS-QSPR-0013:QSP-0002>QSP-0001`、`VIS-QSPR-0014:QSP-0005>QSP-0008`、`VIS-QSPR-0015:QSP-0008>QSP-0001`、`VIS-QSPR-0016:QSP-0025>QSP-0001`、`VIS-QSPR-0017:QSP-0017>QSP-0014`、`VIS-QSPR-0018:QSP-0017>QSP-0001`、`VIS-QSPR-0019:QSP-0014>QSP-0016`、`VIS-QSPR-0020:QSP-0015>QSP-0019`、`VIS-QSPR-0021:QSP-0018>QSP-0013`、`VIS-QSPR-0022:QSP-0022>QSP-0023`、`VIS-QSPR-0023:QSP-0022>QSP-0001`、`VIS-QSPR-0024:QSP-0030>QSP-0017`、`VIS-QSPR-0025:QSP-0031>QSP-0017`、`VIS-QSPR-0026:QSP-0016>QSP-0013`、`VIS-QSPR-0027:QSP-0018>QSP-0013`、`VIS-QSPR-0028:QSP-0032>QSP-0001`、`VIS-QSPR-0029:QSP-0032>QSP-0033`、`VIS-QSPR-0030:QSP-0013>QSP-0018`、`VIS-QSPR-0031:QSP-0018>QSP-0013`、`VIS-QSPR-0032:QSP-0001>QSP-0035`、`VIS-QSPR-0033:QSP-0010>QSP-0036`、`VIS-QSPR-0034:QSP-0037>QSP-0010`、`VIS-QSPR-0035:QSP-0037>QSP-0036`、`VIS-QSPR-0036:QSP-0041>QSP-0010`、`VIS-QSPR-0037:QSP-0010>QSP-0038`、`VIS-QSPR-0038:QSP-0037>QSP-0041`、`VIS-QSPR-0039:QSP-0035>QSP-0034`、`VIS-QSPR-0040:QSP-0035>QSP-0040`、`VIS-QSPR-0041:QSP-0040>QSP-0009`、`VIS-QSPR-0042:QSP-0039>QSP-0038`、`VIS-QSPA-0001:QSP-0003>R26-ORG-QS21-007`、`VIS-QSPA-0002:QSP-0004>R26-ORG-QS21-035`、`VIS-QSPA-0003:QSP-0005>R26-ORG-QS21-030`、`VIS-QSPA-0004:QSP-0006>R26-ORG-QS21-030`、`VIS-QSPA-0005:QSP-0011>R26-ORG-QS21-020`、`VIS-QSPA-0006:QSP-0014>R26-ORG-QS21-033`、`VIS-QSPA-0007:QSP-0017>R26-ORG-QS21-031`、`VIS-QSPA-0008:QSP-0009>R26-ORG-QS21-063`、`VIS-QSPA-0009:QSP-0022>R26-ORG-QS21-075`、`VIS-QSPA-0010:QSP-0023>R26-ORG-QS21-075`、`VIS-QSPA-0011:QSP-0022>R26-ORG-QS21-091`、`VIS-QSPA-0012:QSP-0026>R26-ORG-QS22-N002`、`VIS-QSPA-0013:QSP-0017>R26-ORG-QS21-031`、`VIS-QSPA-0014:QSP-0037>R26-ORG-QS21-049`、`VIS-QSPA-0015:QSP-0035>R26-ORG-QS21-063`、`VIS-QSPA-0016:QSP-0034>R26-ORG-QS21-063`、`VIS-QSPA-0017:QSP-0040>R26-ORG-QS21-063`、`VIS-QSPA-0018:QSP-0039>R26-ORG-QS21-063`、`VIS-QSPA-0019:QSP-0038>R26-ORG-QS21-012`、`VIS-QSPA-0020:QSP-0035>R26-ORG-QS21-075`、`VIS-QSPR-0043:QSP-0042>QSP-0013`、`VIS-QSPR-0044:QSP-0013>QSP-0042`、`VIS-QSPR-0045:QSP-0042>QSP-0043`、`VIS-QSPR-0046:QSP-0043>QSP-0013`、`VIS-QSPR-0047:QSP-0032>QSP-0001`、`VIS-QSPR-0048:QSP-0033>QSP-0001`、`VIS-QSPR-0049:QSP-0042>QSP-0001`、`VIS-QSPR-0050:QSP-0003>QSP-0044`、`VIS-QSPR-0051:QSP-0003>QSP-0045`、`VIS-QSPR-0052:QSP-0045>QSP-0050`、`VIS-QSPR-0053:QSP-0046>QSP-0047`、`VIS-QSPR-0054:QSP-0046>QSP-0001`、`VIS-QSPR-0055:QSP-0046>QSP-0001`、`VIS-QSPR-0056:QSP-0032>QSP-0001`、`VIS-QSPR-0057:QSP-0048>QSP-0046`、`VIS-QSPR-0058:QSP-0051>QSP-0009`、`VIS-QSPR-0059:QSP-0052>QSP-0053`、`VIS-QSPR-0060:QSP-0052>QSP-0054`、`VIS-QSPR-0061:QSP-0053>QSP-0001`、`VIS-QSPR-0062:QSP-0055>QSP-0056`、`VIS-QSPR-0063:QSP-0055>QSP-0057`、`VIS-QSPR-0064:QSP-0002>QSP-0058`、`VIS-QSPR-0065:QSP-0001>QSP-0059`、`VIS-QSPR-0066:QSP-0060>QSP-0010`、`VIS-QSPR-0067:QSP-0060>QSP-0036`、`VIS-QSPR-0068:QSP-0052>QSP-0062`、`VIS-QSPR-0069:QSP-0063>QSP-0001`、`VIS-QSPR-0070:QSP-0052>QSP-0001`、`VIS-QSPR-0071:QSP-0065>QSP-0001`、`VIS-QSPR-0072:QSP-0046>QSP-0070`、`VIS-QSPR-0073:QSP-0046>QSP-0071`、`VIS-QSPR-0074:QSP-0039>QSP-0001`、`VIS-QSPR-0075:QSP-0003>QSP-0072`、`VIS-QSPR-0076:QSP-0001>QSP-0010`、`VIS-QSPR-0077:QSP-0001>QSP-0002`、`VIS-QSPR-0078:QSP-0003>QSP-0077`、`VIS-QSPR-0079:QSP-0003>QSP-0078`、`VIS-QSPR-0080:QSP-0003>QSP-0075`、`VIS-QSPR-0081:QSP-0076>QSP-0003`、`VIS-QSPR-0082:QSP-0079>QSP-0059`、`VIS-QSPR-0083:QSP-0081>QSP-0083`、`VIS-QSPR-0084:QSP-0086>QSP-0083`、`VIS-QSPR-0085:QSP-0085>QSP-0001`、`VIS-QSPR-0086:QSP-0088>QSP-0084`、`VIS-QSPR-0087:QSP-0077>QSP-0084`、`VIS-QSPR-0088:QSP-0003>QSP-0084`、`VIS-QSPR-0089:QSP-0084>QSP-0083`、`VIS-QSPR-0090:QSP-0084>QSP-0087`、`VIS-QSPR-0091:QSP-0090>QSP-0001`、`VIS-QSPR-0092:QSP-0089>QSP-0001`、`VIS-QSPR-0093:QSP-0092>QSP-0089`、`VIS-QSPR-0094:QSP-0067>QSP-0001`、`VIS-QSPR-0095:QSP-0068>QSP-0001`、`VIS-QSPR-0096:QSP-0001>QSP-0093`、`VIS-QSPR-0097:QSP-0001>QSP-0094`、`VIS-QSPR-0098:QSP-0096>QSP-0001`、`VIS-QSPR-0099:QSP-0001>QSP-0098`、`VIS-QSPR-0100:QSP-0001>QSP-0099`、`VIS-QSPR-0101:QSP-0102>QSP-0037`、`VIS-QSPR-0102:QSP-0102>QSP-0103`、`VIS-QSPR-0103:QSP-0024>QSP-0104`、`VIS-QSPR-0104:QSP-0016>QSP-0014`、`VIS-QSPR-0105:QSP-0011>QSP-0094`、`VIS-QSPR-0106:QSP-0107>QSP-0108`、`VIS-QSPR-0107:QSP-0107>QSP-0109`、`VIS-QSPR-0108:QSP-0002>QSP-0096`、`VIS-QSPR-0109:QSP-0097>QSP-0106`、`VIS-QSPR-0110:QSP-0097>QSP-0106`、`VIS-QSPR-0111:QSP-0097>QSP-0022`、`VIS-QSPR-0112:QSP-0097>QSP-0001`、`VIS-QSPR-0113:QSP-0022>QSP-0001`、`VIS-QSPR-0114:QSP-0083>QSP-0113`、`VIS-QSPR-0115:QSP-0118>QSP-0001`、`VIS-QSPR-0116:QSP-0118>QSP-0123`、`VIS-QSPR-0117:QSP-0116>QSP-0121`、`VIS-QSPR-0118:QSP-0120>QSP-0008`、`VIS-QSPR-0119:QSP-0121>QSP-0122`、`VIS-QSPR-0120:QSP-0125>QSP-0059`、`VIS-QSPR-0121:QSP-0130>QSP-0071`、`VIS-QSPR-0122:QSP-0071>QSP-0001`、`VIS-QSPR-0123:QSP-0132>QSP-0003`、`VIS-QSPA-0021:QSP-0044>R26-ORG-QS21-007`、`VIS-QSPA-0022:QSP-0045>R26-ORG-QS21-007`、`VIS-QSPA-0023:QSP-0046>R26-ORG-QS21-073`、`VIS-QSPA-0024:QSP-0047>R26-ORG-QS21-073`、`VIS-QSPA-0025:QSP-0048>R26-ORG-QS21-073`、`VIS-QSPA-0026:QSP-0050>R26-ORG-QS21-031`、`VIS-QSPA-0027:QSP-0052>R26-ORG-QS21-036`、`VIS-QSPA-0028:QSP-0060>R26-ORG-QS21-007`、`VIS-QSPA-0029:QSP-0061>R26-ORG-QS21-007`、`VIS-QSPA-0030:QSP-0062>R26-ORG-QS21-036`、`VIS-QSPA-0031:QSP-0055>R26-ORG-QS21-002`、`VIS-QSPA-0032:QSP-0058>R26-ORG-QS21-002`、`VIS-QSPA-0033:QSP-0072>R26-ORG-QS21-008`、`VIS-QSPA-0034:QSP-0075>R26-ORG-QS21-007`、`VIS-QSPA-0035:QSP-0076>R26-ORG-QS21-007`、`VIS-QSPA-0036:QSP-0077>R26-ORG-QS21-007`、`VIS-QSPA-0037:QSP-0078>R26-ORG-QS21-007`、`VIS-QSPA-0038:QSP-0079>R26-ORG-QS21-048`、`VIS-QSPA-0039:QSP-0084>R26-ORG-QS21-075`、`VIS-QSPA-0040:QSP-0085>R26-ORG-QS21-075`、`VIS-QSPA-0041:QSP-0088>R26-ORG-QS21-074`、`VIS-QSPA-0042:QSP-0086>R26-ORG-QS21-022`、`VIS-QSPA-0043:QSP-0090>R26-ORG-QS21-016`、`VIS-QSPA-0044:QSP-0080>R26-ORG-QS21-004`、`VIS-QSPA-0045:QSP-0071>R26-ORG-QS21-041`、`VIS-QSPA-0046:QSP-0070>R26-ORG-QS21-073`、`VIS-QSPA-0047:QSP-0093>R26-ORG-QS21-037`、`VIS-QSPA-0048:QSP-0096>R26-ORG-QS21-076`、`VIS-QSPA-0049:QSP-0097>R26-ORG-QS21-075`、`VIS-QSPA-0050:QSP-0104>R26-ORG-QS21-091`、`VIS-QSPA-0051:QSP-0107>R26-ORG-QS21-048`、`VIS-QSPA-0052:QSP-0102>R26-ORG-QS21-049`、`VIS-QSPA-0053:QSP-0108>R26-ORG-QS21-049`、`VIS-QSPA-0054:QSP-0111>R26-ORG-QS21-075`、`VIS-QSPA-0055:QSP-0112>R26-ORG-QS21-075`、`VIS-QSPA-0056:QSP-0114>R26-ORG-QS21-082`、`VIS-QSPA-0057:QSP-0116>R26-ORG-QS21-058`、`VIS-QSPA-0058:QSP-0121>R26-ORG-QS22-N001`、`VIS-QSPA-0059:QSP-0122>R26-ORG-QS22-N001`、`VIS-QSPA-0060:QSP-0124>R26-ORG-QS21-007`、`VIS-QSPA-0061:QSP-0130>R26-ORG-QS21-041`、`VIS-QSPA-0062:QSP-0131>R26-ORG-QS21-041`、`VIS-QSPR-0124:QSP-0133>QSP-0134`、`VIS-QSPR-0125:QSP-0134>QSP-0001`、`VIS-QSPR-0126:QSP-0038>QSP-0001`、`VIS-QSPR-0127:QSP-0077>QSP-0137`、`VIS-QSPR-0128:QSP-0001>QSP-0084`、`VIS-QSPA-0063:QSP-0133>R26-ORG-QS21-032`、`VIS-QSPA-0064:QSP-0134>R26-ORG-QS21-006`、`VIS-QSPA-0065:QSP-0084>R26-ORG-QS21-056`、`QSPR-0129:QSP-0135>QSP-0138`、`QSPR-0130:QSP-0005>QSP-0135`、`QSPR-0131:QSP-0084>QSP-0001`、`QSPR-0132:QSP-0061>QSP-0084`、`QSPR-0133:QSP-0060>QSP-0084`、`QSPR-0134:QSP-0038>QSP-0121`、`QSPR-0135:QSP-0139>QSP-0121`、`QSPR-0136:QSP-0139>QSP-0011`、`QSPR-0137:QSP-0003>QSP-0061`、`QSPR-0138:QSP-0003>QSP-0060`、`QSPR-0139:QSP-0001>QSP-0061`、`QSPR-0140:QSP-0001>QSP-0060`、`QSPA-0066:QSP-0138>QS21-078`、`QSPA-0067:QSP-0139>QS21-053`、`QSPA-0068:QSP-0084>QS21-075`、`QSPA-0069:QSP-0061>QS21-007`、`QSPA-0070:QSP-0060>QS21-007`、`QSPA-0071:QSP-0001>QS21-007`、`QSPR-0141:QSP-0007>QSP-0001`、`QSPR-0142:QSP-0135>QSP-0121`、`QSPR-0143:QSP-0060>QSP-0061`、`QSPR-0144:QSP-0003>QSP-0083`、`QSPR-0145:QSP-0061>QSP-0001`、`QSPR-0146:QSP-0060>QSP-0001`、`QSPR-0147:QSP-0034>QSP-0141`、`QSPR-0148:QSP-0007>QSP-0001`、`QSPR-0149:QSP-0001>QSP-0142`、`QSPA-0072:QSP-0140>QS21-014`、`QSPA-0073:QSP-0003>QS21-008`、`QSPA-0074:QSP-0141>QS21-021`、`QSPR-0150:QSP-0007>QSP-0001`、`QSPR-0151:QSP-0001>QSP-0142`、`QSPR-0152:QSP-0038>QSP-0001`、`QSPR-0153:QSP-0034>QSP-0009`、`QSPR-0154:QSP-0007>QSP-0009`、`QSPR-0155:QSP-0010>QSP-0001`、`QSPR-0156:QSP-0007>QSP-0001`、`QSPA-0075:QSP-0038>QS21-012`、`QSPR-0157:QSP-0007>QSP-0001`、`QSPR-0158:QSP-0001>QSP-0142`、`QSPR-0159:QSP-0144>QSP-0001`、`QSPR-0160:QSP-0001>QSP-0010`、`QSPR-0161:QSP-0145>QSP-0010`、`QSPR-0162:QSP-0010>QSP-0145`、`QSPR-0163:QSP-0010>QSP-0001`、`QSPR-0164:QSP-0007>QSP-0001`、`QSPR-0165:QSP-0010>QSP-0001`、`QSPR-0166:QSP-0034>QSP-0001`、`QSPR-0167:QSP-0145>QSP-0010`、`QSPR-0168:QSP-0002>QSP-0038`、`QSPR-0169:QSP-0149>QSP-0002`、`QSPA-0076:QSP-0147>QS21-026`、`QSPA-0077:QSP-0148>QS21-012`、`QSPA-0078:QSP-0149>QS21-012`、`QSPA-0079:QSP-0002>QS21-068`、`QSPR-0170:QSP-0133>QSP-0001`、`QSPR-0171:QSP-0048>QSP-0133`、`QSPR-0172:QSP-0048>QSP-0122`、`QSPR-0173:QSP-0133>QSP-0060`、`QSPR-0174:QSP-0133>QSP-0061`、`QSPR-0175:QSP-0001>QSP-0133`、`QSPR-0176:QSP-0048>QSP-0010`、`QSPA-0080:QSP-0133>QS21-032`、`QSPA-0081:QSP-0048>QS22-N001`、`QSPR-0177:QSP-0013>QSP-0007`、`QSPR-0178:QSP-0012>QSP-0001`、`QSPR-0179:QSP-0001>QSP-0143`、`QSPR-0180:QSP-0001>QSP-0010`、`QSPR-0181:QSP-0150>QSP-0021`、`QSPR-0182:QSP-0151>QSP-0001`、`QSPR-0183:QSP-0152>QSP-0001`、`QSFE-POC-LINK-01:QSFE-POC-HUB>QSFE-0001-CANVAS`、`QSFE-POC-LINK-02:QSFE-POC-HUB>QSFE-0002-CANVAS`、`QSFE-POC-LINK-03:QSFE-POC-HUB>QSFE-0003-CANVAS`、`QSPR-0184:QSP-0140>QSP-0001`、`QSPR-0185:QSP-0007>QSP-0001`、`QSPR-0186:QSP-0035>QSP-0001`、`QSPR-0187:QSP-0034>QSP-0001`、`QSFE-TRPG-20261124-R1-R2:QSFE-TRPG-20261124-R1>QSFE-TRPG-20261124-R2`、`QSFE-TRPG-20261124-R2-R3:QSFE-TRPG-20261124-R2>QSFE-TRPG-20261124-R3`.
- File refs: R26-LINK-R25→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_人物采集/青山_R25_人物系统_阶段总表_20261121.md；R31-CURRENT-DATA→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_人物采集/青山_R31_人物总树_累积数据_20261121.json。
- Wikilinks: QSFE-POC-HUB→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_人物场景十元化/青山_QSFE_状态主索引；QSFE-POC-HUB→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_人物场景十元化/青山_QSFE_R01-R03_论证与反例_20261122；QSFE-POC-HUB→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_人物场景十元化/青山_QSFE_AG02_AG13_代理复审_20261122；QSFE-0001-CANVAS→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_人物场景十元化/青山_QSFE_R01-R03_论证与反例_20261122；QSFE-0002-CANVAS→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_人物场景十元化/青山_QSFE_R01-R03_论证与反例_20261122；QSFE-0003-CANVAS→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_人物场景十元化/青山_QSFE_R01-R03_论证与反例_20261122；QSFE-R08-C→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_人物场景十元化/青山_QSFE_R05-R08_四轮验收_20261122；QSFE-SPLIT-ROLE-HEADER→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_人物场景十元化/青山_QSFE_角色独立十元分账_20261122；QSFE-SPLIT-ROLE-CORE→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_人物场景十元化/青山_QSFE_AG11_role_candidate_packet；QSFE-SPLIT-ROLE-CORE→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_人物场景十元化/青山_QSFE_R09-R11_角色场景复核_20261122；QSFE-SPLIT-SCENE-HEADER→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_人物场景十元化/青山_QSFE_场景独立十元配置_20261122；QSFE-SPLIT-SCENE-MAIN→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_人物场景十元化/青山_QSFE_R09-R11_角色场景复核_20261122；QSFE-SPLIT-SCENE-REST→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_人物场景十元化/青山_QSFE_场景感受索引_20261122；QSFE-EV-CHAIN-HEADER→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_人物场景十元化/青山_QSFE_EV01-10_事件人物场景十元动态链_20261122；QSFE-EV-CHAIN-HEADER→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_人物场景十元化/青山_QSFE_EV01-10_validation_packet_v1_20261122；QSFE-EV-CARD-01→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_人物场景十元化/青山_QSFE_EV01-10_事件人物场景十元动态链_20261122#QSFE-EV01｜归还身契的自主选择承诺；QSFE-EV-CARD-02→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_人物场景十元化/青山_QSFE_EV01-10_事件人物场景十元动态链_20261122#QSFE-EV02｜龙门客栈消息交易与断指惩戒；QSFE-EV-CARD-03→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_人物场景十元化/青山_QSFE_EV01-10_事件人物场景十元动态链_20261122#QSFE-EV03｜买情报→都司府门禁冲突；QSFE-EV-CARD-04→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_人物场景十元化/青山_QSFE_EV01-10_事件人物场景十元动态链_20261122#QSFE-EV04｜错街引路→追擒→企图自刎；QSFE-EV-CARD-05→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_人物场景十元化/青山_QSFE_EV01-10_事件人物场景十元动态链_20261122#QSFE-EV05｜蒙面者袭太子→护驾→弓手制止；QSFE-EV-CARD-06→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_人物场景十元化/青山_QSFE_EV01-10_事件人物场景十元动态链_20261122#QSFE-EV06｜太子拟任陈迹为右司卫与反对；QSFE-EV-CARD-07→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_人物场景十元化/青山_QSFE_EV01-10_事件人物场景十元动态链_20261122#QSFE-EV07｜太子与李玄密道撤离讨论；QSFE-EV-CARD-08→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_人物场景十元化/青山_QSFE_EV01-10_事件人物场景十元动态链_20261122#QSFE-EV08｜掌柜称肥羊并分送住客；QSFE-EV-CARD-09→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_人物场景十元化/青山_QSFE_EV01-10_事件人物场景十元动态链_20261122#QSFE-EV09｜张铮小满留饭→陈迹亲疏撤离计划；QSFE-EV-CARD-10→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_人物场景十元化/青山_QSFE_EV01-10_事件人物场景十元动态链_20261122#QSFE-EV10｜小五带人至马厩下→乌云证词→陈迹推断；QSFE-3ROUND-R1-PAIR-A→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_人物场景十元化/青山_QSFE_三轮法_R1角色场景关系_20261122；QSFE-3ROUND-R1-PAIR-B→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_人物场景十元化/青山_QSFE_三轮法_R1角色场景关系_20261122；QSFE-3ROUND-R1-FOOTER→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_人物场景十元化/青山_QSFE_三轮法_R1角色场景关系_20261122.json；QSFE-TRPG-20261124-HEADER→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_人物场景十元化/青山_TRPG十元小世界_关系事件实验规约_20261124；QSFE-TRPG-20261124-27B-UNDERSTANDING→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_人物场景十元化/青山_TRPG十元小世界_关系事件实验规约_20261124#8. 本地27B角色十元理解能力门禁｜追加2026-11-24；QSFE-P01-P06-HEAD→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_人物场景十元化/青山_QSFE_P01-P06_人物场景双向矩阵_20261125；QSFE-P01-P06-STOP→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_人物场景十元化/青山_QSFE_状态主索引；QSFE-P07-P12-HEAD→09-给674（我）用的库/概念库/环境概念设计总库/06_社会结构/青山_人物场景十元化/青山_QSFE_P07-P12_事件诞生机制矩阵_20261125。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: 674-354、674-356；group IDs: R31-CHARACTER-MAIN-HUB、R26-GRP-0、R26-GRP-720、R26-GRP-1440、R26-GRP-2160、R26-GRP-2880、R26-ORG-GROUP、R31-GRP-BORDER、R31-GRP-COURT、R31-GRP-OTHER、QSFE-R03-POC-GROUP、QSFE-SPLIT-ROLE-GROUP、QSFE-SPLIT-SCENE-GROUP、QSFE-EV-CHAIN-GROUP、QSFE-EV-PHASE-1、QSFE-EV-PHASE-2、QSFE-EV-PHASE-3、QSFE-3ROUND-R1-GROUP、QSFE-TRPG-20261124-GROUP、QSFE-P01-P06-GROUP、QSFE-P07-P12-GROUP。

### `16 素材/美少女身体穿搭分析.canvas`
- blob `d4a896dbb5e74cc756ea19231a165079ad65d2ee`; 12节点/1边；types{text:6,file:6}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `30fa18c86706fb60`、`7cb2accb4d7fdb4c`、`e67b682b3ee05cdc`、`f98dca65f9dfcb31`、`2916543043064aa9`、`e4b03c2ede0e95b1`、`51926c007c4dfc09`、`8db45a09b2af95a5`、`62cafb958db2bf3c`、`4ea3412d83ca046b`、`c866dcf527fc71f4`、`8db36e9ff3a9338a`.
- V4 edges: `894ce29cc066ebb5:30fa18c86706fb60>7cb2accb4d7fdb4c`.
- File refs: e67b682b3ee05cdc→16 素材/和服女孩莹莹原 哦u nx5zx1.jpg；f98dca65f9dfcb31→方/07_素材图/临时截图/Snipaste_2026-08-26_01-57-56.png；2916543043064aa9→方/07_素材图/临时截图/Snipaste_2026-08-26_01-59-31.png；e4b03c2ede0e95b1→方/07_素材图/临时截图/Snipaste_2026-08-26_01-57-46.png；62cafb958db2bf3c→16 素材/和服女孩莹莹原 哦unx5z8zx1.jpg；8db36e9ff3a9338a→方/07_素材图/临时截图/Snipaste_2026-08-26_01-57-01.png。
- Wikilinks: 30fa18c86706fb60→18 nx nz.png；30fa18c86706fb60→5 x.png；7cb2accb4d7fdb4c→反转.png；8db45a09b2af95a5→和服女孩莹莹原 哦unx5z8zx1.jpg；c866dcf527fc71f4→厚嘴唇小眼睛？ xz.png；c866dcf527fc71f4→a.png。
- Markdown refs: 。
- URLs: 30fa18c86706fb60→https://www.mrds66.com/tag/ayame/。
- 原文工单引用（非归属裁决）: ；group IDs: 。

### `AI问题解决Canvas/278_USER_TO_SOCIETY/278_USER_TO_SOCIETY_教学地图.canvas`
- blob `6a0a6c5234c027c8491e8ba8b4d950889c8656f5`; 13节点/17边；types{text:11,file:2}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `root`、`c120`、`c122`、`c123`、`c121`、`c118`、`c119`、`bridgeA`、`bridgeB`、`bridgeC`、`chain`、`teaching`、`paper_candidates`.
- V4 edges: `e_root_118:root>c118`、`e_root_119:root>c119`、`e_root_120:root>c120`、`e_root_122:root>c122`、`e_root_121:root>c121`、`e_root_123:root>c123`、`e_118_A:c118>bridgeA`、`e_120_A:c120>bridgeA`、`e_119_B:c119>bridgeB`、`e_122_B:c122>bridgeB`、`e_121_C:c121>bridgeC`、`e_123_C:c123>bridgeC`、`e_B_chain:bridgeB>chain`、`e_A_chain:bridgeA>chain`、`e_C_chain:bridgeC>chain`、`e_chain_teach:chain>teaching`、`e_chain_candidates:chain>paper_candidates`.
- File refs: teaching→AI问题解决Canvas/278_USER_TO_SOCIETY/278_R2_社会价值分中心_教学版.md；paper_candidates→AI问题解决Canvas/论文候选方向_L1.canvas。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: 674-278；group IDs: 。

### `AI问题解决Canvas/278_USER_TO_SOCIETY/USER_TO_SOCIETY_最终总图.canvas`
- blob `54aaed8e97260d63ee941f5df8d7937d267f64a8`; 20节点/16边；types{text:16,file:4}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `root`、`known`、`translate`、`operate`、`candidate`、`internal`、`external`、`C`、`D`、`E`、`F`、`A`、`H`、`paper`、`portfolio`、`job`、`r1`、`r2`、`r3`、`r4`.
- V4 edges: `e1:known>translate`、`e2:translate>operate`、`e3:operate>root`、`e4:root>candidate`、`e5:root>internal`、`e6:candidate>external`、`e7:internal>external`、`e8:C>root`、`e9:D>root`、`e10:root>E`、`e11:root>F`、`e12:A>root`、`e13:root>H`、`e14:E>paper`、`e15:F>portfolio`、`e16:F>job`.
- File refs: r1→AI问题解决Canvas/278_USER_TO_SOCIETY/278_R1_现有成果盘点.md；r2→AI问题解决Canvas/278_USER_TO_SOCIETY/278_R2_社会问题映射.md；r3→AI问题解决Canvas/278_USER_TO_SOCIETY/278_R3_个人团队社会价值评分.md；r4→AI问题解决Canvas/278_USER_TO_SOCIETY/278_R4_最终收束.md。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: 674-278；group IDs: 。

### `AI问题解决Canvas/674-308_工地恋歌与赛博小说_R1-R4_联合Canvas.canvas`
- blob `bba55aa246340582c07d1d67a94d73d1d212d4a6`; 87节点/44边；types{text:70,file:2,group:15}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `root`、`manga`、`novel`、`method`、`r1`、`r1b`、`r2`、`r3title`、`t1`、`t2`、`t3`、`t4`、`t5`、`r4`、`r4find`、`legacy-score-zone-308`、`legacy-score-main-308`、`legacy-score-policy-308`、`legacy-score-band-0`、`legacy-score-band-title-0`、`legacy-score-0-part-1`、`legacy-score-0-part-2`、`legacy-score-band-1`、`legacy-score-band-title-1`、`legacy-score-1-part-1`、`legacy-score-1-part-2`、`legacy-score-1-part-3`、`legacy-score-band-2`、`legacy-score-band-title-2`、`legacy-score-2-part-1`、`legacy-score-2-part-2`、`legacy-score-2-part-3`、`legacy-score-band-3`、`legacy-score-band-title-3`、`legacy-score-3-part-1`、`legacy-score-3-part-2`、`legacy-score-3-part-3`、`legacy-score-band-4`、`legacy-score-band-title-4`、`legacy-score-4-part-1`、`legacy-score-4-part-2`、`legacy-score-band-5`、`legacy-score-band-title-5`、`legacy-score-5-part-1`、`legacy-score-5-part-2`、`legacy-score-band-6`、`legacy-score-band-title-6`、`legacy-score-6-part-1`、`legacy-score-band-7`、`legacy-score-band-title-7`、`legacy-score-7-part-1`、`legacy-score-7-part-2`、`legacy-score-7-part-3`、`film-pianist-group-308`、`film-pianist-main-308`、`film-pianist-a-308`、`film-pianist-source-308`、`film-pianist-network-308`、`film-pianist-ten-308`、`film-pianist-c-308`、`akb49-20261027-root`、`akb49-20261027-intro`、`akb49-20261027-A`、`akb49-20261027-B`、`akb49-20261027-C`、`akb49-20261027-A0`、`akb49-20261027-A1`、`akb49-20261027-A2`、`akb49-20261027-A3`、`akb49-20261027-A4`、`akb49-20261027-B0`、`akb49-20261027-B1`、`akb49-20261027-B2`、`akb49-20261027-B3`、`akb49-20261027-B4`、`akb49-20261027-C0`、`akb49-20261027-C1`、`akb49-20261027-C2`、`akb49-20261027-C3`、`akb49-20261027-C4`、`f110000000000001`、`f110000000000002`、`f110000000000003`、`f110000000000004`、`f110000000000005`、`f110000000000006`、`f110000000000007`.
- V4 edges: `823f58b0f6b74397:root>manga`、`828f94e102cf45c5:root>novel`、`824d7c1b610e46a8:root>method`、`37f53925efb94fed:novel>r1`、`61d5b77582804504:r1>r1b`、`bdd5c97fc95f4d55:r1b>r2`、`44efab04fb904cb8:r2>r3title`、`6477a47393ef452b:t1>t2`、`c5b4bc867ee942e0:t2>t3`、`dfe62ff52f2140b5:t3>t4`、`ced4ef431c564915:t4>t5`、`b4c635ac38af4d09:r3title>t1`、`d9d7cf702e324889:t1>r4`、`b12111c9245f4c8e:t5>r4`、`d0d078df34774cbe:r4>r4find`、`legacy-score-bridge-308:method>legacy-score-main-308`、`film-pianist-from-root-308:root>film-pianist-main-308`、`film-pianist-to-a-308:film-pianist-main-308>film-pianist-a-308`、`film-pianist-to-musical-source-308:film-pianist-main-308>film-pianist-source-308`、`film-pianist-to-network-308:film-pianist-a-308>film-pianist-network-308`、`film-pianist-to-ten-308:film-pianist-source-308>film-pianist-ten-308`、`film-pianist-from-network-308:film-pianist-network-308>film-pianist-c-308`、`film-pianist-from-ten-308:film-pianist-ten-308>film-pianist-c-308`、`akb49-20261027-edge-1:akb49-20261027-intro>akb49-20261027-A0`、`akb49-20261027-edge-2:akb49-20261027-intro>akb49-20261027-B0`、`akb49-20261027-edge-3:akb49-20261027-intro>akb49-20261027-C0`、`akb49-20261027-edge-4:akb49-20261027-A0>akb49-20261027-A1`、`akb49-20261027-edge-5:akb49-20261027-A1>akb49-20261027-A2`、`akb49-20261027-edge-6:akb49-20261027-A2>akb49-20261027-A3`、`akb49-20261027-edge-7:akb49-20261027-A3>akb49-20261027-A4`、`akb49-20261027-edge-8:akb49-20261027-B0>akb49-20261027-B1`、`akb49-20261027-edge-9:akb49-20261027-B1>akb49-20261027-B2`、`akb49-20261027-edge-10:akb49-20261027-B2>akb49-20261027-B3`、`akb49-20261027-edge-11:akb49-20261027-B3>akb49-20261027-B4`、`akb49-20261027-edge-12:akb49-20261027-C0>akb49-20261027-C1`、`akb49-20261027-edge-13:akb49-20261027-C1>akb49-20261027-C2`、`akb49-20261027-edge-14:akb49-20261027-C2>akb49-20261027-C3`、`akb49-20261027-edge-15:akb49-20261027-C3>akb49-20261027-C4`、`e110000000000001:f110000000000002>f110000000000003`、`e110000000000002:f110000000000002>f110000000000004`、`e110000000000003:f110000000000003>f110000000000005`、`e110000000000004:f110000000000004>f110000000000006`、`e110000000000005:f110000000000005>f110000000000007`、`e110000000000006:f110000000000006>f110000000000007`.
- File refs: manga→674-308_工地恋歌_十元动态感受构成_聊天研究归档.md；novel→674-308_赛博小说_R1-R4_分析报告.md。
- Wikilinks: 。
- Markdown refs: 。
- URLs: legacy-score-main-308→https://github.com/lukunanaron674-stack/-ten-yuan-vault/blob/main/05-%E9%93%B6%E7%9F%BF%E5%BA%93/%E6%BC%AB%E7%94%BB%E5%BA%93/%E6%BC%AB%E7%94%BB%E5%BA%93_%E5%85%A8%E5%90%8D%E5%8D%95-%E7%B2%BE%E4%BF%AE%E7%89%88-2026-06-02.md；film-pianist-main-308→https://www.festival-cannes.com/en/f/the-pianist/；film-pianist-main-308→https://www.filmportal.de/film/der-pianist_20aecbbf2fdd43ceb92b521f732bf704；film-pianist-source-308→https://learninglink.oup.com/protected/files/content/file/585d815b575a8d0f007f652f-1482522984829-edited_Web_Feature_31_3.pdf；film-pianist-source-308→https://www.festival-cannes.com/en/f/the-pianist/；f110000000000003→https://www.1905.com/mdb/film/58906/info/；f110000000000004→https://linear.app/674/issue/674-104/三yuanlina01十yuan理论总框；f110000000000004→https://linear.app/674/issue/674-105/三yuanlina02关系与动态链总框；f110000000000004→https://linear.app/674/issue/674-308/chatgpt漫画电影十yuan感受-canvas-生态c首本工地恋歌；f110000000000004→https://linear.app/674/document/xn-canvas-01-v18唯一正本原位修改左右布局与十yuan直写-375628d37beb。
- 原文工单引用（非归属裁决）: 674-308、674-104、674-105；group IDs: legacy-score-zone-308、legacy-score-band-0、legacy-score-band-1、legacy-score-band-2、legacy-score-band-3、legacy-score-band-4、legacy-score-band-5、legacy-score-band-6、legacy-score-band-7、film-pianist-group-308、akb49-20261027-root、akb49-20261027-A、akb49-20261027-B、akb49-20261027-C、f110000000000001。

### `AI问题解决Canvas/AI漫剧成熟工作流复现_学习总图_20261014.canvas`
- blob `54700b7cbea4bb380aa8cc54ffe880eac2883630`; 45节点/45边；types{text:42,group:3}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `source`、`hub`、`status`、`P1`、`P2`、`P3`、`P4`、`P5`、`P6`、`P7`、`M0`、`M1`、`M2`、`M3`、`M4`、`M5`、`study`、`terms`、`pitfalls`、`compare`、`roles`、`handoff`、`receipt`、`story`、`pending`、`course-hub`、`course-L0`、`course-L1`、`course-L2`、`course-L3`、`course-L4`、`course-L5`、`course-L6`、`course-end`、`review-hub`、`score-rubric`、`score-sheet`、`score-source`、`score-cases`、`score-review`、`score-transfer`、`score-layout-audit`、`group-production`、`group-learning`、`group-scoring`.
- V4 edges: `e_P1_P2:P1>P2`、`e_P2_P3:P2>P3`、`e_P3_P4:P3>P4`、`e_P4_P5:P4>P5`、`e_P5_P6:P5>P6`、`e_P6_P7:P6>P7`、`e_source_hub:source>hub`、`e_hub_status:hub>status`、`e_hub_P4:hub>P4`、`e_M0_M1:M0>M1`、`e_M1_M2:M1>M2`、`e_M2_M3:M2>M3`、`e_M3_M4:M3>M4`、`e_M4_M5:M4>M5`、`e_P1_M0:P1>M0`、`e_P5_M3:P5>M3`、`e_P7_M5:P7>M5`、`e_M4_pitfalls:M4>pitfalls`、`e_study_compare:study>compare`、`e_terms_roles:terms>roles`、`e_roles_story:roles>story`、`e_handoff_pending:handoff>pending`、`study-from-hub-0:course-hub>course-L0`、`study-from-hub-1:course-hub>course-L1`、`study-from-hub-2:course-hub>course-L2`、`study-from-hub-3:course-hub>course-L3`、`study-from-hub-4:course-hub>course-L4`、`study-from-hub-5:course-hub>course-L5`、`study-from-hub-6:course-hub>course-L6`、`course-last:course-L6>course-end`、`e_A_M4_receipt:M4>receipt`、`e_A_hub_M2:hub>M2`、`e_B_course_study:course-hub>study`、`e_B_course_terms:course-hub>terms`、`e_B_course_story:course-hub>story`、`e_B_course_compare:course-hub>compare`、`e_C_hub_handoff:review-hub>handoff`、`e_C_hub_pending:review-hub>pending`、`e_C_to_score-rubric:review-hub>score-rubric`、`e_C_to_score-sheet:review-hub>score-sheet`、`e_C_to_score-source:review-hub>score-source`、`e_C_to_score-cases:review-hub>score-cases`、`e_C_to_score-review:review-hub>score-review`、`e_C_to_score-transfer:review-hub>score-transfer`、`e_C_audit:review-hub>score-layout-audit`.
- File refs: 。
- Wikilinks: 。
- Markdown refs: handoff→AI漫剧成熟工作流复现_学习手册_20261014.md；course-end→AI漫剧成熟工作流复现_学习手册_20261014.md。
- URLs: source→https://github.com/qiukaihui/comfyui-auto-drama；source→https://github.com/qiukaihui/comfyui-auto-drama/blob/main/examples/demo_script.json；compare→https://github.com/zenstory-ai/drama-skills；compare→https://github.com/ChrisChen667788/wind-comic；compare→https://github.com/mxbr111/ai-manju-pipeline；receipt→https://linear.app/674/issue/674-216；review-hub→https://linear.app/674/issue/674-106；review-hub→https://linear.app/674/issue/674-308；review-hub→https://linear.app/674/issue/674-289；review-hub→https://linear.app/674/issue/674-173。
- 原文工单引用（非归属裁决）: 674-216、674-289、674-173、674-106、674-308、674-286、674-272、674-297；group IDs: group-production、group-learning、group-scoring。

### `AI问题解决Canvas/F_工业与生产_L2.canvas`
- blob `f4c11ccb634e1d75f03dc685b8199ea91af23644`; 15节点/14边；types{text:14,file:1}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `root`、`f1`、`f2`、`f3`、`f4`、`f5`、`asset`、`advanced`、`chain`、`contracts`、`runlog`、`social_f`、`social_f_absorb`、`social_f_adapt`、`social_f_research`.
- V4 edges: `e1:root>f1`、`e2:root>f2`、`e3:root>f3`、`e4:root>f4`、`e5:root>f5`、`e6:root>asset`、`e7:root>advanced`、`e8:root>chain`、`e9:root>contracts`、`e10:contracts>runlog`、`e_social_f:root>social_f`、`e_social_f_absorb:social_f>social_f_absorb`、`e_social_f_adapt:social_f>social_f_adapt`、`e_social_f_research:social_f>social_f_research`.
- File refs: runlog→AI问题解决Canvas/RUN_LOG_SCHEMA_v1.0.md。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。

### `AI问题解决Canvas/主观感受_第三解释路线_四轮中控台.canvas`
- blob `57e0f2ed61f15cdcc68f72adfabf21f0026a93b2`; 12节点/9边；types{text:12}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `hub`、`round1`、`round2`、`round3`、`round4`、`boundary`、`refs`、`absorb7_20261008`、`knowledge_r1_terms_20261008`、`knowledge_r2_context_20261008`、`knowledge_r3_mixed_20261008`、`knowledge_r4_animation_20261008`.
- V4 edges: `edge0:hub>round1`、`edge1:hub>round2`、`edge2:hub>round3`、`edge3:hub>round4`、`edge_absorb7:absorb7_20261008>hub`、`knowledge_edge_1:hub>knowledge_r1_terms_20261008`、`knowledge_edge_2:hub>knowledge_r2_context_20261008`、`knowledge_edge_3:hub>knowledge_r3_mixed_20261008`、`knowledge_edge_4:hub>knowledge_r4_animation_20261008`.
- File refs: 。
- Wikilinks: knowledge_r1_terms_20261008→感受三元论文_L1_MD库/18_主观感受吸收_R1_名词多感受来源_大白话；knowledge_r2_context_20261008→感受三元论文_L1_MD库/19_主观感受吸收_R2_意境选择与语义激活_大白话；knowledge_r3_mixed_20261008→感受三元论文_L1_MD库/20_主观感受吸收_R3_混合竞争与转义_大白话；knowledge_r4_animation_20261008→感受三元论文_L1_MD库/21_主观感受吸收_R4_动画表达与制作规则_大白话。
- Markdown refs: round1→感受三元论文_L1_MD库/13_主观感受_第1轮_概念边界与第一人称方法_大白话.md；round2→感受三元论文_L1_MD库/14_主观感受_第2轮_构成拆解与十元候选编码_大白话.md；round3→感受三元论文_L1_MD库/15_主观感受_第3轮_轮盘与表达工具比较_大白话.md；round4→感受三元论文_L1_MD库/16_主观感受_第4轮_反例盲测与理论验收门槛_大白话.md；refs→感受三元论文_L1_MD库/11_第三解释路线_主观感受构成_R0_大白话.md；refs→感受三元论文_L1_MD库/12_主观感受构成_R1_开题报告与文献_大白话.md；absorb7_20261008→感受三元论文_L1_MD库/17_主观感受外部知识吸收_第一批七项_大白话.md。
- URLs: 。
- 原文工单引用（非归属裁决）: 674-283、674-297；group IDs: 。

### `AI问题解决Canvas/五行十元研究/R2_感受模型影响面盘点_20261007.canvas`
- blob `db079af7d717b329c5e44b208242d314d61b0e9b`; 7节点/8边；types{text:7}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `title`、`count`、`keep`、`rewrite`、`down`、`block`、`r3`.
- V4 edges: `e1:title>count`、`e2:title>keep`、`e3:title>rewrite`、`e4:count>down`、`e5:keep>block`、`e6:rewrite>r3`、`e7:down>block`、`e8:block>r3`.
- File refs: 。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。
<!-- CANVAS-V4-BATCH-A34-END -->

## Canvas V4 节点定位增量｜2026-12-09 R06-A35
<!-- CANVAS-V4-BATCH-A35-BEGIN -->
本批唯一未登记blob 13；当前尚缺 92；覆盖路径 13；失败 0。原Canvas只读；group不升格语义父子，边不升格理论关系，674仅原文引用。

### `AI问题解决Canvas/五行十元研究/R5_五行与中国传统理论网络.canvas`
- blob `b3e6086466130835d65b328012f0df126bc774ce`; 13节点/15边；types{text:13}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `root`、`qi`、`yy`、`wuxing`、`yijing`、`ganying`、`taiji`、`conf`、`dao`、`tcm`、`rule1`、`rule2`、`summary`.
- V4 edges: `e_qi_yy:qi>yy`、`e_yy_wx:yy>wuxing`、`e_qi_wx:qi>wuxing`、`e_yi_wx:yijing>wuxing`、`e_wx_ganying:wuxing>ganying`、`e_taiji_yy:taiji>yy`、`e_taiji_wx:taiji>wuxing`、`e_wx_conf:wuxing>conf`、`e_wx_dao:wuxing>dao`、`e_wx_tcm:wuxing>tcm`、`e_qi_tcm:qi>tcm`、`e_yy_tcm:yy>tcm`、`e_rules_root:rule1>root`、`e_rule2_root:rule2>root`、`e_summary_wx:summary>wuxing`.
- File refs: 。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。

### `AI问题解决Canvas/五行十元研究/R6_五行与现代关系系统网络理论.canvas`
- blob `cd194988026444769ddf209b8607dce7ce2644e2`; 15节点/14边；types{text:14,file:1}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `root`、`process`、`relations`、`graph`、`network`、`systems`、`feedback`、`sd`、`dyn`、`ontology`、`kr`、`ladder`、`boundary`、`next`、`r61`.
- V4 edges: `e1:root>process`、`e2:root>relations`、`e3:relations>graph`、`e4:graph>network`、`e5:root>systems`、`e6:systems>feedback`、`e7:feedback>sd`、`e8:sd>dyn`、`e9:root>ontology`、`e10:relations>kr`、`e11:graph>ladder`、`e12:dyn>boundary`、`e13:boundary>next`、`e_r61:next>r61`.
- File refs: r61→AI问题解决Canvas/五行十元研究/R6.1_现代概念是什么与十元位置.canvas。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。

### `AI问题解决Canvas/五行十元研究/R6.1_现代概念是什么与十元位置.canvas`
- blob `1079585913707dd9510d8d7767cb62675e483e18`; 18节点/15边；types{text:17,file:1}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `root`、`philosophy`、`process`、`ontology`、`representation`、`relation`、`kr`、`system`、`systems`、`feedback`、`formal`、`sd`、`dyn`、`ladder`、`identity`、`next`、`answer`、`r62`.
- V4 edges: `e1:root>philosophy`、`e2:root>representation`、`e3:root>system`、`e4:root>formal`、`e5:process>relation`、`e6:relation>kr`、`e7:relation>systems`、`e8:systems>feedback`、`e9:feedback>sd`、`e10:sd>dyn`、`e11:kr>identity`、`e12:dyn>ladder`、`e13:ladder>next`、`e14:answer>next`、`e_r62:root>r62`.
- File refs: r62→AI问题解决Canvas/五行十元研究/R6.2_十元映射理论核心纠偏.canvas。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。

### `AI问题解决Canvas/五行十元研究/R6.2_十元映射理论核心纠偏.canvas`
- blob `1849b2c10905cce45a39387edcce0db55c094f2b`; 12节点/10边；types{text:11,file:1}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `root`、`all`、`combo`、`wuxing`、`deep`、`domain`、`claim`、`wrong`、`modern`、`rounds`、`next`、`modern_r1`.
- V4 edges: `e1:all>combo`、`e2:combo>wuxing`、`e3:wuxing>deep`、`e4:deep>domain`、`e5:domain>claim`、`e6:root>wrong`、`e7:claim>modern`、`e8:modern>rounds`、`e9:rounds>next`、`e_modern_r1:next>modern_r1`.
- File refs: modern_r1→AI问题解决Canvas/五行十元研究/现代理论与十元/R1_十元映射链的现代身份.canvas。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。

### `AI问题解决Canvas/五行十元研究/R7_五行到十元来源审计.canvas`
- blob `da19cb21933fdecc46ad480808cfab1436db3289`; 10节点/9边；types{text:10}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `root`、`trad`、`trans`、`new`、`themes`、`relation`、`chain`、`blood`、`claim`、`test`.
- V4 edges: `e1:trad>trans`、`e2:trans>new`、`e3:new>themes`、`e4:trad>relation`、`e5:relation>chain`、`e6:root>blood`、`e7:blood>claim`、`e8:claim>test`、`e9:themes>test`.
- File refs: 。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。

### `AI问题解决Canvas/五行十元研究/R8_最终理论定位与验证边界.canvas`
- blob `156f0401aa08d9edac170bf4515c52299acfcbef`; 10节点/10边；types{text:10}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `root`、`source`、`model`、`evidence`、`no`、`yes`、`experiment`、`outcome`、`culture`、`final`.
- V4 edges: `e1:source>model`、`e2:model>evidence`、`e3:root>source`、`e4:root>model`、`e5:root>evidence`、`e6:no>final`、`e7:yes>final`、`e8:experiment>outcome`、`e9:outcome>final`、`e10:culture>final`.
- File refs: 。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: 674-284；group IDs: 。

### `AI问题解决Canvas/五行十元研究/五行十元研究总图_L1.canvas`
- blob `a5f2b24a885b5346bac570a11507b623c8414745`; 28节点/27边；types{text:15,file:13}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `root`、`A`、`R1`、`R2`、`R3`、`R4`、`B`、`R5`、`R6`、`C`、`R7`、`R8`、`sources`、`rules`、`sot`、`R1_file`、`R2_file`、`R3_file`、`R4_file`、`R5_file`、`R5_network`、`R5_canvas`、`R6_file`、`R6_canvas`、`R7_file`、`R7_canvas`、`R8_file`、`R8_canvas`.
- V4 edges: `e_root_A:root>A`、`e_A_R1:A>R1`、`e_R1_R2:R1>R2`、`e_A_R3:A>R3`、`e_R3_R4:R3>R4`、`e_A_B:A>B`、`e_B_R5:B>R5`、`e_R5_R6:R5>R6`、`e_B_C:B>C`、`e_C_R7:C>R7`、`e_R7_R8:R7>R8`、`e_sources_root:sources>root`、`e_rules_root:rules>root`、`e_R8_sot:R8>sot`、`e_R1_file:R1>R1_file`、`e_R2_file:R2>R2_file`、`e_R3_file:R3>R3_file`、`e_R4_file:R4>R4_file`、`e_R5_file:R5>R5_file`、`e_R5_network:R5>R5_network`、`e_R5_canvas:R5>R5_canvas`、`e_R6_file:R6>R6_file`、`e_R6_canvas:R6>R6_canvas`、`e_R7_file:R7>R7_file`、`e_R7_canvas:R7>R7_canvas`、`e_R8_file:R8>R8_file`、`e_R8_canvas:R8>R8_canvas`.
- File refs: sot→AI问题解决Canvas/五行十元研究/00_五行十元研究总纲.md；R1_file→AI问题解决Canvas/五行十元研究/R1_五行是什么_概念词义与早期材料.md；R2_file→AI问题解决Canvas/五行十元研究/R2_五行怎样运作_生克循环方向与条件.md；R3_file→AI问题解决Canvas/五行十元研究/R3_五行怎样发展_从分类到相关宇宙论.md；R4_file→AI问题解决Canvas/五行十元研究/R4_五行批判_任意配属不可证伪与认识论边界.md；R5_file→AI问题解决Canvas/五行十元研究/R5_五行与中国传统理论网络.md；R5_canvas→AI问题解决Canvas/五行十元研究/R5_五行与中国传统理论网络.canvas；R6_file→AI问题解决Canvas/五行十元研究/R6_五行与现代关系系统网络理论.md；R6_canvas→AI问题解决Canvas/五行十元研究/R6_五行与现代关系系统网络理论.canvas；R7_file→AI问题解决Canvas/五行十元研究/R7_五行到十元来源审计.md；R7_canvas→AI问题解决Canvas/五行十元研究/R7_五行到十元来源审计.canvas；R8_file→AI问题解决Canvas/五行十元研究/R8_最终理论定位与验证边界.md；R8_canvas→AI问题解决Canvas/五行十元研究/R8_最终理论定位与验证边界.canvas。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: 674-284；group IDs: 。

### `AI问题解决Canvas/五行十元研究/十元审美构成研究/R1_审美变量与实验语法冻结.canvas`
- blob `fadb41c8c043a9eed715a67aa9ddca2d5a3f0443`; 12节点/13边；types{text:12}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `root`、`core`、`modules`、`conditions`、`phases`、`blind`、`controls`、`stimulus`、`schema`、`prediction`、`bend`、`next`.
- V4 edges: `e1:root>core`、`e2:core>modules`、`e3:root>conditions`、`e4:conditions>phases`、`e5:root>blind`、`e6:blind>controls`、`e7:conditions>stimulus`、`e8:stimulus>schema`、`e9:conditions>prediction`、`e10:blind>bend`、`e11:phases>next`、`e12:controls>next`、`e13:bend>next`.
- File refs: 。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。

### `AI问题解决Canvas/五行十元研究/十元审美构成研究/R2_同型统一与关系对折最小实验.canvas`
- blob `e9b809a6a330af1335d0dc877936a6b7dc950a5c`; 12节点/11边；types{text:12}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `root`、`why`、`matrix`、`stage0`、`random`、`stimuli`、`measure`、`viewer`、`hypotheses`、`results`、`status`、`next`.
- V4 edges: `e1:root>why`、`e2:why>matrix`、`e3:matrix>stage0`、`e4:stage0>random`、`e5:random>stimuli`、`e6:stimuli>measure`、`e7:measure>viewer`、`e8:viewer>hypotheses`、`e9:hypotheses>results`、`e10:results>status`、`e11:status>next`.
- File refs: 。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。

### `AI问题解决Canvas/五行十元研究/十元审美构成研究/R3_动态链魅力实验协议.canvas`
- blob `6a694819be95b7fbe2de5e4d48ca39bcb2794af0`; 13节点/12边；types{text:13}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `root`、`target`、`das`、`patterns`、`abl`、`phasea`、`phaseb`、`gate`、`hyp`、`pred`、`matrix`、`split`、`next`.
- V4 edges: `e1:root>target`、`e2:target>das`、`e3:root>patterns`、`e4:patterns>abl`、`e5:patterns>phasea`、`e6:phasea>phaseb`、`e7:patterns>gate`、`e8:gate>hyp`、`e9:hyp>pred`、`e10:pred>matrix`、`e11:matrix>split`、`e12:split>next`.
- File refs: 。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。

### `AI问题解决Canvas/五行十元研究/十元审美构成研究/十元审美构成研究_L1.canvas`
- blob `dd5453ffe984ea846f5d49ec686dc5874abfbd86`; 18节点/19边；types{text:15,file:3}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `root`、`a1`、`a2`、`a3`、`a4`、`metrics`、`existing`、`warning`、`r1`、`r2`、`r3`、`r4`、`r5`、`logic`、`next`、`r1_file`、`r2_file`、`r3_file`.
- V4 edges: `e1:root>a1`、`e2:root>a2`、`e3:root>a3`、`e4:root>a4`、`e5:a1>metrics`、`e6:a2>metrics`、`e7:a3>existing`、`e8:a4>warning`、`e9:metrics>r1`、`e10:r1>r2`、`e11:r2>r3`、`e12:r3>r4`、`e13:r4>r5`、`e14:warning>logic`、`e15:r5>logic`、`e16:logic>next`、`e_r1_file:r1>r1_file`、`e_r2_file:r2>r2_file`、`e_r3_file:r3>r3_file`.
- File refs: r1_file→AI问题解决Canvas/五行十元研究/十元审美构成研究/R1_审美变量与实验语法冻结.canvas；r2_file→AI问题解决Canvas/五行十元研究/十元审美构成研究/R2_同型统一与关系对折最小实验.canvas；r3_file→AI问题解决Canvas/五行十元研究/十元审美构成研究/R3_动态链魅力实验协议.canvas。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。

### `AI问题解决Canvas/五行十元研究/现代理论与十元/R1_十元映射链的现代身份.canvas`
- blob `b741a2e33e3387c559d2e7904bd00d4039b4f2f1`; 13节点/11边；types{text:12,file:1}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `root`、`color`、`abstract`、`composition`、`wuxing`、`relations`、`smt`、`notanalogy`、`math`、`stack`、`conflict`、`next`、`r2_file`.
- V4 edges: `e1:color>abstract`、`e2:abstract>composition`、`e3:composition>wuxing`、`e4:wuxing>relations`、`e5:relations>smt`、`e6:smt>notanalogy`、`e7:relations>math`、`e8:root>stack`、`e9:conflict>stack`、`e10:stack>next`、`e_r2_file:next>r2_file`.
- File refs: r2_file→AI问题解决Canvas/五行十元研究/现代理论与十元/R2_结构保持判据.canvas。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。

### `AI问题解决Canvas/五行十元研究/现代理论与十元/R2_结构保持判据.canvas`
- blob `827bcdfa0d5f66114ec68e51e364af9854ad5fc9`; 15节点/13边；types{text:14,file:1}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `root`、`episode`、`allow`、`hard1`、`hard2`、`gentner`、`levels`、`false`、`math`、`tsig`、`soft`、`test`、`next`、`five_axis_branch`、`axis_priority_note`.
- V4 edges: `e1:root>episode`、`e2:episode>hard1`、`e3:hard1>hard2`、`e4:hard2>gentner`、`e5:gentner>levels`、`e6:levels>false`、`e7:hard2>math`、`e8:levels>tsig`、`e9:tsig>test`、`e10:soft>tsig`、`e11:test>next`、`e_five_axis_branch:next>five_axis_branch`、`e_axis_priority_note:five_axis_branch>axis_priority_note`.
- File refs: five_axis_branch→AI问题解决Canvas/五行十元研究/现代理论与十元/R2.1_五轴跨领域结构保持.canvas。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。
<!-- CANVAS-V4-BATCH-A35-END -->

## Canvas V4 节点定位增量｜2026-12-09 R06-A36
<!-- CANVAS-V4-BATCH-A36-BEGIN -->
本批唯一未登记blob 13；当前尚缺 79；覆盖路径 13；失败 0。原Canvas只读；group不升格语义父子，边不升格理论关系，674仅原文引用。

### `AI问题解决Canvas/五行十元研究/现代理论与十元/R2.1_五轴跨领域结构保持.canvas`
- blob `4aa8b2a5dfe1fbdc7bd885e1b16380b1295aeb84`; 14节点/18边；types{text:13,file:1}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `root`、`wood`、`fire`、`earth`、`metal`、`water`、`axisrule`、`generation`、`overcome`、`crossdomain`、`qaxis`、`correction`、`next`、`aesthetic_branch`.
- V4 edges: `e1:root>wood`、`e2:root>fire`、`e3:root>earth`、`e4:root>metal`、`e5:root>water`、`e6:wood>axisrule`、`e7:fire>axisrule`、`e8:earth>axisrule`、`e9:metal>axisrule`、`e10:water>axisrule`、`e11:axisrule>generation`、`e12:axisrule>overcome`、`e13:generation>crossdomain`、`e14:overcome>crossdomain`、`e15:crossdomain>qaxis`、`e16:qaxis>correction`、`e17:correction>next`、`e_aesthetic_branch:next>aesthetic_branch`.
- File refs: aesthetic_branch→AI问题解决Canvas/五行十元研究/十元审美构成研究/十元审美构成研究_L1.canvas。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。

### `AI问题解决Canvas/创作意图结构化研究_L1.canvas`
- blob `c939f1d7f054352b95fc78e04602dd2277047f31`; 46节点/45边；types{text:37,file:9}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `root`、`routeA`、`routeB`、`routeC`、`routeD`、`routeE`、`layers`、`tenyuan`、`notnode`、`baseline`、`r1`、`r2`、`r3`、`r4`、`r5`、`routefile`、`three_dirs_context`、`dir1_context`、`dir2_context`、`dir3_context`、`r1_result_file`、`r1_taxonomy`、`r1_tenyuan_gate`、`r2_result_file`、`r2_schema`、`r2_ten_scope`、`r3_result_file`、`r3_corrections`、`r3_layer`、`r3_outscope`、`r3_candidate`、`r4_result_file`、`r4_kill`、`r4_keep`、`r4_bridge`、`r4_tenrole`、`r5_result_file`、`r5_design`、`r5_data`、`r5_stop`、`r5_end`、`teaching_entry`、`teaching_note`、`relation_dependency_correction`、`relation_dependency_rule`、`mapping_first_v2`.
- V4 edges: `a0:routeA>layers`、`a1:routeB>layers`、`a2:routeC>layers`、`a3:routeD>layers`、`a4:routeE>layers`、`a5:layers>root`、`a6:root>tenyuan`、`a7:tenyuan>notnode`、`a8:notnode>baseline`、`r01:root>r1`、`r12:r1>r2`、`r23:r2>r3`、`r34:r3>r4`、`r45:r4>r5`、`ctx0:three_dirs_context>dir1_context`、`ctx1:dir1_context>dir2_context`、`ctx2:dir2_context>dir3_context`、`ctx3:dir3_context>root`、`r1res:r1>r1_result_file`、`r1tax:r1_result_file>r1_taxonomy`、`r1gate:r1_taxonomy>r1_tenyuan_gate`、`r2file:r2>r2_result_file`、`r2schema:r2_result_file>r2_schema`、`r2scope:r2_schema>r2_ten_scope`、`r3file:r3>r3_result_file`、`r3corr:r3_result_file>r3_corrections`、`r3layer:r3_corrections>r3_layer`、`r3out:r3_layer>r3_outscope`、`r3cand:r3_layer>r3_candidate`、`r4file:r4>r4_result_file`、`r4kill:r4_result_file>r4_kill`、`r4keep:r4_kill>r4_keep`、`r4bridge:r4_keep>r4_bridge`、`r4tenrole:r4_keep>r4_tenrole`、`r5file:r5>r5_result_file`、`r5design:r5_result_file>r5_design`、`r5data:r5_design>r5_data`、`r5stop:r5_design>r5_stop`、`r5end:r5_data>r5_end`、`r5end2:r5_stop>r5_end`、`teach_entry_edge:dir3_context>teaching_entry`、`teach_note_edge:teaching_entry>teaching_note`、`corr_from_r3:r3>relation_dependency_correction`、`corr_rule:relation_dependency_correction>relation_dependency_rule`、`mapping_first_edge:root>mapping_first_v2`.
- File refs: routefile→AI问题解决Canvas/创作意图结构化研究_L1_研究路线.md；r1_result_file→AI问题解决Canvas/创作意图结构化研究_R1_现有方法谱系.md；r2_result_file→AI问题解决Canvas/创作意图结构化研究_R2_Schema字段矩阵.md；r3_result_file→AI问题解决Canvas/创作意图结构化研究_R3_十元逐项映射.md；r4_result_file→AI问题解决Canvas/创作意图结构化研究_R4_GAP新增性审计.md；r5_result_file→AI问题解决Canvas/创作意图结构化研究_R5_B0-B4对照验证设计.md；teaching_entry→AI问题解决Canvas/创作意图论文_大白话教学总图_L1.canvas；relation_dependency_correction→AI问题解决Canvas/创作意图结构化研究_关键纠错_生克补依赖十元端点.md；mapping_first_v2→AI问题解决Canvas/创作意图结构化研究_关键纠错_v2_十元先映射后关系.md。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。

### `AI问题解决Canvas/创作意图论文_大白话教学总图_L1.canvas`
- blob `4d30669bcb8dfa9f1367c9eb3eef9f56d843ae18`; 19节点/18边；types{text:17,file:2}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `root`、`d1`、`d2`、`d3`、`social`、`ten`、`verify`、`teachroot`、`s1`、`s2`、`s3`、`s4`、`s5`、`s6`、`course`、`terms`、`file`、`lesson1`、`mapping_model_note`.
- V4 edges: `e1:d1>d2`、`e2:d2>d3`、`e3:d3>root`、`e4:social>ten`、`e5:ten>verify`、`e6:root>social`、`e7:root>teachroot`、`e8:teachroot>s1`、`e9:s1>s2`、`e10:s2>s3`、`e11:s3>s4`、`e12:s4>s5`、`e13:s5>s6`、`e14:s6>course`、`e15:course>terms`、`e16:terms>file`、`lesson1edge:course>lesson1`、`mapping_model_edge:ten>mapping_model_note`.
- File refs: file→AI问题解决Canvas/创作意图论文_社会名词大白话教学路线.md；lesson1→AI问题解决Canvas/275_我要学习的知识/论文方向3专项/01_Node_Edge_RelationType.md。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。

### `AI问题解决Canvas/十元现代理论定位研究_L1.canvas`
- blob `814b903691fe8756d3db29f7a85ba3dc3acfb379`; 16节点/15边；types{text:11,file:5}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `root`、`genealogy`、`runtime`、`modern`、`name`、`q1`、`q2`、`profile`、`candidates`、`gates`、`paper`、`researchfile`、`genealogy_file`、`r1`、`r2`、`r3`.
- V4 edges: `e1:genealogy>root`、`e2:runtime>root`、`e3:modern>root`、`e4:root>name`、`e5:root>q1`、`e6:q1>q2`、`e7:q2>profile`、`e8:q2>candidates`、`e9:candidates>gates`、`e10:gates>paper`、`e11:paper>researchfile`、`e12:genealogy_file>genealogy`、`e13:r1>runtime`、`e14:r2>modern`、`e15:r3>candidates`.
- File refs: researchfile→01-十元系统/十元现代理论定位研究_总纲_v1.0.md；genealogy_file→01-十元系统/00_十元理论来源链_用户口述冻结_20261007.md；r1→AI问题解决Canvas/论文方向3_v2_十元映射模型_R1_本体重建.md；r2→AI问题解决Canvas/论文方向3_v2_十元映射模型_R2_社会comparison_family.md；r3→AI问题解决Canvas/论文方向3_v2_十元映射模型_R3_真实差异审计.md。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。

### `AI问题解决Canvas/四主问题与社会映射/SOCIAL_TO_US_社会到我们_学习与吸收.canvas`
- blob `d207446ee34ad0a7189ba8a06d1319abe8472d4f`; 42节点/49边；types{text:42}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `root`、`center2`、`r1`、`r2`、`r3`、`c`、`d`、`e`、`f`、`later`、`absorbed`、`stop`、`gate`、`center3`、`c3_r1`、`c3_r2`、`ai_learn`、`user_learn`、`human_ai_validate`、`machine_verify`、`human_gt`、`c3_gate`、`v2_center`、`v2_absorbed`、`v2_p0`、`v2_g01`、`v2_g09`、`v2_g05`、`v2_p1`、`v2_g02`、`v2_g03`、`v2_g06`、`v2_g08`、`v2_g11`、`v2_p2`、`v2_g07`、`v2_g04`、`v2_g10`、`v2_g12`、`v2_verify7`、`v2_gate`、`v2_done`.
- V4 edges: `root_c2:root>center2`、`root_c3:root>center3`、`c2_r1:center2>r1`、`c2_r2:center2>r2`、`c2_r3:center2>r3`、`c2_c:center2>c`、`c2_d:center2>d`、`c2_e:center2>e`、`c2_f:center2>f`、`c2_later:c>later`、`c2_abs:e>absorbed`、`c2_stop:f>stop`、`c2_gate:absorbed>gate`、`c3_r1e:center3>c3_r1`、`c3_r2e:center3>c3_r2`、`c3_ai:center3>ai_learn`、`c3_user:center3>user_learn`、`c3_val:center3>human_ai_validate`、`val_machine:human_ai_validate>machine_verify`、`val_human:human_ai_validate>human_gt`、`gate3a:machine_verify>c3_gate`、`gate3b:human_gt>c3_gate`、`v2_e01:v2_center>v2_absorbed`、`v2_e02:v2_center>v2_p0`、`v2_e03:v2_center>v2_p1`、`v2_e04:v2_center>v2_p2`、`v2_e05:v2_center>v2_verify7`、`v2_e06:v2_center>v2_done`、`v2_e07:v2_center>v2_gate`、`v2_e08:v2_p0>v2_g01`、`v2_e09:v2_p0>v2_g09`、`v2_e10:v2_p0>v2_g05`、`v2_e11:v2_p1>v2_g02`、`v2_e12:v2_p1>v2_g03`、`v2_e13:v2_p1>v2_g06`、`v2_e14:v2_p1>v2_g08`、`v2_e15:v2_p1>v2_g11`、`v2_e16:v2_p2>v2_g07`、`v2_e17:v2_p2>v2_g04`、`v2_e18:v2_p2>v2_g10`、`v2_e19:v2_p2>v2_g12`、`v2_e20:v2_g01>v2_g02`、`v2_e21:v2_g01>v2_g03`、`v2_e22:v2_g05>v2_g06`、`v2_e23:v2_g09>v2_g08`、`v2_e24:v2_g08>v2_g07`、`v2_e25:v2_g02>v2_g04`、`v2_e26:v2_g03>v2_g04`、`v2_e27:v2_g09>v2_g10`.
- File refs: 。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。

### `AI问题解决Canvas/四主问题与社会映射/US_TO_SOCIAL_我们到社会_贡献与验证.canvas`
- blob `0ad571548515b86daa196846a79cda8039ab4462`; 6节点/5边；types{text:6}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `root`、`c`、`d`、`e`、`f`、`chain`.
- V4 edges: `e1:root>c`、`e2:root>d`、`e3:root>e`、`e4:root>f`、`e5:root>chain`.
- File refs: 。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。

### `AI问题解决Canvas/我的方向地图_L1.canvas`
- blob `665ac233dca2eb53fa0a0330b8ef93ce4ed504a4`; 11节点/13边；types{text:9,file:2}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `root`、`c_intent`、`c_constraint`、`d_agency`、`e_eval`、`f_prod`、`h_author`、`practice`、`paper`、`thesis_cut`、`source`.
- V4 edges: `e_src_root:source>root`、`e_root_intent:root>c_intent`、`e_root_constraint:root>c_constraint`、`e_root_agency:root>d_agency`、`e_root_eval:root>e_eval`、`e_root_prod:root>f_prod`、`e_root_h:root>h_author`、`e_root_practice:root>practice`、`e_root_paper:root>paper`、`e_intent_cut:c_intent>thesis_cut`、`e_constraint_cut:c_constraint>thesis_cut`、`e_eval_cut:e_eval>thesis_cut`、`e_prod_cut:f_prod>thesis_cut`.
- File refs: paper→AI问题解决Canvas/论文问题系统_L1.canvas；source→AI问题解决Canvas/AI问题解决总图_L1.canvas。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。

### `AI问题解决Canvas/论文候选方向_L1.canvas`
- blob `50f97517ab169787187423b5ebb98b4717c40cd7`; 26节点/26边；types{text:21,file:5}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `root`、`history`、`history_summary`、`c11`、`meaning`、`fang`、`exp`、`register`、`c12`、`c12_value`、`c12_scope`、`core_dims`、`interfaces`、`external_creator`、`method112`、`social_value`、`claim`、`wuxing_lit`、`three_dir_r1`、`dir1_sovereignty`、`dir2_aesthetic`、`dir3_intent`、`dir_f_bg`、`three_dir_r2`、`r2_three_formats`、`r2_major_find`.
- V4 edges: `e0:history>root`、`e1:root>c11`、`e2:c11>meaning`、`e3:c11>fang`、`e4:external_creator>exp`、`e5:meaning>interfaces`、`e6:interfaces>external_creator`、`e7:c11>register`、`e12:root>c12`、`e12v:c12>c12_value`、`e12s:c12_value>c12_scope`、`e_dims:c11>core_dims`、`e_interfaces:core_dims>interfaces`、`e_external:fang>external_creator`、`e112:exp>method112`、`e_social:method112>social_value`、`e_claim:social_value>claim`、`e_wuxing_lit:c11>wuxing_lit`、`e_three_r1:root>three_dir_r1`、`e_d1:three_dir_r1>dir1_sovereignty`、`e_d2:dir1_sovereignty>dir2_aesthetic`、`e_d3:dir2_aesthetic>dir3_intent`、`e_df:dir3_intent>dir_f_bg`、`e_three_r2:three_dir_r1>three_dir_r2`、`e_r2_formats:three_dir_r2>r2_three_formats`、`e_r2_find:r2_three_formats>r2_major_find`.
- File refs: history→AI问题解决Canvas/论文同辈研究地图_R8_10个候选方向_不冻结.md；register→AI问题解决Canvas/论文候选方向_登记.md；wuxing_lit→AI问题解决Canvas/论文候选11_五行文献研究路线.md；three_dir_r1→AI问题解决Canvas/论文三方向_R1_边界收束.md；three_dir_r2→AI问题解决Canvas/论文三方向_R2_别人怎么写_15篇拆解.md。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: 674-278、674-123；group IDs: 。

### `AI问题解决Canvas/论文同辈研究地图_L1.canvas`
- blob `0444e5937e54d62113a8c28d59ab99ac8f205aeb`; 27节点/35边；types{text:18,file:9}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `root`、`papers`、`clusters`、`methods`、`trend`、`crowded`、`candidate`、`rounds`、`rules`、`r1_done`、`r1_trend`、`r1_file`、`r2_done`、`r2_file`、`r3_done`、`r3_file`、`r4_done`、`r4_file`、`start_here_plain`、`r5_done`、`r5_file`、`r6_done`、`r6_file`、`r7_done`、`r7_file`、`r8_done`、`r8_file`.
- V4 edges: `e1:root>papers`、`e2:papers>clusters`、`e3:clusters>methods`、`e4:clusters>trend`、`e5:trend>crowded`、`e6:methods>crowded`、`e7:crowded>candidate`、`e8:rounds>root`、`e9:rules>root`、`e10:rounds>r1_done`、`e11:r1_done>r1_file`、`e12:r1_done>r1_trend`、`e13:r1_trend>trend`、`e14:rounds>r2_done`、`e15:r2_done>r2_file`、`e16:r2_done>clusters`、`e17:rounds>r3_done`、`e18:r3_done>r3_file`、`e19:r3_done>methods`、`e20:rounds>r4_done`、`e21:r4_done>r4_file`、`e22:r4_done>trend`、`e_plain_start:start_here_plain>root`、`e_r5a:r4_done>r5_done`、`e_r5b:r5_done>r5_file`、`e_r5c:r5_done>crowded`、`e_r6a:r5_done>r6_done`、`e_r6b:r6_done>r6_file`、`e_r6c:r6_done>candidate`、`e_r7a:r6_done>r7_done`、`e_r7b:r7_done>r7_file`、`e_r7c:r7_done>candidate`、`e_r8a:r7_done>r8_done`、`e_r8b:r8_done>r8_file`、`e_r8c:r8_done>candidate`.
- File refs: r1_file→AI问题解决Canvas/论文同辈研究地图_R1_大白话版.md；r2_file→AI问题解决Canvas/论文同辈研究地图_R2_大白话版.md；r3_file→AI问题解决Canvas/论文同辈研究地图_R3_大白话版.md；r4_file→AI问题解决Canvas/论文同辈研究地图_R4_大白话版.md；start_here_plain→AI问题解决Canvas/论文同辈研究地图_00_从这里找灵感.md；r5_file→AI问题解决Canvas/论文同辈研究地图_R5_哪些方向已经很挤.md；r6_file→AI问题解决Canvas/论文同辈研究地图_R6_没那么挤但资料够.md；r7_file→AI问题解决Canvas/论文同辈研究地图_R7_和现有项目材料对接.md；r8_file→AI问题解决Canvas/论文同辈研究地图_R8_10个候选方向_不冻结.md。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。

### `AI问题解决Canvas/论文外部灵感_Camera中控台.canvas`
- blob `ec2376bf7520cb2e6ef463c4a4c68dc01b846814`; 121节点/120边；types{text:119,file:2}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `root`、`r1`、`r1_c1`、`r1_c2`、`r1_c3`、`r1_c4`、`r2`、`r2_c1`、`r2_c2`、`r2_c3`、`r2_c4`、`r3`、`r3_c1`、`r3_c2`、`r3_c3`、`r3_c4`、`r4`、`r4_c1`、`r4_c2`、`r4_c3`、`r4_c4`、`r5`、`r5_c1`、`r5_c2`、`r5_c3`、`r5_c4`、`r6`、`r6_c1`、`r6_c2`、`r6_c3`、`r6_c4`、`r7`、`r7_c1`、`r7_c2`、`r7_c3`、`r7_c4`、`r8`、`r8_c1`、`r8_c2`、`r8_c3`、`r8_c4`、`r9`、`r9_c1`、`r9_c2`、`r9_c3`、`r9_c4`、`r10`、`r10_c1`、`r10_c2`、`r10_c3`、`r10_c4`、`write_1`、`write_2`、`write_3`、`write_4`、`write_5`、`write_6`、`write_rule`、`p_round_hub`、`p1_entry`、`p1_method`、`p2_entry`、`p2_method`、`p3_entry`、`p3_russell`、`p3_schloss`、`p3_silvia`、`p3_scherer`、`p3_gew`、`p3_template`、`p3_apply`、`p4_entry`、`p4_layers`、`p4_three`、`p4_ten`、`p4_wheel`、`p4_five`、`p4_double`、`p4_boundary`、`p5_entry`、`p5_branches`、`p1_verified_1`、`p1_verified_2`、`p1_verified_3`、`p1_verified_4`、`p1_verified_5`、`p2_verified_1`、`p2_verified_2`、`p2_verified_3`、`p2_verified_4`、`p2_verified_5`、`p2_verified_6`、`p2_verified_7`、`p2_verified_8`、`p2_verified_9`、`p2_verified_10`、`p2_verified_11`、`p2_verified_12`、`p5_verified_1`、`p5_verified_2`、`p5_verified_3`、`p5_verified_4`、`p5_verified_5`、`p5_verified_6`、`p5_verified_7`、`p5_verified_8`、`p5_verified_9`、`p5_verified_10`、`subjective_route3_root`、`subjective_route3_firstperson`、`subjective_route3_composition`、`subjective_route3_literature`、`subjective_route3_details`、`issue300_center`、`issue300_route`、`issue300_wood`、`issue300_fire`、`issue300_earth`、`issue300_metal`、`issue300_water`、`issue300_md`.
- V4 edges: `e_root_r1:root>r1`、`e_r1_1:r1>r1_c1`、`e_r1_2:r1>r1_c2`、`e_r1_3:r1>r1_c3`、`e_r1_4:r1>r1_c4`、`e_root_r2:root>r2`、`e_r2_1:r2>r2_c1`、`e_r2_2:r2>r2_c2`、`e_r2_3:r2>r2_c3`、`e_r2_4:r2>r2_c4`、`e_root_r3:root>r3`、`e_r3_1:r3>r3_c1`、`e_r3_2:r3>r3_c2`、`e_r3_3:r3>r3_c3`、`e_r3_4:r3>r3_c4`、`e_root_r4:root>r4`、`e_r4_1:r4>r4_c1`、`e_r4_2:r4>r4_c2`、`e_r4_3:r4>r4_c3`、`e_r4_4:r4>r4_c4`、`e_root_r5:root>r5`、`e_r5_1:r5>r5_c1`、`e_r5_2:r5>r5_c2`、`e_r5_3:r5>r5_c3`、`e_r5_4:r5>r5_c4`、`e_root_r6:root>r6`、`e_r6_1:r6>r6_c1`、`e_r6_2:r6>r6_c2`、`e_r6_3:r6>r6_c3`、`e_r6_4:r6>r6_c4`、`e_root_r7:root>r7`、`e_r7_1:r7>r7_c1`、`e_r7_2:r7>r7_c2`、`e_r7_3:r7>r7_c3`、`e_r7_4:r7>r7_c4`、`e_root_r8:root>r8`、`e_r8_1:r8>r8_c1`、`e_r8_2:r8>r8_c2`、`e_r8_3:r8>r8_c3`、`e_r8_4:r8>r8_c4`、`e_root_r9:root>r9`、`e_r9_1:r9>r9_c1`、`e_r9_2:r9>r9_c2`、`e_r9_3:r9>r9_c3`、`e_r9_4:r9>r9_c4`、`e_root_r10:root>r10`、`e_r10_1:r10>r10_c1`、`e_r10_2:r10>r10_c2`、`e_r10_3:r10>r10_c3`、`e_r10_4:r10>r10_c4`、`write_root:root>write_1`、`write_1_to_2:write_1>write_2`、`write_2_to_3:write_2>write_3`、`write_3_to_4:write_3>write_4`、`write_4_to_5:write_4>write_5`、`write_5_to_6:write_5>write_6`、`write_rule_edge:write_1>write_rule`、`p_edge_root_p_round_hub:root>p_round_hub`、`p_edge_p_round_hub_p1_entry:p_round_hub>p1_entry`、`p_edge_p1_entry_p1_method:p1_entry>p1_method`、`p_edge_p_round_hub_p2_entry:p_round_hub>p2_entry`、`p_edge_p2_entry_p2_method:p2_entry>p2_method`、`p_edge_p_round_hub_p3_entry:p_round_hub>p3_entry`、`p_edge_p3_entry_p3_russell:p3_entry>p3_russell`、`p_edge_p3_entry_p3_schloss:p3_entry>p3_schloss`、`p_edge_p3_entry_p3_silvia:p3_entry>p3_silvia`、`p_edge_p3_entry_p3_scherer:p3_entry>p3_scherer`、`p_edge_p3_entry_p3_gew:p3_entry>p3_gew`、`p_edge_p3_entry_p3_template:p3_entry>p3_template`、`p_edge_p3_entry_p3_apply:p3_entry>p3_apply`、`p_edge_p_round_hub_p4_entry:p_round_hub>p4_entry`、`p_edge_p4_entry_p4_layers:p4_entry>p4_layers`、`p_edge_p4_entry_p4_three:p4_entry>p4_three`、`p_edge_p4_entry_p4_ten:p4_entry>p4_ten`、`p_edge_p4_entry_p4_wheel:p4_entry>p4_wheel`、`p_edge_p4_entry_p4_five:p4_entry>p4_five`、`p_edge_p4_entry_p4_double:p4_entry>p4_double`、`p_edge_p4_entry_p4_boundary:p4_entry>p4_boundary`、`p_edge_p_round_hub_p5_entry:p_round_hub>p5_entry`、`p_edge_p5_entry_p5_branches:p5_entry>p5_branches`、`p5e_p1_entry_p1_verified_1:p1_entry>p1_verified_1`、`p5e_p1_entry_p1_verified_2:p1_entry>p1_verified_2`、`p5e_p1_entry_p1_verified_3:p1_entry>p1_verified_3`、`p5e_p1_entry_p1_verified_4:p1_entry>p1_verified_4`、`p5e_p1_entry_p1_verified_5:p1_entry>p1_verified_5`、`p5e_p2_entry_p2_verified_1:p2_entry>p2_verified_1`、`p5e_p2_entry_p2_verified_2:p2_entry>p2_verified_2`、`p5e_p2_entry_p2_verified_3:p2_entry>p2_verified_3`、`p5e_p2_entry_p2_verified_4:p2_entry>p2_verified_4`、`p5e_p2_entry_p2_verified_5:p2_entry>p2_verified_5`、`p5e_p2_entry_p2_verified_6:p2_entry>p2_verified_6`、`p5e_p2_entry_p2_verified_7:p2_entry>p2_verified_7`、`p5e_p2_entry_p2_verified_8:p2_entry>p2_verified_8`、`p5e_p2_entry_p2_verified_9:p2_entry>p2_verified_9`、`p5e_p2_entry_p2_verified_10:p2_entry>p2_verified_10`、`p5e_p2_entry_p2_verified_11:p2_entry>p2_verified_11`、`p5e_p2_entry_p2_verified_12:p2_entry>p2_verified_12`、`p5e_p5_entry_p5_verified_1:p5_entry>p5_verified_1`、`p5e_p5_entry_p5_verified_2:p5_entry>p5_verified_2`、`p5e_p5_entry_p5_verified_3:p5_entry>p5_verified_3`、`p5e_p5_entry_p5_verified_4:p5_entry>p5_verified_4`、`p5e_p5_entry_p5_verified_5:p5_entry>p5_verified_5`、`p5e_p5_entry_p5_verified_6:p5_entry>p5_verified_6`、`p5e_p5_entry_p5_verified_7:p5_entry>p5_verified_7`、`p5e_p5_entry_p5_verified_8:p5_entry>p5_verified_8`、`p5e_p5_entry_p5_verified_9:p5_entry>p5_verified_9`、`p5e_p5_entry_p5_verified_10:p5_entry>p5_verified_10`、`subjective_route3_e1:root>subjective_route3_root`、`subjective_route3_e2:subjective_route3_root>subjective_route3_firstperson`、`subjective_route3_e3:subjective_route3_root>subjective_route3_composition`、`subjective_route3_e4:subjective_route3_root>subjective_route3_literature`、`subjective_route3_e5:subjective_route3_root>subjective_route3_details`、`subjective_route3_e6:r6>subjective_route3_root`、`issue300_e1:issue300_center>issue300_route`、`issue300_e2:issue300_route>issue300_wood`、`issue300_e3:issue300_route>issue300_fire`、`issue300_e4:issue300_route>issue300_earth`、`issue300_e5:issue300_route>issue300_metal`、`issue300_e6:issue300_route>issue300_water`、`issue300_e7:issue300_route>issue300_md`.
- File refs: subjective_route3_details→AI问题解决Canvas/感受三元论文_L1_MD库/11_第三解释路线_主观感受构成_R0_大白话.md；issue300_md→AI问题解决Canvas/感受三元论文_L1_MD库/22_674-300_导师五对十元讲解_R1-R10_文字发散_v0.1.md。
- Wikilinks: root→感受三元论文_L1_论文大白话MD/论文链接逐篇大白话解读_16个来源_20261010／📚 16个来源逐篇详解总目录；root→感受三元论文_L1_论文大白话MD/第二路线_实践引导型艺术研究_论文写法六轮大白话_20261010／📖 六轮大白话研究与论文写法；write_1→感受三元论文_L1_论文大白话MD/第二路线_实践引导型艺术研究_论文写法六轮大白话_20261010／📖 六轮大白话方法与论文写作示范；write_2→感受三元论文_L1_论文大白话MD/第二路线_实践引导型艺术研究_论文写法六轮大白话_20261010／📖 六轮大白话方法与论文写作示范；write_3→感受三元论文_L1_论文大白话MD/第二路线_实践引导型艺术研究_论文写法六轮大白话_20261010／📖 六轮大白话方法与论文写作示范；write_4→感受三元论文_L1_论文大白话MD/第二路线_实践引导型艺术研究_论文写法六轮大白话_20261010／📖 六轮大白话方法与论文写作示范；write_5→感受三元论文_L1_论文大白话MD/第二路线_实践引导型艺术研究_论文写法六轮大白话_20261010／📖 六轮大白话方法与论文写作示范；write_6→感受三元论文_L1_论文大白话MD/第二路线_实践引导型艺术研究_论文写法六轮大白话_20261010／📖 六轮大白话方法与论文写作示范；write_rule→感受三元论文_L1_论文大白话MD/第二路线_实践引导型艺术研究_论文写法六轮大白话_20261010／📖 第二路线六轮研究方法、8个来源与5000字写作示范；p_round_hub→感受三元论文_L1_论文大白话MD/P1-P5_论文研究总索引_灵感发散／五批总索引；p1_entry→感受三元论文_L1_论文大白话MD/P1_外部研究问题和检索入口_重新补查／📖 P1大白话MD；p2_entry→感受三元论文_L1_论文大白话MD/P2_同辈论文候选池_重新补查／📖 P2大白话MD；p3_entry→感受三元论文_L1_论文大白话MD/P3_别人怎样把想法写成论文_大白话；p4_entry→感受三元论文_L1_论文大白话MD/P4_三元和外部论文逐项对位_大白话；p5_entry→感受三元论文_L1_论文大白话MD/P5_第二波灵感发散_新检索成果／📖 P5大白话MD；p1_verified_1→感受三元论文_L1_论文大白话MD/论文链接逐篇大白话解读_16个来源_20261010#R01_知觉分组／📖 详细大白话解读（原文问题/方法/结论/动画例子/边界）；p1_verified_2→感受三元论文_L1_论文大白话MD/论文链接逐篇大白话解读_16个来源_20261010#R02_色彩组合／📖 详细大白话解读（原文问题/方法/结论/动画例子/边界）；p1_verified_3→感受三元论文_L1_论文大白话MD/论文链接逐篇大白话解读_16个来源_20261010#R03_审美情绪量表／📖 详细大白话解读（原文问题/方法/结论/动画例子/边界）；p1_verified_4→感受三元论文_L1_论文大白话MD/论文链接逐篇大白话解读_16个来源_20261010#R04_情绪轮工具／📖 详细大白话解读（原文问题/方法/结论/动画例子/边界）；p1_verified_5→感受三元论文_L1_论文大白话MD/论文链接逐篇大白话解读_16个来源_20261010#R05_音乐色彩／📖 详细大白话解读（原文问题/方法/结论/动画例子/边界）；p2_verified_1→感受三元论文_L1_论文大白话MD/论文链接逐篇大白话解读_16个来源_20261010#R06_情感环状模型／📖 详细大白话解读（原文问题/方法/结论/动画例子/边界）；p2_verified_2→感受三元论文_L1_论文大白话MD/论文链接逐篇大白话解读_16个来源_20261010#R07_核心情感／📖 详细大白话解读（原文问题/方法/结论/动画例子/边界）；p2_verified_3→感受三元论文_L1_论文大白话MD/论文链接逐篇大白话解读_16个来源_20261010#R02_色彩组合／📖 详细大白话解读（原文问题/方法/结论/动画例子/边界）；p2_verified_4→感受三元论文_L1_论文大白话MD/论文链接逐篇大白话解读_16个来源_20261010#R08_兴趣形成／📖 详细大白话解读（原文问题/方法/结论/动画例子/边界）；p2_verified_5→感受三元论文_L1_论文大白话MD/论文链接逐篇大白话解读_16个来源_20261010#R09_情绪动态／📖 详细大白话解读（原文问题/方法/结论/动画例子/边界）；p2_verified_6→感受三元论文_L1_论文大白话MD/论文链接逐篇大白话解读_16个来源_20261010#R10_关系意义／📖 详细大白话解读（原文问题/方法/结论/动画例子/边界）；p2_verified_7→感受三元论文_L1_论文大白话MD/论文链接逐篇大白话解读_16个来源_20261010#R04_情绪轮工具／📖 详细大白话解读（原文问题/方法/结论/动画例子/边界）；p2_verified_8→感受三元论文_L1_论文大白话MD/论文链接逐篇大白话解读_16个来源_20261010#R11_审美处理／📖 详细大白话解读（原文问题/方法/结论/动画例子/边界）；p2_verified_9→感受三元论文_L1_论文大白话MD/论文链接逐篇大白话解读_16个来源_20261010#R12_情绪建构／📖 详细大白话解读（原文问题/方法/结论/动画例子/边界）；p2_verified_10→感受三元论文_L1_论文大白话MD/论文链接逐篇大白话解读_16个来源_20261010#R13_关系主题测验／📖 详细大白话解读（原文问题/方法/结论/动画例子/边界）；p2_verified_11→感受三元论文_L1_论文大白话MD/论文链接逐篇大白话解读_16个来源_20261010#R05_音乐色彩／📖 详细大白话解读（原文问题/方法/结论/动画例子/边界）；p2_verified_12→感受三元论文_L1_论文大白话MD/论文链接逐篇大白话解读_16个来源_20261010#R03_审美情绪量表／📖 详细大白话解读（原文问题/方法/结论/动画例子/边界）；p5_verified_1→感受三元论文_L1_论文大白话MD/论文链接逐篇大白话解读_16个来源_20261010#R01_知觉分组／📖 详细大白话解读（原文问题/方法/结论/动画例子/边界）；p5_verified_2→感受三元论文_L1_论文大白话MD/论文链接逐篇大白话解读_16个来源_20261010#R12_情绪建构／📖 详细大白话解读（原文问题/方法/结论/动画例子/边界）；p5_verified_3→感受三元论文_L1_论文大白话MD/论文链接逐篇大白话解读_16个来源_20261010#R03_审美情绪量表／📖 详细大白话解读（原文问题/方法/结论/动画例子/边界）；p5_verified_4→感受三元论文_L1_论文大白话MD/论文链接逐篇大白话解读_16个来源_20261010#R14_敬畏神圣／📖 详细大白话解读（原文问题/方法/结论/动画例子/边界）；p5_verified_5→感受三元论文_L1_论文大白话MD/论文链接逐篇大白话解读_16个来源_20261010#R05_音乐色彩／📖 详细大白话解读（原文问题/方法/结论/动画例子/边界）；p5_verified_6→感受三元论文_L1_论文大白话MD/论文链接逐篇大白话解读_16个来源_20261010#R11_审美处理／📖 详细大白话解读（原文问题/方法/结论/动画例子/边界）；p5_verified_7→感受三元论文_L1_论文大白话MD/论文链接逐篇大白话解读_16个来源_20261010#R13_关系主题测验／📖 详细大白话解读（原文问题/方法/结论/动画例子/边界）；p5_verified_8→感受三元论文_L1_论文大白话MD/论文链接逐篇大白话解读_16个来源_20261010#R15_增量效度／📖 详细大白话解读（原文问题/方法/结论/动画例子/边界）；p5_verified_9→感受三元论文_L1_论文大白话MD/论文链接逐篇大白话解读_16个来源_20261010#R16_正负混合／📖 详细大白话解读（原文问题/方法/结论/动画例子/边界）。
- Markdown refs: 。
- URLs: p1_verified_1→https://doi.org/10.3758/BF03200760；p1_verified_2→https://pmc.ncbi.nlm.nih.gov/articles/PMC3037488/；p1_verified_3→https://doi.org/10.1371/journal.pone.0178899；p1_verified_4→https://www.unige.ch/cisa/gew；p1_verified_5→https://doi.org/10.1073/pnas.1212562110；p2_verified_1→https://doi.org/10.1037/h0077714；p2_verified_2→https://pubmed.ncbi.nlm.nih.gov/12529060/；p2_verified_3→https://pmc.ncbi.nlm.nih.gov/articles/PMC3037488/；p2_verified_4→https://pubmed.ncbi.nlm.nih.gov/15755222/；p2_verified_5→https://doi.org/10.1080/02699930902928969；p2_verified_6→https://doi.org/10.1080/02699939308409189；p2_verified_7→https://www.unige.ch/cisa/gew；p2_verified_8→https://doi.org/10.1348/0007126042369811；p2_verified_9→https://doi.org/10.1093/scan/nsw154；p2_verified_10→https://pmc.ncbi.nlm.nih.gov/articles/PMC10607998/；p2_verified_11→https://doi.org/10.1073/pnas.1212562110；p2_verified_12→https://doi.org/10.1371/journal.pone.0178899；p5_verified_1→https://doi.org/10.3758/BF03200760；p5_verified_2→https://doi.org/10.1093/scan/nsw154；p5_verified_3→https://doi.org/10.1371/journal.pone.0178899；p5_verified_4→https://doi.org/10.1080/02699930302297；p5_verified_5→https://doi.org/10.1073/pnas.1212562110；p5_verified_6→https://doi.org/10.1348/0007126042369811；p5_verified_7→https://pmc.ncbi.nlm.nih.gov/articles/PMC10607998/；p5_verified_8→https://doi.org/10.1037/1040-3590.15.4.456；p5_verified_9→https://doi.org/10.1037/0033-2909.115.3.401。
- 原文工单引用（非归属裁决）: 674-300；group IDs: 。

### `AI问题解决Canvas/论文方向3_v2_十元映射模型_L1.canvas`
- blob `635d2609bdf29e2b38cedc3d9d6a5da4efa284e4`; 17节点/16边；types{text:12,file:5}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `root`、`map`、`tri`、`relation`、`social`、`r3`、`r4`、`file`、`r2_file`、`r2_gates`、`r2_position`、`r3_file`、`r3_keep`、`r3_kill`、`genealogy`、`genealogy_chain`、`redirect_tenyuan_modern`.
- V4 edges: `e1:root>map`、`e2:map>tri`、`e3:tri>relation`、`e4:map>social`、`e5:social>r3`、`e6:r3>r4`、`e7:r4>file`、`r2fileedge:social>r2_file`、`r2gateedge:r2_file>r2_gates`、`r2positionedge:r2_gates>r2_position`、`r3fileedge:r3>r3_file`、`r3keepedge:r3_file>r3_keep`、`r3killedge:r3_keep>r3_kill`、`genealogy_root:genealogy>root`、`genealogy_chain_edge:genealogy>genealogy_chain`、`redirect_tenyuan_modern_edge:root>redirect_tenyuan_modern`.
- File refs: file→AI问题解决Canvas/论文方向3_v2_十元映射模型_R1_本体重建.md；r2_file→AI问题解决Canvas/论文方向3_v2_十元映射模型_R2_社会comparison_family.md；r3_file→AI问题解决Canvas/论文方向3_v2_十元映射模型_R3_真实差异审计.md；genealogy→01-十元系统/00_十元理论来源链_用户口述冻结_20261007.md；redirect_tenyuan_modern→AI问题解决Canvas/十元现代理论定位研究_L1.canvas。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。

### `AI问题解决Canvas/论文知识主图_L1.canvas`
- blob `58ff4fa9e0bc456543f1ce62c7b21debfd97bfb5`; 10节点/9边；types{text:7,file:3}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `n_start`、`n_core`、`n_material`、`n_d1`、`n_d2`、`n_d3`、`f_read`、`f_list`、`n_next`、`f_00`.
- V4 edges: `e1:n_start>n_core`、`e2:n_material>n_core`、`e3:n_core>n_d1`、`e4:n_core>n_d2`、`e5:n_core>n_d3`、`e6:n_d1>f_read`、`e7:f_read>f_list`、`e8:n_d1>n_next`、`e9:n_next>f_00`.
- File refs: f_read→AI问题解决Canvas/文献阅读版导读_20条_STAGING.md；f_list→AI问题解决Canvas/引用清单_20条_勾选版_STAGING.md；f_00→AI问题解决Canvas/00_从这里开始看.md。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。

### `AI问题解决Canvas/论文问题系统_L1.canvas`
- blob `3fd0dc61172ff7fc7e363ecc6829628b770c2eec`; 14节点/17边；types{text:13,file:1}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `paper_root`、`rq1`、`rq2`、`rq3`、`p1_4`、`p5_8`、`p9_13`、`p14_17`、`p18_20`、`hourly`、`causal_chain`、`exp_video`、`method_compare`、`paper_index`.
- V4 edges: `pr_rq1:paper_root>rq1`、`pr_rq2:paper_root>rq2`、`pr_rq3:paper_root>rq3`、`pr_hourly:paper_root>hourly`、`hourly_idx:hourly>paper_index`、`rq1_p1:rq1>p1_4`、`rq1_p2:rq1>p5_8`、`rq2_p2:rq2>p5_8`、`rq2_p3:rq2>p9_13`、`rq3_p3:rq3>p9_13`、`rq3_p4:rq3>p14_17`、`rq3_p5:rq3>p18_20`、`pr_causal:paper_root>causal_chain`、`causal_exp:causal_chain>exp_video`、`rq3_exp:rq3>exp_video`、`exp_p9:exp_video>p9_13`、`exp_method:exp_video>method_compare`.
- File refs: paper_index→AI问题解决Canvas/论文问题系统索引.md。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: 674-118、674-119、674-120、674-121、674-122、674-123；group IDs: 。
<!-- CANVAS-V4-BATCH-A36-END -->

## Canvas V4 节点定位增量｜2026-12-09 R06-A37
<!-- CANVAS-V4-BATCH-A37-BEGIN -->
本批唯一未登记blob 13；当前尚缺 66；覆盖路径 13；失败 0。原Canvas只读；group不升格语义父子，边不升格理论关系，674仅原文引用。

### `二手书店的时间信封/00_总览/时间信封.canvas`
- blob `e964f7adfca7951dd7cea53e22d545670c5039f6`; 34节点/39边；types{text:34}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `root`、`rules`、`facts`、`characters`、`claire`、`lucas`、`marcel`、`grandma`、`relations`、`r1`、`r2`、`r3`、`r4`、`themes`、`t1`、`t2`、`t3`、`t4`、`t5`、`t6`、`gate`、`filmhead`、`film_dearyou`、`film_loveletter`、`film_lakehouse`、`film_compare`、`method`、`film1_vertical`、`film1_horizontal`、`film2_vertical`、`film2_horizontal`、`film3_vertical`、`film3_horizontal`、`transfer`.
- V4 edges: `256f2491-5aa6-4cd1-8dc7-888502fb1176:root>rules`、`87dcc4c1-e8e8-42d9-a76d-8d616816a3e7:rules>facts`、`bd04ecd7-bc68-43ea-bc99-70508208f756:root>characters`、`c8864c02-9da0-4127-a507-376a9ab93c27:root>relations`、`38676dd9-bb9d-4f10-b961-8a42eccb003b:characters>claire`、`5b5ed46c-5df8-4efb-ad44-cc88e8c6be37:characters>lucas`、`2d0fc661-31a9-4194-a037-9a0a0423154f:characters>marcel`、`34c0db31-a233-4ea0-b8cd-a7e707d2616e:characters>grandma`、`995b6dd7-b2ab-4052-a102-2355a87d16f6:relations>r1`、`a6ac1bbf-04d9-47a0-b0d6-16b085056c76:relations>r2`、`4347630e-74b4-4b5f-a3bd-6797aa11ca5e:relations>r3`、`f94dab13-4196-41d6-94ac-e8e67e3c040d:relations>r4`、`1d8ca25f-6aa6-4ff6-817d-83244db37e0d:characters>themes`、`bc0a8e75-9445-418e-bccb-fd5278374450:themes>t1`、`45493396-78fb-49aa-9ed4-7648e7c5fd08:themes>t2`、`a8b35b38-d226-4550-a9b3-4b2c5381f03e:themes>t3`、`95bbf2c5-1634-4137-8883-133d24270de0:themes>t4`、`51d5639c-5e51-4baf-af3e-4dd1f7397225:themes>t5`、`a190b35f-5516-4129-b502-a040494784bf:themes>t6`、`4d1e98a3-1184-40e1-8f72-8e89dd19e7c8:themes>gate`、`filmref313-1:themes>filmhead`、`filmref313-2:filmhead>film_dearyou`、`filmref313-3:filmhead>film_loveletter`、`filmref313-4:filmhead>film_lakehouse`、`filmref313-5:filmhead>film_compare`、`8f34dbd0-8f55-4621-bc96-e2797ef84aae:film_compare>method`、`9f2b44ec-cd27-4561-a41a-9b581b77f59f:film_dearyou>film1_vertical`、`c55035a7-da94-42c6-bd4b-bc36cc99aa63:film1_vertical>film1_horizontal`、`11c6007f-26d5-4a4a-a421-aa4aeecb7d6f:film_loveletter>film2_vertical`、`fb9a077c-dffe-41c1-a0ff-e29ba1b4cb8c:film2_vertical>film2_horizontal`、`d3ba7c29-b43b-4b09-b5db-1edd54ce1ae0:film_lakehouse>film3_vertical`、`8ab91ed9-5c26-4037-aa28-8fca7143bd28:film3_vertical>film3_horizontal`、`5d5b5e06-910a-43f2-99d7-ff78fc90dc07:method>transfer`、`d97463f9-108a-4bd0-8a59-37e3cb79e0e6:method>film1_vertical`、`275aef64-c25e-4297-82a1-911bddbf2ce8:method>film2_vertical`、`4c7c99ce-a44b-47a4-8469-000ff2cf93d8:method>film3_vertical`、`8a3e6fd5-781c-4f0e-b5a0-59f918ec8741:film1_horizontal>transfer`、`85d8b076-cb98-4a42-8607-e5b7c9d8c82d:film2_horizontal>transfer`、`c9383856-42ee-4848-9f4c-91c209e16aa1:film3_horizontal>transfer`.
- File refs: 。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: 674-313；group IDs: 。

### `黎黎隆项目/00_世界观发散树.canvas`
- blob `b11940d809fe76c3f9d90f0c403a8306a10f0d8d`; 77节点/122边；types{text:73,file:4}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `root`、`canon_lock`、`world_formula`、`old_direction_cut`、`visual`、`palette`、`color_logic`、`render_style`、`shape_grammar`、`materials`、`lighting`、`anti_visual`、`nature`、`species`、`fantasy_ecology`、`body_civ`、`tech`、`near_future`、`clothing`、`organs`、`interfaces`、`external_brain_work_window`、`history`、`era1`、`era2`、`era3`、`era4`、`return_breakpoint_civ`、`spaces`、`city`、`street_joint`、`street_threshold`、`street_service_strip`、`street_rest_docks`、`street_market_spine`、`street_counter_stack`、`street_weather_rig`、`street_delivery_window`、`space_rule`、`tavern_new`、`clinic_new`、`workshop_new`、`transit_new`、`frontier`、`institutions`、`culture`、`scene_priority`、`visual_test`、`characters_anchor`、`lili`、`tatin`、`tail`、`lili_route_authority`、`lili_tatin_return_lock`、`chimera_return_mimic`、`plot_reentry_transfer`、`visual_dual_rights`、`ai_structural_auditor`、`borrowed_motion_creature`、`noble_world_v01`、`noble_lineage`、`noble_ecology`、`noble_civic`、`noble_trade`、`noble_frontier`、`noble_relic`、`noble_character_anchor`、`noble_social`、`noble_costume`、`noble_costume_variations_a`、`noble_costume_variations_b`、`noble_source_guide`、`noble_img_01`、`noble_img_02`、`noble_img_03`、`noble_img_04`、`cyan_native_supply_grid`.
- V4 edges: `e_root_formula:root>world_formula`、`e_root_visual:root>visual`、`e_root_cut:root>old_direction_cut`、`e_root_canon:root>canon_lock`、`e_root_nature:root>nature`、`e_root_body:root>body_civ`、`e_root_history:root>history`、`e_root_spaces:root>spaces`、`e_root_frontier:root>frontier`、`e_root_chars:root>characters_anchor`、`e_visual_palette:visual>palette`、`e_visual_style:visual>render_style`、`e_visual_shape:visual>shape_grammar`、`e_visual_material:visual>materials`、`e_visual_light:visual>lighting`、`e_visual_anti:visual>anti_visual`、`e_palette_logic:palette>color_logic`、`e_nature_species:nature>species`、`e_nature_ecology:nature>fantasy_ecology`、`e_species_body:species>body_civ`、`e_ecology_tech:fantasy_ecology>tech`、`e_body_tech:body_civ>tech`、`e_tech_organs:tech>organs`、`e_tech_interfaces:tech>interfaces`、`e_tech_future:tech>near_future`、`e_future_clothing:near_future>clothing`、`e_interfaces_clothing:interfaces>clothing`、`e_organs_external_brain:organs>external_brain_work_window`、`e_shape_external_brain:shape_grammar>external_brain_work_window`、`e_external_brain_rest:external_brain_work_window>street_rest_docks`、`e_external_brain_test:external_brain_work_window>visual_test`、`e_history_1:history>era1`、`e_era1_2:era1>era2`、`e_era2_3:era2>era3`、`e_era3_4:era3>era4`、`e_era3_return_breakpoint:era3>return_breakpoint_civ`、`e_return_breakpoint_era4:return_breakpoint_civ>era4`、`e_return_breakpoint_interfaces:return_breakpoint_civ>interfaces`、`e_return_breakpoint_clinic:return_breakpoint_civ>clinic_new`、`e_return_breakpoint_transit:return_breakpoint_civ>transit_new`、`e_return_breakpoint_institutions:return_breakpoint_civ>institutions`、`e_era4_chars:era4>characters_anchor`、`e_spaces_city:spaces>city`、`e_city_street_joint:city>street_joint`、`e_species_street_joint:species>street_joint`、`e_street_joint_threshold:street_joint>street_threshold`、`e_threshold_service:street_threshold>street_service_strip`、`e_service_rest:street_service_strip>street_rest_docks`、`e_rest_market:street_rest_docks>street_market_spine`、`e_market_counter:street_market_spine>street_counter_stack`、`e_species_counter:species>street_counter_stack`、`e_market_weather:street_market_spine>street_weather_rig`、`e_counter_delivery:street_counter_stack>street_delivery_window`、`e_weather_delivery:street_weather_rig>street_delivery_window`、`e_delivery_rule:street_delivery_window>space_rule`、`e_rest_space_rule:street_rest_docks>space_rule`、`e_city_rule:city>space_rule`、`e_rule_tavern:space_rule>tavern_new`、`e_rule_clinic:space_rule>clinic_new`、`e_rule_workshop:space_rule>workshop_new`、`e_rule_transit:space_rule>transit_new`、`e_nearfuture_city:near_future>city`、`e_organs_clinic:organs>clinic_new`、`e_interfaces_workshop:interfaces>workshop_new`、`e_frontier_institutions:frontier>institutions`、`e_body_culture:body_civ>culture`、`e_spaces_priority:spaces>scene_priority`、`e_priority_test:scene_priority>visual_test`、`e_canon_lili:canon_lock>lili`、`e_canon_tatin:canon_lock>tatin`、`e_char_lili:characters_anchor>lili`、`e_char_tatin:characters_anchor>tatin`、`e_lili_tail:lili>tail`、`e_tail_route_authority:tail>lili_route_authority`、`e_frontier_route_authority:frontier>lili_route_authority`、`e_lili_route_return_lock:lili_route_authority>lili_tatin_return_lock`、`e_tatin_return_lock:tatin>lili_tatin_return_lock`、`e_frontier_return_lock:frontier>lili_tatin_return_lock`、`e_ecology_chimera_mimic:fantasy_ecology>chimera_return_mimic`、`e_route_chimera_mimic:lili_route_authority>chimera_return_mimic`、`e_return_chimera_mimic:lili_tatin_return_lock>chimera_return_mimic`、`e_frontier_chimera_mimic:frontier>chimera_return_mimic`、`e_route_plot:lili_route_authority>plot_reentry_transfer`、`e_lock_plot:lili_tatin_return_lock>plot_reentry_transfer`、`e_breakpoint_plot:return_breakpoint_civ>plot_reentry_transfer`、`e_plot_visual_dual:plot_reentry_transfer>visual_dual_rights`、`e_route_visual_dual:lili_route_authority>visual_dual_rights`、`e_return_visual_dual:lili_tatin_return_lock>visual_dual_rights`、`e_visual_dual_test:visual_dual_rights>visual_test`、`e_visual_test_auditor:visual_test>ai_structural_auditor`、`e_dual_auditor:visual_dual_rights>ai_structural_auditor`、`e_route_auditor:lili_route_authority>ai_structural_auditor`、`e_ecology_borrowed_motion:fantasy_ecology>borrowed_motion_creature`、`e_frontier_borrowed_motion:frontier>borrowed_motion_creature`、`e_borrowed_motion_auditor:borrowed_motion_creature>ai_structural_auditor`、`e_visual_chars:visual>characters_anchor`、`e_palette_city:palette>city`、`e_style_priority:render_style>scene_priority`、`e_noble_culture_noble_world_v01:culture>noble_world_v01`、`e_noble_nature_noble_ecology:nature>noble_ecology`、`e_noble_noble_world_v01_noble_lineage:noble_world_v01>noble_lineage`、`e_noble_noble_world_v01_noble_ecology:noble_world_v01>noble_ecology`、`e_noble_noble_world_v01_noble_civic:noble_world_v01>noble_civic`、`e_noble_noble_world_v01_noble_trade:noble_world_v01>noble_trade`、`e_noble_noble_world_v01_noble_frontier:noble_world_v01>noble_frontier`、`e_noble_noble_world_v01_noble_relic:noble_world_v01>noble_relic`、`e_noble_noble_world_v01_noble_character_anchor:noble_world_v01>noble_character_anchor`、`e_noble_noble_world_v01_noble_social:noble_world_v01>noble_social`、`e_noble_clothing_noble_costume:clothing>noble_costume`、`e_noble_noble_character_anchor_noble_costume:noble_character_anchor>noble_costume`、`e_noble_noble_costume_noble_costume_variations_a:noble_costume>noble_costume_variations_a`、`e_noble_noble_costume_noble_costume_variations_b:noble_costume>noble_costume_variations_b`、`e_noble_palette_noble_img_03:palette>noble_img_03`、`e_noble_noble_source_guide_noble_img_01:noble_source_guide>noble_img_01`、`e_noble_noble_source_guide_noble_img_02:noble_source_guide>noble_img_02`、`e_noble_noble_source_guide_noble_img_03:noble_source_guide>noble_img_03`、`e_noble_noble_source_guide_noble_img_04:noble_source_guide>noble_img_04`、`e_noble_noble_img_01_noble_character_anchor:noble_img_01>noble_character_anchor`、`e_ecology_cyan_native_supply:fantasy_ecology>cyan_native_supply_grid`、`e_body_civ_cyan_native_supply:body_civ>cyan_native_supply_grid`、`e_tech_cyan_native_supply:tech>cyan_native_supply_grid`、`e_cyan_native_supply_city:cyan_native_supply_grid>city`.
- File refs: noble_img_01→黎黎隆项目/assets/refs/贵族/NOB_01_贵族角色原稿.jpg；noble_img_02→黎黎隆项目/assets/refs/贵族/NOB_02_用户角色群像色彩参考.jpg；noble_img_03→黎黎隆项目/assets/refs/贵族/NOB_03_探索用限定色卡.svg；noble_img_04→黎黎隆项目/assets/refs/贵族/NOB_04_原稿在角色群像中的位置.jpg。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。

### `黎黎隆项目/01_世界观/03_NEW_CANDIDATES/头像色卡探索 与旧世界观融合/头像色卡探索 与旧世界观融合.before-fullbody-20260925.canvas`
- blob `b0ed2b7d86df654ccdc31aab44d1a81e13f17989`; 53节点/20边；types{file:50,text:3}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `ac00000000000001`、`ac00000000000002`、`ac00000000000003`、`ac00000000000004`、`ac00000000000005`、`ac00000000000006`、`ac00000000000007`、`ac00000000000008`、`ac0000000000000a`、`ac0000000000000b`、`ac0000000000000c`、`ac0000000000000d`、`ac00000000000011`、`ac00000000000012`、`ac00000000000013`、`ac00000000000014`、`ac00000000000015`、`ac00000000000016`、`ac00000000000017`、`ac00000000000018`、`ac00000000000019`、`ac00000000000020`、`ac00000000000021`、`ac00000000000022`、`ac00000000000023`、`ac00000000000024`、`ac00000000000025`、`ac00000000000026`、`ac00000000000027`、`ac00000000000028`、`ac00000000000029`、`ac0000000000002a`、`ac0000000000002b`、`ac0000000000002c`、`ac0000000000002d`、`ac0000000000002e`、`ac0000000000002f`、`ac00000000000030`、`ac00000000000031`、`ac00000000000032`、`ac00000000000033`、`ac00000000000034`、`ac00000000000035`、`ac00000000000036`、`ac00000000000037`、`ac0000000000003a`、`ac0000000000003b`、`ac0000000000003c`、`ac0000000000003d`、`ac0000000000003e`、`ac00000000000039`、`ac00000000000038`、`ac00000000000009`.
- V4 edges: `ad00000000000001:ac00000000000001>ac00000000000002`、`ad00000000000002:ac00000000000004>ac00000000000002`、`ad00000000000003:ac00000000000005>ac00000000000002`、`ad00000000000004:ac00000000000006>ac00000000000002`、`ad00000000000005:ac00000000000003>ac00000000000002`、`ad00000000000006:ac00000000000008>ac0000000000000d`、`ad00000000000007:ac00000000000007>ac0000000000000d`、`ad00000000000008:ac0000000000000b>ac00000000000001`、`ad00000000000009:ac0000000000000c>ac00000000000001`、`ad0000000000000a:ac00000000000026>ac00000000000037`、`ad0000000000000b:ac00000000000027>ac00000000000037`、`ad0000000000000c:ac00000000000037>ac00000000000002`、`ad0000000000000d:ac00000000000038>ac00000000000001`、`ad0000000000000e:ac00000000000001>ac00000000000039`、`ad0000000000000f:ac00000000000001>ac0000000000003a`、`ad00000000000010:ac00000000000001>ac0000000000003b`、`ad00000000000011:ac0000000000003c>ac0000000000003a`、`ad00000000000012:ac0000000000003c>ac0000000000003b`、`ad00000000000013:ac00000000000001>ac0000000000003d`、`ad00000000000014:ac0000000000003c>ac0000000000003e`.
- File refs: ac00000000000001→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/头像色卡探索 与旧世界观融合/00_头像色卡探索 与旧世界观融合.md；ac00000000000002→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/头像色卡探索 与旧世界观融合/01_世界观反补提案_屋檐居所潮线_v0.2.md；ac00000000000004→黎黎隆项目/01_世界观/黎黎隆_世界观总纲_v2.0.canvas；ac00000000000005→黎黎隆项目/01_世界观/黎黎隆_世界观发散树_R5_阅读版_v1.0.canvas；ac00000000000006→黎黎隆项目/00_总览/P00_项目统一色卡_v1.0.md；ac00000000000007→黎黎隆项目/03_角色/角色库/07_工具/黎黎隆_角色风格统一_持续发散.canvas；ac00000000000008→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/大头联想角色_十五款3x5_候选03.png；ac0000000000000a→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/大头联想角色_十五款候选02.png；ac0000000000000b→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/00_三十个小世界索引.md；ac0000000000000c→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/世界观与角色设定_五版发散合稿_v0.1.md；ac00000000000011→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H01_侧标巡路人_五版设定与个人小世界.md；ac00000000000012→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H02_压罩修补客_五版设定与个人小世界.md；ac00000000000013→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H03_雾面抄图员_五版设定与个人小世界.md；ac00000000000014→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H04_旧门看守人_五版设定与个人小世界.md；ac00000000000015→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H05_折层递送者_五版设定与个人小世界.md；ac00000000000016→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H06_接口复核员_五版设定与个人小世界.md；ac00000000000017→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H07_断接记录者_五版设定与个人小世界.md；ac00000000000018→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H08_静巷守候者_五版设定与个人小世界.md；ac00000000000019→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H09_返身位登记员_五版设定与个人小世界.md；ac00000000000020→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H10_活膜养护人_五版设定与个人小世界.md；ac00000000000021→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H11_裂隙边界测步者_五版设定与个人小世界.md；ac00000000000022→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H12_临时支撑搭手_五版设定与个人小世界.md；ac00000000000023→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H13_回声保管人_五版设定与个人小世界.md；ac00000000000024→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H14_高差量路者_五版设定与个人小世界.md；ac00000000000025→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H15_雾槽清理匠_五版设定与个人小世界.md；ac00000000000026→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/第二批_十五头像_3x5_候选01.png；ac00000000000027→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/第二批头像页_图像生成提示词与记录.md；ac00000000000028→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H16_雨檐分水人_五版设定与个人小世界.md；ac00000000000029→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H17_拼席邀客人_五版设定与个人小世界.md；ac0000000000002a→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H18_轮宿客_五版设定与个人小世界.md；ac0000000000002b→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H19_旧物议价客_五版设定与个人小世界.md；ac0000000000002c→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H20_空屋寄居者_五版设定与个人小世界.md；ac0000000000002d→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H21_静默邻居_五版设定与个人小世界.md；ac0000000000002e→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H22_脱壳季生者_五版设定与个人小世界.md；ac0000000000002f→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H23_无嗅味厨师_五版设定与个人小世界.md；ac00000000000030→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H24_种籽托管者_五版设定与个人小世界.md；ac00000000000031→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H25_灯影演者_五版设定与个人小世界.md；ac00000000000032→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H26_迁名旅者_五版设定与个人小世界.md；ac00000000000033→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H27_屋缝巢生_五版设定与个人小世界.md；ac00000000000034→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H28_拒租屋灵_五版设定与个人小世界.md；ac00000000000035→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H29_多身共鸣体_五版设定与个人小世界.md；ac00000000000036→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H30_退潮拾物者_五版设定与个人小世界.md；ac0000000000003a→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/头像色卡探索 与旧世界观融合/03_第三批十五角色图_2026-09-24/第三批_十五角色头像_城市机能日常_3x5_候选01.png；ac0000000000003b→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/头像色卡探索 与旧世界观融合/03_第三批十五角色图_2026-09-24/第三批_十五角色头像_边境生态遗迹_3x5_候选02.png；ac0000000000003c→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/头像色卡探索 与旧世界观融合/03_第三批十五角色图_2026-09-24/第三批十五角色图_生成记录.md；ac0000000000003d→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/头像色卡探索 与旧世界观融合/03_第三批十五角色图_2026-09-24/第三批30头像_图文角色与十元候选判定_v0.1.md；ac0000000000003e→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/头像色卡探索 与旧世界观融合/03_第三批十五角色图_2026-09-24/多色发型融合与跳染_3x5_参考候选01.png；ac00000000000039→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/头像色卡探索 与旧世界观融合/02_角色等级与十元一句话_图文审核.md；ac00000000000038→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/01_选择依据/角色层级筛选记录_用户选择.md；ac00000000000009→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/大头联想角色_八款候选01.png。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。

### `黎黎隆项目/01_世界观/03_NEW_CANDIDATES/头像色卡探索 与旧世界观融合/头像色卡探索 与旧世界观融合.canvas`
- blob `85884f83d90d5ba6af551b423c8d8e9edc3c669d`; 68节点/41边；types{file:63,text:5}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `ac00000000000001`、`ac00000000000002`、`ac00000000000003`、`ac00000000000004`、`ac00000000000005`、`ac00000000000006`、`ac00000000000007`、`ac00000000000008`、`ac00000000000009`、`ac0000000000000a`、`ac0000000000000b`、`ac0000000000000c`、`ac0000000000000d`、`ac00000000000011`、`ac00000000000012`、`ac00000000000013`、`ac00000000000014`、`ac00000000000015`、`ac00000000000016`、`ac00000000000017`、`ac00000000000018`、`ac00000000000019`、`ac00000000000020`、`ac00000000000021`、`ac00000000000022`、`ac00000000000023`、`ac00000000000024`、`ac00000000000025`、`ac00000000000026`、`ac00000000000027`、`ac00000000000028`、`ac00000000000029`、`ac0000000000002a`、`ac0000000000002b`、`ac0000000000002c`、`ac0000000000002d`、`ac0000000000002e`、`ac0000000000002f`、`ac00000000000030`、`ac00000000000031`、`ac00000000000032`、`ac00000000000033`、`ac00000000000034`、`ac00000000000035`、`ac00000000000036`、`ac00000000000037`、`ac0000000000003a`、`ac0000000000003b`、`ac0000000000003c`、`ac0000000000003d`、`ac0000000000003e`、`ac00000000000039`、`ac00000000000038`、`ac0000000000003f`、`ac00000000000040`、`ac00000000000041`、`ac00000000000042`、`ac00000000000043`、`ac00000000000044`、`ac00000000000045`、`ac00000000000046`、`ac00000000000047`、`ac00000000000048`、`ac00000000000049`、`ac0000000000004a`、`ac0000000000004b`、`ac0000000000004c`、`ac0000000000004d`.
- V4 edges: `ad00000000000001:ac00000000000001>ac00000000000002`、`ad00000000000002:ac00000000000004>ac00000000000002`、`ad00000000000003:ac00000000000005>ac00000000000002`、`ad00000000000004:ac00000000000006>ac00000000000002`、`ad00000000000005:ac00000000000003>ac00000000000002`、`ad00000000000006:ac00000000000008>ac0000000000000d`、`ad00000000000007:ac00000000000007>ac0000000000000d`、`ad00000000000008:ac0000000000000b>ac00000000000001`、`ad00000000000009:ac0000000000000c>ac00000000000001`、`ad0000000000000a:ac00000000000026>ac00000000000037`、`ad0000000000000b:ac00000000000027>ac00000000000037`、`ad0000000000000c:ac00000000000037>ac00000000000002`、`ad0000000000000d:ac00000000000038>ac00000000000001`、`ad0000000000000e:ac00000000000001>ac00000000000039`、`ad0000000000000f:ac00000000000001>ac0000000000003a`、`ad00000000000010:ac00000000000001>ac0000000000003b`、`ad00000000000011:ac0000000000003c>ac0000000000003a`、`ad00000000000012:ac0000000000003c>ac0000000000003b`、`ad00000000000013:ac00000000000001>ac0000000000003d`、`ad00000000000014:ac0000000000003c>ac0000000000003e`、`ad00000000000015:ac0000000000003a>ac0000000000003f`、`ad00000000000016:ac0000000000003b>ac00000000000040`、`ad00000000000017:ac00000000000041>ac0000000000003f`、`ad00000000000018:ac00000000000041>ac00000000000040`、`ad00000000000019:ac0000000000003c>ac0000000000003f`、`ad0000000000001a:ac0000000000003c>ac00000000000040`、`ad0000000000001b:ac00000000000001>ac00000000000044`、`ad0000000000001c:ac00000000000042>ac00000000000043`、`ad0000000000001d:ac00000000000041>ac00000000000043`、`ad0000000000001e:ac00000000000044>ac00000000000042`、`ad0000000000001f:ac00000000000044>ac00000000000043`、`ad00000000000020:ac00000000000042>ac00000000000045`、`ad00000000000021:ac00000000000041>ac00000000000045`、`ad00000000000022:ac0000000000003c>ac00000000000045`、`ad00000000000023:ac00000000000046>ac00000000000047`、`ad00000000000024:ac00000000000041>ac00000000000047`、`ad00000000000025:ac00000000000001>ac00000000000047`、`ad00000000000026:ac00000000000048>ac00000000000049`、`ad00000000000027:ac00000000000048>ac0000000000004a`、`ad00000000000028:ac0000000000004b>ac0000000000004c`、`ad00000000000029:ac0000000000004b>ac0000000000004d`.
- File refs: ac00000000000001→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/头像色卡探索 与旧世界观融合/00_头像色卡探索 与旧世界观融合.md；ac00000000000002→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/头像色卡探索 与旧世界观融合/01_世界观反补提案_屋檐居所潮线_v0.2.md；ac00000000000004→黎黎隆项目/01_世界观/黎黎隆_世界观总纲_v2.0.canvas；ac00000000000005→黎黎隆项目/01_世界观/黎黎隆_世界观发散树_R5_阅读版_v1.0.canvas；ac00000000000006→黎黎隆项目/00_总览/P00_项目统一色卡_v1.0.md；ac00000000000007→黎黎隆项目/03_角色/角色库/07_工具/黎黎隆_角色风格统一_持续发散.canvas；ac00000000000008→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/大头联想角色_十五款3x5_候选03.png；ac00000000000009→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/大头联想角色_八款候选01.png；ac0000000000000a→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/大头联想角色_十五款候选02.png；ac0000000000000b→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/00_三十个小世界索引.md；ac0000000000000c→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/世界观与角色设定_五版发散合稿_v0.1.md；ac00000000000011→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H01_侧标巡路人_五版设定与个人小世界.md；ac00000000000012→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H02_压罩修补客_五版设定与个人小世界.md；ac00000000000013→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H03_雾面抄图员_五版设定与个人小世界.md；ac00000000000014→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H04_旧门看守人_五版设定与个人小世界.md；ac00000000000015→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H05_折层递送者_五版设定与个人小世界.md；ac00000000000016→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H06_接口复核员_五版设定与个人小世界.md；ac00000000000017→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H07_断接记录者_五版设定与个人小世界.md；ac00000000000018→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H08_静巷守候者_五版设定与个人小世界.md；ac00000000000019→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H09_返身位登记员_五版设定与个人小世界.md；ac00000000000020→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H10_活膜养护人_五版设定与个人小世界.md；ac00000000000021→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H11_裂隙边界测步者_五版设定与个人小世界.md；ac00000000000022→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H12_临时支撑搭手_五版设定与个人小世界.md；ac00000000000023→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H13_回声保管人_五版设定与个人小世界.md；ac00000000000024→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H14_高差量路者_五版设定与个人小世界.md；ac00000000000025→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H15_雾槽清理匠_五版设定与个人小世界.md；ac00000000000026→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/第二批_十五头像_3x5_候选01.png；ac00000000000027→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/第二批头像页_图像生成提示词与记录.md；ac00000000000028→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H16_雨檐分水人_五版设定与个人小世界.md；ac00000000000029→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H17_拼席邀客人_五版设定与个人小世界.md；ac0000000000002a→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H18_轮宿客_五版设定与个人小世界.md；ac0000000000002b→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H19_旧物议价客_五版设定与个人小世界.md；ac0000000000002c→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H20_空屋寄居者_五版设定与个人小世界.md；ac0000000000002d→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H21_静默邻居_五版设定与个人小世界.md；ac0000000000002e→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H22_脱壳季生者_五版设定与个人小世界.md；ac0000000000002f→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H23_无嗅味厨师_五版设定与个人小世界.md；ac00000000000030→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H24_种籽托管者_五版设定与个人小世界.md；ac00000000000031→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H25_灯影演者_五版设定与个人小世界.md；ac00000000000032→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H26_迁名旅者_五版设定与个人小世界.md；ac00000000000033→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H27_屋缝巢生_五版设定与个人小世界.md；ac00000000000034→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H28_拒租屋灵_五版设定与个人小世界.md；ac00000000000035→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H29_多身共鸣体_五版设定与个人小世界.md；ac00000000000036→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H30_退潮拾物者_五版设定与个人小世界.md；ac0000000000003a→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/头像色卡探索 与旧世界观融合/03_第三批十五角色图_2026-09-24/第三批_十五角色头像_城市机能日常_3x5_候选01.png；ac0000000000003b→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/头像色卡探索 与旧世界观融合/03_第三批十五角色图_2026-09-24/第三批_十五角色头像_边境生态遗迹_3x5_候选02.png；ac0000000000003c→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/头像色卡探索 与旧世界观融合/03_第三批十五角色图_2026-09-24/第三批十五角色图_生成记录.md；ac0000000000003d→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/头像色卡探索 与旧世界观融合/03_第三批十五角色图_2026-09-24/第三批30头像_图文角色与十元候选判定_v0.1.md；ac0000000000003e→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/头像色卡探索 与旧世界观融合/03_第三批十五角色图_2026-09-24/多色发型融合与跳染_3x5_参考候选01.png；ac00000000000039→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/头像色卡探索 与旧世界观融合/02_角色等级与十元一句话_图文审核.md；ac00000000000038→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/01_选择依据/角色层级筛选记录_用户选择.md；ac0000000000003f→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/头像色卡探索 与旧世界观融合/04_远景色块小人_2026-09-25/第三批15角色_城市机能日常_头像接全身_单排候选01.png；ac00000000000040→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/头像色卡探索 与旧世界观融合/04_远景色块小人_2026-09-25/第三批15角色_边境生态遗迹_头像接全身_单排候选01.png；ac00000000000041→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/头像色卡探索 与旧世界观融合/04_远景色块小人_2026-09-25/头像接全身_用户选定比例参考_2026-09-25.png；ac00000000000042→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/头像色卡探索 与旧世界观融合/05_竖版头像转全身_2026-09-25/用户补充_十五角色头像_身份源候选01.png；ac00000000000043→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/头像色卡探索 与旧世界观融合/05_竖版头像转全身_2026-09-25/十五角色头像转全身_竖版3x5_色块候选01.png；ac00000000000044→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/头像色卡探索 与旧世界观融合/05_竖版头像转全身_2026-09-25/竖版3x5头像转全身_候选记录.md；ac00000000000045→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/头像色卡探索 与旧世界观融合/05_半身色块试稿_2026-09-25/十五角色_半身色块稿_H01-H15_候选01_5x3.png；ac00000000000046→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/头像色卡探索 与旧世界观融合/06_单角色竖版全身色块_2026-09-25/角色头像_枝状发饰多色发_身份源.png；ac00000000000047→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/头像色卡探索 与旧世界观融合/06_单角色竖版全身色块_2026-09-25/单角色_枝状发饰多色发_竖版全身_候选01.png；ac00000000000049→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/头像色卡探索 与旧世界观融合/07_HEAD-COLOR-30_候选_2026-10-05/HEAD-COLOR-30_头像总览_HEAD-001-015_NEGATIVE-SAMPLE.png；ac0000000000004a→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/头像色卡探索 与旧世界观融合/07_HEAD-COLOR-30_候选_2026-10-05/HEAD-COLOR-30_头像总览_HEAD-016-030_NEGATIVE-SAMPLE.png；ac0000000000004c→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/头像色卡探索 与旧世界观融合/08_HEAD-COLOR-30_RERUN-01_2026-10-05/board_A_HEAD-001-015_RERUN-CANDIDATE.png；ac0000000000004d→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/头像色卡探索 与旧世界观融合/08_HEAD-COLOR-30_RERUN-01_2026-10-05/board_B_HEAD-016-030_RERUN-CANDIDATE.png。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: 674-124、674-149；group IDs: 。

### `黎黎隆项目/01_世界观/03_NEW_CANDIDATES/头像角色小世界观_独立探索_2026-09-24/旧版头像角色小世界观_动态向量探索_H01-H30_历史.canvas`
- blob `238da3c8bda1ce45c38c2957f0de374ce5f72ccf`; 52节点/37边；types{group:5,file:40,text:7}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `a100000000000001`、`c200000000000001`、`a100000000000002`、`e300000000000001`、`c200000000000002`、`a100000000000003`、`a100000000000004`、`a100000000000005`、`a100000000000011`、`a100000000000012`、`a100000000000016`、`a100000000000017`、`a100000000000021`、`a100000000000022`、`a100000000000014`、`a100000000000015`、`a100000000000013`、`a100000000000031`、`a100000000000032`、`a100000000000033`、`a100000000000034`、`c200000000000011`、`c200000000000012`、`c200000000000016`、`c200000000000003`、`c200000000000013`、`c200000000000017`、`c200000000000018`、`c200000000000021`、`e300000000000002`、`e300000000000003`、`a100000000000035`、`c200000000000019`、`a100000000000036`、`c200000000000015`、`c200000000000014`、`c200000000000031`、`c200000000000032`、`c200000000000022`、`c200000000000033`、`c200000000000004`、`c200000000000005`、`c200000000000020`、`a100000000000024`、`a100000000000023`、`c200000000000024`、`c200000000000025`、`a100000000000018`、`c200000000000023`、`a100000000000019`、`a100000000000025`、`a100000000000020`.
- V4 edges: `b100000000000001:a100000000000031>a100000000000032`、`b100000000000002:a100000000000032>a100000000000033`、`b100000000000003:a100000000000033>a100000000000034`、`b100000000000004:a100000000000034>a100000000000035`、`b100000000000005:a100000000000035>a100000000000036`、`b100000000000011:a100000000000011>a100000000000032`、`b100000000000012:a100000000000012>a100000000000032`、`b100000000000013:a100000000000013>a100000000000032`、`b100000000000014:a100000000000014>a100000000000032`、`b100000000000015:a100000000000015>a100000000000032`、`b100000000000016:a100000000000016>a100000000000032`、`b100000000000017:a100000000000017>a100000000000032`、`b100000000000018:a100000000000018>a100000000000032`、`b100000000000019:a100000000000019>a100000000000032`、`b100000000000020:a100000000000020>a100000000000032`、`b100000000000021:a100000000000021>a100000000000032`、`b100000000000022:a100000000000022>a100000000000032`、`b100000000000023:a100000000000023>a100000000000032`、`b100000000000024:a100000000000024>a100000000000032`、`b100000000000025:a100000000000025>a100000000000032`、`d200000000000001:c200000000000011>c200000000000031`、`d200000000000002:c200000000000012>c200000000000031`、`d200000000000003:c200000000000013>c200000000000031`、`d200000000000004:c200000000000014>c200000000000031`、`d200000000000005:c200000000000015>c200000000000031`、`d200000000000006:c200000000000016>c200000000000031`、`d200000000000007:c200000000000017>c200000000000031`、`d200000000000008:c200000000000018>c200000000000031`、`d200000000000009:c200000000000019>c200000000000031`、`d200000000000010:c200000000000020>c200000000000031`、`d200000000000011:c200000000000021>c200000000000031`、`d200000000000012:c200000000000022>c200000000000031`、`d200000000000013:c200000000000023>c200000000000031`、`d200000000000014:c200000000000024>c200000000000031`、`d200000000000015:c200000000000025>c200000000000031`、`d200000000000016:c200000000000031>c200000000000032`、`f300000000000001:e300000000000002>e300000000000003`.
- File refs: a100000000000003→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/大头联想角色_十五款3x5_候选03.png；a100000000000004→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/00_三十个小世界索引.md；a100000000000005→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/README_探索方向与署名.md；a100000000000011→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H01_侧标巡路人_五版设定与个人小世界.md；a100000000000012→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H02_压罩修补客_五版设定与个人小世界.md；a100000000000016→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H06_接口复核员_五版设定与个人小世界.md；a100000000000017→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H07_断接记录者_五版设定与个人小世界.md；a100000000000021→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H11_裂隙边界测步者_五版设定与个人小世界.md；a100000000000022→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H12_临时支撑搭手_五版设定与个人小世界.md；a100000000000014→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H04_旧门看守人_五版设定与个人小世界.md；a100000000000015→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H05_折层递送者_五版设定与个人小世界.md；a100000000000013→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H03_雾面抄图员_五版设定与个人小世界.md；c200000000000011→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H16_雨檐分水人_五版设定与个人小世界.md；c200000000000012→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H17_拼席邀客人_五版设定与个人小世界.md；c200000000000016→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H21_静默邻居_五版设定与个人小世界.md；c200000000000003→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/第二批_十五头像_3x5_候选01.png；c200000000000013→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H18_轮宿客_五版设定与个人小世界.md；c200000000000017→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H22_脱壳季生者_五版设定与个人小世界.md；c200000000000018→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H23_无嗅味厨师_五版设定与个人小世界.md；c200000000000021→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H26_迁名旅者_五版设定与个人小世界.md；e300000000000002→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/01_选择依据/三轮选择裁切_2026-09-24/三轮已选人物_裁切总览.png；e300000000000003→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/01_选择依据/三轮选择裁切_2026-09-24/三轮挑选排序与裁切目录.md；c200000000000019→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H24_种籽托管者_五版设定与个人小世界.md；a100000000000036→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/00_三十个小世界索引.md；c200000000000015→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H20_空屋寄居者_五版设定与个人小世界.md；c200000000000014→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H19_旧物议价客_五版设定与个人小世界.md；c200000000000022→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H27_屋缝巢生_五版设定与个人小世界.md；c200000000000033→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/01_选择依据/角色层级筛选记录_用户选择.md；c200000000000004→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/00_三十个小世界索引.md；c200000000000005→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/第二批头像页_图像生成提示词与记录.md；c200000000000020→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H25_灯影演者_五版设定与个人小世界.md；a100000000000024→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H14_高差量路者_五版设定与个人小世界.md；a100000000000023→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H13_回声保管人_五版设定与个人小世界.md；c200000000000024→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H29_多身共鸣体_五版设定与个人小世界.md；c200000000000025→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H30_退潮拾物者_五版设定与个人小世界.md；a100000000000018→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H08_静巷守候者_五版设定与个人小世界.md；c200000000000023→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H28_拒租屋灵_五版设定与个人小世界.md；a100000000000019→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H09_返身位登记员_五版设定与个人小世界.md；a100000000000025→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H15_雾槽清理匠_五版设定与个人小世界.md；a100000000000020→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/H10_活膜养护人_五版设定与个人小世界.md。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: a100000000000001、c200000000000001、a100000000000002、e300000000000001、c200000000000002。

### `黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/三轮入选头像_独立世界发散.canvas`
- blob `1f1a7f4d210d02de6be5953a5aa8f1a1a9736975`; 64节点/16边；types{group:8,file:53,text:3}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `f600000000000010`、`c800000000000001`、`a100000000000002`、`a100000000000001`、`a100000000000004`、`a100000000000003`、`f100000000000001`、`f100000000000002`、`f100000000000003`、`f100000000000004`、`f100000000000005`、`f200000000000003`、`f100000000000006`、`f100000000000007`、`f100000000000008`、`f200000000000001`、`f200000000000006`、`f300000000000001`、`f200000000000005`、`f600000000000011`、`f600000000000012`、`f700000000000001`、`f200000000000002`、`f300000000000002`、`f300000000000003`、`f300000000000004`、`f300000000000005`、`f400000000000001`、`f400000000000002`、`f400000000000003`、`b400000000000003`、`f200000000000004`、`f200000000000008`、`f200000000000009`、`f200000000000007`、`f500000000000001`、`f500000000000002`、`c800000000000002`、`c800000000000003`、`9b0e220f1ea04901`、`9b0e220f2ea00001`、`9b0e220f2ea00002`、`9b0e220f2ea00003`、`9b0e220f1ea04902`、`9b0e220f1ea04903`、`9b0e220f1ea04904`、`9b0e220f2ea00005`、`9b0e220f2eb011`、`9b0e220f2eb021`、`9b0e220f2eb031`、`9b0e220f2eb041`、`9b0e220f2eb051`、`9b0e220f2eb061`、`9b0e220f2eb071`、`9b0e220f2eb081`、`9b0e220f2eb091`、`9b0e220f2eb101`、`9b0e220f2eb111`、`9b0e220f2eb121`、`9b0e220f2eb131`、`9b0e220f2eb141`、`9b0e220f2eb151`、`9b0e220f2ea00007`、`9b0e220f2ea00008`.
- V4 edges: `e100000000000001:f400000000000001>f400000000000002`、`e100000000000002:f400000000000002>f400000000000003`、`e500000000000001:f400000000000001>f500000000000001`、`e500000000000002:f500000000000001>f500000000000002`、`e600000000000001:f400000000000001>f600000000000011`、`e600000000000002:f600000000000011>f600000000000012`、`e700000000000001:f100000000000004>f700000000000001`、`e800000000000001:f400000000000002>c800000000000002`、`e800000000000002:c800000000000003>f400000000000003`、`9b0e220f1ea04905:f200000000000001>9b0e220f1ea04902`、`9b0e220f1ea04906:9b0e220f1ea04902>9b0e220f1ea04903`、`9b0e220f1ea04907:9b0e220f1ea04902>9b0e220f1ea04904`、`9b0e220f2ea00004:f500000000000002>9b0e220f2ea00003`、`9b0e220f2ea00006:9b0e220f2ea00003>9b0e220f2ea00005`、`9b0e220f2ea00009:9b0e220f2ea00005>9b0e220f2ea00007`、`9b0e220f2ea00010:9b0e220f2ea00007>9b0e220f2ea00008`.
- File refs: f100000000000001→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/02_人物卡/三轮入选角色/S01_芽冠围巾人_五版与个人小世界.md；f100000000000002→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/02_人物卡/三轮入选角色/S02_赤青长发者_五版与个人小世界.md；f100000000000003→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/02_人物卡/三轮入选角色/S03_侧面青目者_五版与个人小世界.md；f100000000000004→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/02_人物卡/三轮入选角色/S04_青环耳饰者_五版与个人小世界.md；f100000000000005→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/02_人物卡/三轮入选角色/S05_浅发半遮面者_五版与个人小世界.md；f200000000000003→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/02_人物卡/三轮入选角色/S11_青角红发者_五版与个人小世界.md；f100000000000006→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/02_人物卡/三轮入选角色/S06_红发垂饰者_五版与个人小世界.md；f100000000000007→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/02_人物卡/三轮入选角色/S07_雨帽行路人_五版与个人小世界.md；f100000000000008→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/02_人物卡/三轮入选角色/S08_窗格刘海人_五版与个人小世界.md；f200000000000001→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/02_人物卡/三轮入选角色/S09_赤罩主角_五版与个人小世界.md；f200000000000006→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/02_人物卡/三轮入选角色/S14_群像中间遮面客_五版与个人小世界.md；f300000000000001→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/02_人物卡/三轮入选角色/S01_芽冠围巾人_五版与个人小世界.md；f200000000000005→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/02_人物卡/三轮入选角色/S13_群像左侧帽客_五版与个人小世界.md；f600000000000011→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/02_人物卡/三轮入选19人_竖版4x4全身_候选01.png；f600000000000012→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/02_人物卡/三轮入选19人_全身4x4_生成提示词与检视.md；f700000000000001→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/02_人物卡/三轮入选角色/S04_青环耳饰者_全身色块_候选01.png；f200000000000002→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/02_人物卡/三轮入选角色/S10_青镜主教_五版与个人小世界.md；f300000000000002→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/02_人物卡/三轮入选角色/S04_青环耳饰者_五版与个人小世界.md；f300000000000003→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/02_人物卡/三轮入选角色/S11_青角红发者_五版与个人小世界.md；f300000000000004→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/02_人物卡/三轮入选角色/S18_浅青紫侧发者_五版与个人小世界.md；f300000000000005→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/02_人物卡/三轮入选角色/S19_额心青点者_五版与个人小世界.md；f400000000000001→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/00_三轮入选头像_索引与上推.md；f400000000000002→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/01_新世界观五版发散与当前候选.md；f400000000000003→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/02_异证回环_新世界动态链与组织层级.md；f200000000000004→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/02_人物卡/三轮入选角色/S12_红罩关键人物_五版与个人小世界.md；f200000000000008→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/02_人物卡/三轮入选角色/S16_呼吸器管客_五版与个人小世界.md；f200000000000009→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/02_人物卡/三轮入选角色/S17_十字冠面具者_五版与个人小世界.md；f200000000000007→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/02_人物卡/三轮入选角色/S15_群像右侧浅发者_五版与个人小世界.md；f500000000000001→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/02_人物卡/03_19位外貌因果与主十元候选.md；f500000000000002→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/04_第二批头像/00_第二批工作区说明.md；c800000000000002→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/新世界地图_第一片共证区域_候选01.png；c800000000000003→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/03_世界观推导/新世界地图_候选01_图例与生成记录.md；9b0e220f2ea00003→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/04_第二批头像/第二批头像_15人大头候选_色卡页01.jpg；9b0e220f1ea04903→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/02_人物卡/三轮入选角色/assets/S09/S09_黑魔法师动态中景_探索01_兜帽旧稿.png；9b0e220f1ea04904→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/02_人物卡/三轮入选角色/assets/S09/S09_黑魔法师动态中景_探索02_无兜帽_杖刃合一.png；9b0e220f2ea00005→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/04_第二批头像/01_第二批15人切图索引_三代理整理.md；9b0e220f2eb011→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/04_第二批头像/01_切图/第二批_B01.png；9b0e220f2eb021→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/04_第二批头像/01_切图/第二批_B02.png；9b0e220f2eb031→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/04_第二批头像/01_切图/第二批_B03.png；9b0e220f2eb041→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/04_第二批头像/01_切图/第二批_B04.png；9b0e220f2eb051→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/04_第二批头像/01_切图/第二批_B05.png；9b0e220f2eb061→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/04_第二批头像/01_切图/第二批_B06.png；9b0e220f2eb071→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/04_第二批头像/01_切图/第二批_B07.png；9b0e220f2eb081→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/04_第二批头像/01_切图/第二批_B08.png；9b0e220f2eb091→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/04_第二批头像/01_切图/第二批_B09.png；9b0e220f2eb101→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/04_第二批头像/01_切图/第二批_B10.png；9b0e220f2eb111→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/04_第二批头像/01_切图/第二批_B11.png；9b0e220f2eb121→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/04_第二批头像/01_切图/第二批_B12.png；9b0e220f2eb131→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/04_第二批头像/01_切图/第二批_B13.png；9b0e220f2eb141→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/04_第二批头像/01_切图/第二批_B14.png；9b0e220f2eb151→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/04_第二批头像/01_切图/第二批_B15.png；9b0e220f2ea00007→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/04_第二批头像/02_五色归类_第二批15人.md；9b0e220f2ea00008→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/独立头像世界观探索_2026-10-01/三代理交互协议_v1.0.md。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: f600000000000010、c800000000000001、a100000000000002、a100000000000001、a100000000000004、a100000000000003、9b0e220f1ea04901、9b0e220f2ea00001。

### `黎黎隆项目/01_世界观/03_NEW_CANDIDATES/黎黎隆地图探索_2026-09-25/黎黎隆地图探索.canvas`
- blob `7c31ab04abf115e07183b459a52b260de9a48fdd`; 4节点/3边；types{file:4}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `e8250e9000000001`、`e8250e9000000004`、`e8250e9000000003`、`e8250e9000000002`.
- V4 edges: `e8250e9000000011:e8250e9000000001>e8250e9000000002`、`e8250e9000000012:e8250e9000000003>e8250e9000000001`、`e8250e9000000013:e8250e9000000004>e8250e9000000001`.
- File refs: e8250e9000000001→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/黎黎隆地图探索_2026-09-25/黎黎隆区域地图_候选01.png；e8250e9000000004→黎黎隆项目/01_世界观/黎黎隆_世界观发散树_R5_阅读版_v1.0.canvas；e8250e9000000003→黎黎隆项目/01_世界观/黎黎隆_世界观总纲_v2.0.canvas；e8250e9000000002→黎黎隆项目/01_世界观/03_NEW_CANDIDATES/黎黎隆地图探索_2026-09-25/黎黎隆区域地图_图例与设定边界.md。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。

### `黎黎隆项目/01_世界观/黎黎隆_世界观事件库_R4_全量_v1.0.canvas`
- blob `8a1bcc8b1db868af71cf90c375330180053a4b03`; 160节点/5边；types{group:10,text:150}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `G_R3`、`G_R2`、`G_R4_SUM`、`G_B1`、`G_B2`、`G_B3`、`G_B4`、`G_B5`、`G_B6`、`G_OVERVIEW`、`b2_e02_clean`、`b2_e03_clean`、`b2_e04_clean`、`b2_e05_clean`、`B2_HEAD`、`b2_e15_clean`、`b2_e16_clean`、`b2_e17_clean`、`b2_e18_clean`、`b1_e13_clean`、`b2_e01_clean`、`b1_e14_clean`、`b1_e19_clean`、`b1_e20_clean`、`b2_e10_clean`、`b2_e11_clean`、`b2_e12_clean`、`b2_e13_clean`、`b2_e14_clean`、`b1_e03_clean`、`b1_e07_clean`、`b1_e08_clean`、`b1_e09_clean`、`b1_e15_clean`、`b1_e16_clean`、`b1_e17_clean`、`b1_e18_clean`、`b1_e04_clean`、`b1_e05_clean`、`world_lock_clean`、`b1_e02_clean`、`b1_e11_clean`、`b1_e12_clean`、`B1_HEAD`、`b1_e01_clean`、`b1_e10_clean`、`b1_e06_clean`、`b6_e13_clean`、`b6_e17_clean`、`b6_e18_clean`、`b6_e19_clean`、`b6_e20_clean`、`card_rule_clean`、`rules_clean`、`legend_clean`、`workflow_clean`、`root_clean`、`b6_e03_clean`、`b6_e04_clean`、`b6_e05_clean`、`b6_e06_clean`、`b6_e07_clean`、`b6_e08_clean`、`b6_e09_clean`、`b6_e14_clean`、`b6_e15_clean`、`b6_e16_clean`、`b6_e10_clean`、`R3_HEAD_CLEAN`、`r3a_clean`、`r3b_clean`、`r3c_clean`、`r3d_clean`、`r3e_clean`、`r3f_clean`、`R2_HEAD_CLEAN`、`c2_clean`、`c3_clean`、`c5_clean`、`c6_clean`、`R4_SUMMARY_CLEAN`、`R4_CORE12_CLEAN`、`R4_GATE_CLEAN`、`GATE_CLEAN`、`c1_clean`、`c4_clean`、`b4_e07_clean`、`b4_e17_clean`、`b4_e18_clean`、`b4_e19_clean`、`b4_e20_clean`、`b4_e08_clean`、`b4_e09_clean`、`b4_e10_clean`、`b4_e05_clean`、`b4_e06_clean`、`b4_e03_clean`、`b4_e04_clean`、`b4_e13_clean`、`b4_e14_clean`、`b4_e15_clean`、`b4_e16_clean`、`B4_HEAD`、`b3_e15_clean`、`b3_e17_clean`、`b3_e18_clean`、`b3_e19_clean`、`b3_e20_clean`、`b3_e05_clean`、`b4_e01_clean`、`b4_e02_clean`、`b4_e11_clean`、`b4_e12_clean`、`b3_e14_clean`、`b3_e04_clean`、`b3_e06_clean`、`b3_e07_clean`、`b3_e08_clean`、`b3_e09_clean`、`b3_e10_clean`、`b3_e16_clean`、`B3_HEAD`、`b3_e13_clean`、`b3_e03_clean`、`b3_e01_clean`、`b3_e02_clean`、`b3_e11_clean`、`b3_e12_clean`、`b5_e17_clean`、`b5_e18_clean`、`b5_e19_clean`、`b5_e20_clean`、`B6_HEAD`、`b6_e01_clean`、`b6_e02_clean`、`b6_e11_clean`、`b6_e12_clean`、`b5_e13_clean`、`b5_e14_clean`、`b5_e15_clean`、`b5_e16_clean`、`b5_e03_clean`、`b5_e04_clean`、`b5_e06_clean`、`b5_e07_clean`、`b5_e08_clean`、`b5_e09_clean`、`b5_e10_clean`、`b2_e06_clean`、`b2_e07_clean`、`b5_e05_clean`、`b2_e19_clean`、`b2_e20_clean`、`b2_e08_clean`、`b2_e09_clean`、`B5_HEAD`、`b5_e01_clean`、`b5_e02_clean`、`b5_e11_clean`、`b5_e12_clean`.
- V4 edges: `E_OV_B1:root_clean>B1_HEAD`、`E_OV_B2:root_clean>B2_HEAD`、`E_OV_B3:root_clean>B3_HEAD`、`E_R2_R3:R2_HEAD_CLEAN>R3_HEAD_CLEAN`、`E_R3_R4:R3_HEAD_CLEAN>R4_SUMMARY_CLEAN`.
- File refs: 。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: G_R3、G_R2、G_R4_SUM、G_B1、G_B2、G_B3、G_B4、G_B5、G_B6、G_OVERVIEW。

### `黎黎隆项目/01_世界观/黎黎隆_世界观事件库_R4_阅读版_v1.0.canvas`
- blob `dc5a327f609f9ab4e3ebdfceb204602e30a83696`; 29节点/0边；types{text:23,group:6}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `top`、`lock`、`g1`、`h1`、`l1`、`r1`、`g2`、`h2`、`l2`、`r2`、`g3`、`h3`、`l3`、`r3`、`g4`、`h4`、`l4`、`r4`、`g5`、`h5`、`l5`、`r5`、`g6`、`h6`、`l6`、`r6`、`sum`、`gate`、`next`.
- V4 edges: ``.
- File refs: 。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: g1、g2、g3、g4、g5、g6。

### `黎黎隆项目/01_世界观/黎黎隆_世界观发散树_R5_全量_v1.0.canvas`
- blob `33a2fd7d30238d01ec6bc35c48ffb295a5df4d25`; 58节点/43边；types{text:56,group:2}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `ROOT`、`RULES`、`P1`、`P2`、`P3`、`A1`、`A2`、`A3`、`B1`、`B2`、`C1`、`C2`、`C3`、`A1_V1`、`A1_V2`、`A1_V3`、`A1_COLLAPSED`、`A2_V1`、`A2_V2`、`A2_V3`、`A2_COLLAPSED`、`A3_V1`、`A3_V2`、`A3_V3`、`A3_COLLAPSED`、`B1_V1`、`B1_V2`、`B1_V3`、`B1_COLLAPSED`、`B2_V1`、`B2_V2`、`B2_V3`、`B2_COLLAPSED`、`C1_V1`、`C1_V2`、`C1_V3`、`C1_COLLAPSED`、`C2_V1`、`C2_V2`、`C2_V3`、`C2_COLLAPSED`、`C3_V1`、`C3_V2`、`C3_V3`、`C3_COLLAPSED`、`G_BRANCH`、`BRANCH_ACTIONS`、`NEXT1`、`NEXT2`、`NEXT3`、`G_ARCHIVE`、`ARCH_B1`、`ARCH_B2`、`ARCH_B3`、`ARCH_B4`、`ARCH_B5`、`ARCH_B6`、`WEAK_LAYOUT_NOTE`.
- V4 edges: `E_ROOT_P1:ROOT>P1`、`E_ROOT_P2:ROOT>P2`、`E_ROOT_P3:ROOT>P3`、`E_P1_A1:P1>A1`、`E_P1_A2:P1>A2`、`E_P1_A3:P1>A3`、`E_P2_B1:P2>B1`、`E_P2_B2:P2>B2`、`E_P3_C1:P3>C1`、`E_P3_C2:P3>C2`、`E_P3_C3:P3>C3`、`E_A1_A1_V1:A1>A1_V1`、`E_A1_A1_V2:A1>A1_V2`、`E_A1_A1_V3:A1>A1_V3`、`E_A1_A1_COLLAPSED:A1>A1_COLLAPSED`、`E_A2_A2_V1:A2>A2_V1`、`E_A2_A2_V2:A2>A2_V2`、`E_A2_A2_V3:A2>A2_V3`、`E_A2_A2_COLLAPSED:A2>A2_COLLAPSED`、`E_A3_A3_V1:A3>A3_V1`、`E_A3_A3_V2:A3>A3_V2`、`E_A3_A3_V3:A3>A3_V3`、`E_A3_A3_COLLAPSED:A3>A3_COLLAPSED`、`E_B1_B1_V1:B1>B1_V1`、`E_B1_B1_V2:B1>B1_V2`、`E_B1_B1_V3:B1>B1_V3`、`E_B1_B1_COLLAPSED:B1>B1_COLLAPSED`、`E_B2_B2_V1:B2>B2_V1`、`E_B2_B2_V2:B2>B2_V2`、`E_B2_B2_V3:B2>B2_V3`、`E_B2_B2_COLLAPSED:B2>B2_COLLAPSED`、`E_C1_C1_V1:C1>C1_V1`、`E_C1_C1_V2:C1>C1_V2`、`E_C1_C1_V3:C1>C1_V3`、`E_C1_C1_COLLAPSED:C1>C1_COLLAPSED`、`E_C2_C2_V1:C2>C2_V1`、`E_C2_C2_V2:C2>C2_V2`、`E_C2_C2_V3:C2>C2_V3`、`E_C2_C2_COLLAPSED:C2>C2_COLLAPSED`、`E_C3_C3_V1:C3>C3_V1`、`E_C3_C3_V2:C3>C3_V2`、`E_C3_C3_V3:C3>C3_V3`、`E_C3_C3_COLLAPSED:C3>C3_COLLAPSED`.
- File refs: 。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: G_BRANCH、G_ARCHIVE。

### `黎黎隆项目/01_世界观/黎黎隆_世界观发散树_R5_阅读版_v1.0.canvas`
- blob `fdcb2bf09d684b87554e6f15cf8d7d35e6a19f9d`; 52节点/43边；types{text:51,group:1}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `ROOT`、`RULES`、`P1`、`P2`、`P3`、`A1`、`A2`、`A3`、`B1`、`B2`、`C1`、`C2`、`C3`、`A1_V1`、`A1_V2`、`A1_V3`、`A1_COLLAPSED`、`A2_V1`、`A2_V2`、`A2_V3`、`A2_COLLAPSED`、`A3_V1`、`A3_V2`、`A3_V3`、`A3_COLLAPSED`、`B1_V1`、`B1_V2`、`B1_V3`、`B1_COLLAPSED`、`B2_V1`、`B2_V2`、`B2_V3`、`B2_COLLAPSED`、`C1_V1`、`C1_V2`、`C1_V3`、`C1_COLLAPSED`、`C2_V1`、`C2_V2`、`C2_V3`、`C2_COLLAPSED`、`C3_V1`、`C3_V2`、`C3_V3`、`C3_COLLAPSED`、`G_BRANCH`、`BRANCH_ACTIONS`、`NEXT1`、`NEXT2`、`NEXT3`、`WEAK_LAYOUT_NOTE`、`ARCHIVE_SOURCE`.
- V4 edges: `E_ROOT_P1:ROOT>P1`、`E_ROOT_P2:ROOT>P2`、`E_ROOT_P3:ROOT>P3`、`E_P1_A1:P1>A1`、`E_P1_A2:P1>A2`、`E_P1_A3:P1>A3`、`E_P2_B1:P2>B1`、`E_P2_B2:P2>B2`、`E_P3_C1:P3>C1`、`E_P3_C2:P3>C2`、`E_P3_C3:P3>C3`、`E_A1_A1_V1:A1>A1_V1`、`E_A1_A1_V2:A1>A1_V2`、`E_A1_A1_V3:A1>A1_V3`、`E_A1_A1_COLLAPSED:A1>A1_COLLAPSED`、`E_A2_A2_V1:A2>A2_V1`、`E_A2_A2_V2:A2>A2_V2`、`E_A2_A2_V3:A2>A2_V3`、`E_A2_A2_COLLAPSED:A2>A2_COLLAPSED`、`E_A3_A3_V1:A3>A3_V1`、`E_A3_A3_V2:A3>A3_V2`、`E_A3_A3_V3:A3>A3_V3`、`E_A3_A3_COLLAPSED:A3>A3_COLLAPSED`、`E_B1_B1_V1:B1>B1_V1`、`E_B1_B1_V2:B1>B1_V2`、`E_B1_B1_V3:B1>B1_V3`、`E_B1_B1_COLLAPSED:B1>B1_COLLAPSED`、`E_B2_B2_V1:B2>B2_V1`、`E_B2_B2_V2:B2>B2_V2`、`E_B2_B2_V3:B2>B2_V3`、`E_B2_B2_COLLAPSED:B2>B2_COLLAPSED`、`E_C1_C1_V1:C1>C1_V1`、`E_C1_C1_V2:C1>C1_V2`、`E_C1_C1_V3:C1>C1_V3`、`E_C1_C1_COLLAPSED:C1>C1_COLLAPSED`、`E_C2_C2_V1:C2>C2_V1`、`E_C2_C2_V2:C2>C2_V2`、`E_C2_C2_V3:C2>C2_V3`、`E_C2_C2_COLLAPSED:C2>C2_COLLAPSED`、`E_C3_C3_V1:C3>C3_V1`、`E_C3_C3_V2:C3>C3_V2`、`E_C3_C3_V3:C3>C3_V3`、`E_C3_C3_COLLAPSED:C3>C3_COLLAPSED`.
- File refs: 。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: G_BRANCH。

### `黎黎隆项目/01_世界观/黎黎隆_世界观总纲_v2.0.canvas`
- blob `f072e15cf976384588d7ab04fa335fffa1f6565e`; 59节点/98边；types{text:59}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `root`、`canon_lock`、`world_formula`、`old_direction_cut`、`visual`、`palette`、`color_logic`、`render_style`、`shape_grammar`、`materials`、`lighting`、`anti_visual`、`nature`、`species`、`fantasy_ecology`、`body_civ`、`tech`、`near_future`、`clothing`、`organs`、`interfaces`、`external_brain_work_window`、`history`、`era1`、`era2`、`era3`、`era4`、`return_breakpoint_civ`、`spaces`、`city`、`street_joint`、`street_threshold`、`street_service_strip`、`street_rest_docks`、`street_market_spine`、`street_counter_stack`、`street_weather_rig`、`street_delivery_window`、`space_rule`、`tavern_new`、`clinic_new`、`workshop_new`、`transit_new`、`frontier`、`institutions`、`culture`、`scene_priority`、`visual_test`、`characters_anchor`、`lili`、`tatin`、`tail`、`lili_route_authority`、`lili_tatin_return_lock`、`chimera_return_mimic`、`plot_reentry_transfer`、`visual_dual_rights`、`ai_structural_auditor`、`borrowed_motion_creature`.
- V4 edges: `e_root_formula:root>world_formula`、`e_root_visual:root>visual`、`e_root_cut:root>old_direction_cut`、`e_root_canon:root>canon_lock`、`e_root_nature:root>nature`、`e_root_body:root>body_civ`、`e_root_history:root>history`、`e_root_spaces:root>spaces`、`e_root_frontier:root>frontier`、`e_root_chars:root>characters_anchor`、`e_visual_palette:visual>palette`、`e_visual_style:visual>render_style`、`e_visual_shape:visual>shape_grammar`、`e_visual_material:visual>materials`、`e_visual_light:visual>lighting`、`e_visual_anti:visual>anti_visual`、`e_palette_logic:palette>color_logic`、`e_nature_species:nature>species`、`e_nature_ecology:nature>fantasy_ecology`、`e_species_body:species>body_civ`、`e_ecology_tech:fantasy_ecology>tech`、`e_body_tech:body_civ>tech`、`e_tech_organs:tech>organs`、`e_tech_interfaces:tech>interfaces`、`e_tech_future:tech>near_future`、`e_future_clothing:near_future>clothing`、`e_interfaces_clothing:interfaces>clothing`、`e_organs_external_brain:organs>external_brain_work_window`、`e_shape_external_brain:shape_grammar>external_brain_work_window`、`e_external_brain_rest:external_brain_work_window>street_rest_docks`、`e_external_brain_test:external_brain_work_window>visual_test`、`e_history_1:history>era1`、`e_era1_2:era1>era2`、`e_era2_3:era2>era3`、`e_era3_4:era3>era4`、`e_era3_return_breakpoint:era3>return_breakpoint_civ`、`e_return_breakpoint_era4:return_breakpoint_civ>era4`、`e_return_breakpoint_interfaces:return_breakpoint_civ>interfaces`、`e_return_breakpoint_clinic:return_breakpoint_civ>clinic_new`、`e_return_breakpoint_transit:return_breakpoint_civ>transit_new`、`e_return_breakpoint_institutions:return_breakpoint_civ>institutions`、`e_era4_chars:era4>characters_anchor`、`e_spaces_city:spaces>city`、`e_city_street_joint:city>street_joint`、`e_species_street_joint:species>street_joint`、`e_street_joint_threshold:street_joint>street_threshold`、`e_threshold_service:street_threshold>street_service_strip`、`e_service_rest:street_service_strip>street_rest_docks`、`e_rest_market:street_rest_docks>street_market_spine`、`e_market_counter:street_market_spine>street_counter_stack`、`e_species_counter:species>street_counter_stack`、`e_market_weather:street_market_spine>street_weather_rig`、`e_counter_delivery:street_counter_stack>street_delivery_window`、`e_weather_delivery:street_weather_rig>street_delivery_window`、`e_delivery_rule:street_delivery_window>space_rule`、`e_rest_space_rule:street_rest_docks>space_rule`、`e_city_rule:city>space_rule`、`e_rule_tavern:space_rule>tavern_new`、`e_rule_clinic:space_rule>clinic_new`、`e_rule_workshop:space_rule>workshop_new`、`e_rule_transit:space_rule>transit_new`、`e_nearfuture_city:near_future>city`、`e_organs_clinic:organs>clinic_new`、`e_interfaces_workshop:interfaces>workshop_new`、`e_frontier_institutions:frontier>institutions`、`e_body_culture:body_civ>culture`、`e_spaces_priority:spaces>scene_priority`、`e_priority_test:scene_priority>visual_test`、`e_canon_lili:canon_lock>lili`、`e_canon_tatin:canon_lock>tatin`、`e_char_lili:characters_anchor>lili`、`e_char_tatin:characters_anchor>tatin`、`e_lili_tail:lili>tail`、`e_tail_route_authority:tail>lili_route_authority`、`e_frontier_route_authority:frontier>lili_route_authority`、`e_lili_route_return_lock:lili_route_authority>lili_tatin_return_lock`、`e_tatin_return_lock:tatin>lili_tatin_return_lock`、`e_frontier_return_lock:frontier>lili_tatin_return_lock`、`e_ecology_chimera_mimic:fantasy_ecology>chimera_return_mimic`、`e_route_chimera_mimic:lili_route_authority>chimera_return_mimic`、`e_return_chimera_mimic:lili_tatin_return_lock>chimera_return_mimic`、`e_frontier_chimera_mimic:frontier>chimera_return_mimic`、`e_route_plot:lili_route_authority>plot_reentry_transfer`、`e_lock_plot:lili_tatin_return_lock>plot_reentry_transfer`、`e_breakpoint_plot:return_breakpoint_civ>plot_reentry_transfer`、`e_plot_visual_dual:plot_reentry_transfer>visual_dual_rights`、`e_route_visual_dual:lili_route_authority>visual_dual_rights`、`e_return_visual_dual:lili_tatin_return_lock>visual_dual_rights`、`e_visual_dual_test:visual_dual_rights>visual_test`、`e_visual_test_auditor:visual_test>ai_structural_auditor`、`e_dual_auditor:visual_dual_rights>ai_structural_auditor`、`e_route_auditor:lili_route_authority>ai_structural_auditor`、`e_ecology_borrowed_motion:fantasy_ecology>borrowed_motion_creature`、`e_frontier_borrowed_motion:frontier>borrowed_motion_creature`、`e_borrowed_motion_auditor:borrowed_motion_creature>ai_structural_auditor`、`e_visual_chars:visual>characters_anchor`、`e_palette_city:palette>city`、`e_style_priority:render_style>scene_priority`.
- File refs: 。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。

### `黎黎隆项目/01_灵感墙_R4_十元阅读版.canvas`
- blob `168cd5c0a26cec2242ed7db13c9f0cc5753de103`; 29节点/0边；types{text:23,group:6}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `top`、`lock`、`g1`、`h1`、`l1`、`r1`、`g2`、`h2`、`l2`、`r2`、`g3`、`h3`、`l3`、`r3`、`g4`、`h4`、`l4`、`r4`、`g5`、`h5`、`l5`、`r5`、`g6`、`h6`、`l6`、`r6`、`sum`、`gate`、`next`.
- V4 edges: ``.
- File refs: 。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: g1、g2、g3、g4、g5、g6。
<!-- CANVAS-V4-BATCH-A37-END -->

## Canvas V4 节点定位增量｜2026-12-09 R06-A38
<!-- CANVAS-V4-BATCH-A38-BEGIN -->
本批唯一未登记blob 13；当前尚缺 53；覆盖路径 13；失败 0。原Canvas只读；group不升格语义父子，边不升格理论关系，674仅原文引用。

### `黎黎隆项目/01_灵感墙_R5_方志敏规则发散树.canvas`
- blob `f736bc89c3c8a7bfedd569874ca8126047cbe46b`; 52节点/43边；types{text:51,group:1}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `ROOT`、`RULES`、`P1`、`P2`、`P3`、`A1`、`A2`、`A3`、`B1`、`B2`、`C1`、`C2`、`C3`、`A1_V1`、`A1_V2`、`A1_V3`、`A1_COLLAPSED`、`A2_V1`、`A2_V2`、`A2_V3`、`A2_COLLAPSED`、`A3_V1`、`A3_V2`、`A3_V3`、`A3_COLLAPSED`、`B1_V1`、`B1_V2`、`B1_V3`、`B1_COLLAPSED`、`B2_V1`、`B2_V2`、`B2_V3`、`B2_COLLAPSED`、`C1_V1`、`C1_V2`、`C1_V3`、`C1_COLLAPSED`、`C2_V1`、`C2_V2`、`C2_V3`、`C2_COLLAPSED`、`C3_V1`、`C3_V2`、`C3_V3`、`C3_COLLAPSED`、`G_BRANCH`、`BRANCH_ACTIONS`、`NEXT1`、`NEXT2`、`NEXT3`、`WEAK_LAYOUT_NOTE`、`ARCHIVE_SOURCE`.
- V4 edges: `E_ROOT_P1:ROOT>P1`、`E_ROOT_P2:ROOT>P2`、`E_ROOT_P3:ROOT>P3`、`E_P1_A1:P1>A1`、`E_P1_A2:P1>A2`、`E_P1_A3:P1>A3`、`E_P2_B1:P2>B1`、`E_P2_B2:P2>B2`、`E_P3_C1:P3>C1`、`E_P3_C2:P3>C2`、`E_P3_C3:P3>C3`、`E_A1_A1_V1:A1>A1_V1`、`E_A1_A1_V2:A1>A1_V2`、`E_A1_A1_V3:A1>A1_V3`、`E_A1_A1_COLLAPSED:A1>A1_COLLAPSED`、`E_A2_A2_V1:A2>A2_V1`、`E_A2_A2_V2:A2>A2_V2`、`E_A2_A2_V3:A2>A2_V3`、`E_A2_A2_COLLAPSED:A2>A2_COLLAPSED`、`E_A3_A3_V1:A3>A3_V1`、`E_A3_A3_V2:A3>A3_V2`、`E_A3_A3_V3:A3>A3_V3`、`E_A3_A3_COLLAPSED:A3>A3_COLLAPSED`、`E_B1_B1_V1:B1>B1_V1`、`E_B1_B1_V2:B1>B1_V2`、`E_B1_B1_V3:B1>B1_V3`、`E_B1_B1_COLLAPSED:B1>B1_COLLAPSED`、`E_B2_B2_V1:B2>B2_V1`、`E_B2_B2_V2:B2>B2_V2`、`E_B2_B2_V3:B2>B2_V3`、`E_B2_B2_COLLAPSED:B2>B2_COLLAPSED`、`E_C1_C1_V1:C1>C1_V1`、`E_C1_C1_V2:C1>C1_V2`、`E_C1_C1_V3:C1>C1_V3`、`E_C1_C1_COLLAPSED:C1>C1_COLLAPSED`、`E_C2_C2_V1:C2>C2_V1`、`E_C2_C2_V2:C2>C2_V2`、`E_C2_C2_V3:C2>C2_V3`、`E_C2_C2_COLLAPSED:C2>C2_COLLAPSED`、`E_C3_C3_V1:C3>C3_V1`、`E_C3_C3_V2:C3>C3_V2`、`E_C3_C3_V3:C3>C3_V3`、`E_C3_C3_COLLAPSED:C3>C3_COLLAPSED`.
- File refs: 。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: G_BRANCH。

### `黎黎隆项目/02_机制/黎黎隆_X并Z克NZ_参考墙_R1-R5_本地化_v4.0.canvas`
- blob `13f3d153be6d6f57121b0a01380faea57c5c0364`; 170节点/89边；types{group:17,text:105,file:48}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `group_196f906b78`、`group_d9ea52505b`、`group_c52ba57ead`、`group_f7e894daea`、`group_f5e042555a`、`group_1bac92cdbd`、`group_9d66436f47`、`group_be2c4042c2`、`group_784f46a0c9`、`group_d94a942f73`、`group_fcfd8dd2`、`group_1fe5c630`、`group_88e4be16`、`group_1070bdcc`、`group_c23d7a49`、`group_b23756b6`、`group_ed9d616c`、`branch_b9623410`、`card_7dde0ab2`、`card_2b616055`、`card_fba8ff08`、`card_427dd44d`、`card_7a2b70dc`、`card_035592d8`、`card_da0f3478`、`card_42f62126`、`card_2d34e3f8`、`card_0a19ad31`、`card_aea345aa`、`branch_f9206232`、`branch_b0d77e09`、`card_8572e5bc`、`branch_9b38e457`、`card_8a75624e`、`card_e3528d41`、`card_f55efeaa`、`card_689e6554`、`mech_b72f187f`、`rule_c5792954`、`core_431c2fd2`、`mech_c7559fb9`、`mech_18a41afd`、`card_fee5f478`、`card_ef0dc9ac`、`card_d68b3a4b`、`card_6382e692`、`mech_b7f517cc`、`mech_056ee255`、`local_preview_notice`、`branch_734bbd4e`、`link_ce72ec65b9`、`summary_6289f2c149`、`link_e803abc16a`、`note_b704ba26ea`、`note_a34e6ad904`、`link_ddd9a0fd68`、`note_6afcc8b6ef`、`link_7d927b5485`、`note_75cbdf7cf1`、`note_df8fab19a9`、`link_08af0c70e8`、`summary_53ed02af9c`、`link_e19f4dfdf8`、`note_d1170df677`、`note_f1524328f4`、`note_a77f2e0a64`、`link_6fbda0f8da`、`link_086e80afe6`、`note_88ca601c55`、`note_a3d97e6662`、`link_d0796dd453`、`link_db3f79406a`、`summary_b26cd6c77a`、`link_c0b38dc744`、`note_386b09253b`、`note_8640ac6519`、`link_41169904d3`、`mother_75385219f6`、`mother_8de05f6bc9`、`mother_cbb986ca8a`、`mother_d1d4d820b4`、`intro_b7b47531aa`、`mother_4ca45a03cb`、`zrule_18797ef70a`、`note_fa0c061ac8`、`note_66954d23d7`、`link_a9a2c4923d`、`note_3c7f83d35f`、`link_0053bc497c`、`summary_87b61d268b`、`note_941f8adcc6`、`link_cc6f1ae911`、`note_755471c26c`、`note_295e43b5ca`、`workflow_a2f7c60c5a`、`note_143d7fdae2`、`note_02135b272b`、`note_2d899f1432`、`link_1672be4afb`、`link_83c0f3c9ee`、`summary_41d3a6f5a1`、`link_72d0aeac92`、`note_e0116acba5`、`note_9b54f1d947`、`link_2a0c6f864f`、`summary_01b30615d6`、`link_4087c10aa3`、`note_edc95a4314`、`note_42a3a2dcb5`、`link_4c61502bc8`、`note_471b8e9ed0`、`note_94fb7c0ed9`、`link_8bbdc7d4ce`、`link_b23b253b9c`、`note_ced4883a46`、`note_073c9e142c`、`link_3c35466b4f`、`note_020ffa0480`、`link_686ca5b41b`、`note_532d0e8e0f`、`link_09dcaacccd`、`note_9ca81f03a6`、`link_76b8742397`、`link_232677675b`、`link_091b599f7a`、`link_e4ce8ec19b`、`link_0f0e977443`、`summary_9973469c5f`、`link_4aa58b76ce`、`note_5a378a619c`、`note_0106390f36`、`note_80254d6a67`、`link_2061687b47`、`note_9e6245b28c`、`summary_cc4ae71447`、`link_de579fbe65`、`link_e79395ce38`、`note_b9defece46`、`link_292f4cd6a5`、`note_ba04643c8c`、`note_68599516e3`、`note_b9e82d3fe3`、`note_fe83a8cf96`、`link_f2e92838ec`、`rule_7aa582f9b2`、`header_c982d1f22a`、`note_df44c0a926`、`note_7887936a32`、`link_f1d3438a41`、`note_d26412ae47`、`link_9a1ae8c3de`、`note_0ee6f44d90`、`note_3fe07ddb56`、`link_e93460135a`、`link_e3ad15f5fe`、`link_3668230b76`、`note_af2364fa17`、`link_e0876003b4`、`link_fb4f3254f3`、`link_6a4538fc73`、`link_add18995b8`、`card_78e80f7c`、`card_635237bc`、`branch_693f91bc`、`card_b566b74a`、`card_72ad0db6`、`link_25f8b63912`、`link_9aad593434`、`note_9372dd839e`、`summary_eab71856e1`.
- V4 edges: `e_a6729a30:core_431c2fd2>mech_c7559fb9`、`e_1a76211a:core_431c2fd2>mech_18a41afd`、`e_9aec8a5b:core_431c2fd2>mech_b7f517cc`、`e_5004ac51:core_431c2fd2>mech_056ee255`、`e_a6f175c2:core_431c2fd2>mech_b72f187f`、`e_81237d65:core_431c2fd2>branch_f9206232`、`e_7e1aec32:branch_f9206232>card_8a75624e`、`e_0dcdf95b:branch_f9206232>card_e3528d41`、`e_d14cb7b7:branch_f9206232>card_f55efeaa`、`e_fba86717:branch_f9206232>card_689e6554`、`e_a8f64a55:core_431c2fd2>branch_b0d77e09`、`e_64493bdc:branch_b0d77e09>card_2d34e3f8`、`e_905e6f1d:branch_b0d77e09>card_0a19ad31`、`e_c92cee3a:branch_b0d77e09>card_aea345aa`、`e_f9a78a90:branch_b0d77e09>card_8572e5bc`、`e_be5a04c8:core_431c2fd2>branch_9b38e457`、`e_30c5f6d6:branch_9b38e457>card_7dde0ab2`、`e_18347507:branch_9b38e457>card_2b616055`、`e_f1982b65:branch_9b38e457>card_fba8ff08`、`e_14698c95:branch_9b38e457>card_42f62126`、`e_fadfc98f:core_431c2fd2>branch_734bbd4e`、`e_d9a761f7:branch_734bbd4e>card_ef0dc9ac`、`e_8a7556ee:branch_734bbd4e>card_d68b3a4b`、`e_69566d81:branch_734bbd4e>card_6382e692`、`e_a59ea5f6:branch_734bbd4e>card_fee5f478`、`e_71b22cde:core_431c2fd2>branch_693f91bc`、`e_d66db78e:branch_693f91bc>card_b566b74a`、`e_1a3ac44c:branch_693f91bc>card_72ad0db6`、`e_31e2649f:branch_693f91bc>card_78e80f7c`、`e_0eae689f:branch_693f91bc>card_635237bc`、`e_446ac5c7:core_431c2fd2>branch_b9623410`、`e_2663f8d3:branch_b9623410>card_7a2b70dc`、`e_c59fecb0:branch_b9623410>card_035592d8`、`e_9a26ae7d:branch_b9623410>card_da0f3478`、`e_cb43ff1b:branch_b9623410>card_427dd44d`、`e_df19ffb9:core_431c2fd2>rule_c5792954`、`e_5ae5e7d932:link_e79395ce38>note_b9defece46`、`e_d143131d4b:link_de579fbe65>note_df44c0a926`、`e_e912a8d740:link_292f4cd6a5>note_9e6245b28c`、`e_00d6f30344:link_e4ce8ec19b>note_5a378a619c`、`e_8280c5ec8c:link_2061687b47>note_68599516e3`、`e_ff11184d83:link_0f0e977443>note_ba04643c8c`、`e_38373e6112:link_9a1ae8c3de>note_ced4883a46`、`e_fdb8df1d94:link_232677675b>note_073c9e142c`、`e_1f74f6691a:link_4aa58b76ce>note_0106390f36`、`e_9adbc45a8e:link_9aad593434>note_9372dd839e`、`e_47b1da4c4e:link_091b599f7a>note_020ffa0480`、`e_9096d9cfe4:link_25f8b63912>note_532d0e8e0f`、`e_5629550807:link_3c35466b4f>note_b9e82d3fe3`、`e_104a258a7b:link_686ca5b41b>note_fe83a8cf96`、`e_9bfeff9f4f:link_f2e92838ec>note_88ca601c55`、`e_51536f3302:link_09dcaacccd>note_fa0c061ac8`、`e_01bcc6573e:link_add18995b8>note_80254d6a67`、`e_ec655bbb39:link_e3ad15f5fe>note_9ca81f03a6`、`e_c4d486a42d:link_e0876003b4>note_af2364fa17`、`e_bbd488d6ef:link_6a4538fc73>note_3fe07ddb56`、`e_39d08a28fe:link_fb4f3254f3>note_7887936a32`、`e_5eb588a60b:link_e93460135a>note_0ee6f44d90`、`e_3bee2682ac:link_3668230b76>note_66954d23d7`、`e_3589f0bb82:link_f1d3438a41>note_d26412ae47`、`e_11269bd2c1:link_4087c10aa3>note_edc95a4314`、`e_4ff9f46652:link_2a0c6f864f>note_42a3a2dcb5`、`e_dccead4dd7:link_b23b253b9c>note_471b8e9ed0`、`e_c108626632:link_4c61502bc8>note_94fb7c0ed9`、`e_5123f25145:link_83c0f3c9ee>note_755471c26c`、`e_30ae0b7985:link_cc6f1ae911>note_295e43b5ca`、`e_708cf2284b:link_76b8742397>note_e0116acba5`、`e_98fe52838c:link_8bbdc7d4ce>note_9b54f1d947`、`e_795d9f0a4f:link_db3f79406a>note_941f8adcc6`、`e_2606da3cfa:link_a9a2c4923d>note_3c7f83d35f`、`e_3645e27c0f:link_41169904d3>note_8640ac6519`、`e_0ead433e35:link_c0b38dc744>note_386b09253b`、`e_546f7d581f:link_0053bc497c>note_2d899f1432`、`e_bc97962783:link_1672be4afb>note_143d7fdae2`、`e_4899a356b6:link_72d0aeac92>note_a3d97e6662`、`e_c83f409216:link_d0796dd453>note_02135b272b`、`e_685d090452:link_e19f4dfdf8>note_df8fab19a9`、`e_8655815473:link_08af0c70e8>note_a77f2e0a64`、`e_a36abe176a:link_6fbda0f8da>note_d1170df677`、`e_3c9f170275:link_086e80afe6>note_f1524328f4`、`e_110ce13ea0:link_ce72ec65b9>note_75cbdf7cf1`、`e_293394f3f9:link_7d927b5485>note_a34e6ad904`、`e_963f98bac9:link_ddd9a0fd68>note_6afcc8b6ef`、`e_413c88e17f:link_e803abc16a>note_b704ba26ea`、`e_199ef7cee7:intro_b7b47531aa>mother_4ca45a03cb`、`e_c101e9f5fa:intro_b7b47531aa>mother_75385219f6`、`e_58bb4ca834:intro_b7b47531aa>mother_8de05f6bc9`、`e_4c6c5026fb:intro_b7b47531aa>mother_cbb986ca8a`、`e_9d42efa13a:intro_b7b47531aa>mother_d1d4d820b4`.
- File refs: link_ce72ec65b9→黎黎隆项目/assets/refs/X并Z克NZ/ref_45.jpg；link_e803abc16a→黎黎隆项目/assets/refs/X并Z克NZ/ref_48.jpg；link_ddd9a0fd68→黎黎隆项目/assets/refs/X并Z克NZ/ref_47.png；link_7d927b5485→黎黎隆项目/assets/refs/X并Z克NZ/ref_46.png；link_08af0c70e8→黎黎隆项目/assets/refs/X并Z克NZ/ref_42.jpg；link_e19f4dfdf8→黎黎隆项目/assets/refs/X并Z克NZ/ref_41.jpg；link_6fbda0f8da→黎黎隆项目/assets/refs/X并Z克NZ/ref_43.jpg；link_086e80afe6→黎黎隆项目/assets/refs/X并Z克NZ/ref_44.jpg；link_d0796dd453→黎黎隆项目/assets/refs/X并Z克NZ/ref_40.webp；link_db3f79406a→黎黎隆项目/assets/refs/X并Z克NZ/ref_33.jpg；link_c0b38dc744→黎黎隆项目/assets/refs/X并Z克NZ/ref_36.jpg；link_41169904d3→黎黎隆项目/assets/refs/X并Z克NZ/ref_35.webp；link_a9a2c4923d→黎黎隆项目/assets/refs/X并Z克NZ/ref_34.jpg；link_0053bc497c→黎黎隆项目/assets/refs/X并Z克NZ/ref_37.jpg；link_cc6f1ae911→黎黎隆项目/assets/refs/X并Z克NZ/ref_30.webp；link_1672be4afb→黎黎隆项目/assets/refs/X并Z克NZ/ref_38.jpg；link_83c0f3c9ee→黎黎隆项目/assets/refs/X并Z克NZ/ref_29.jpg；link_72d0aeac92→黎黎隆项目/assets/refs/X并Z克NZ/ref_39.jpg；link_2a0c6f864f→黎黎隆项目/assets/refs/X并Z克NZ/ref_26.jpg；link_4087c10aa3→黎黎隆项目/assets/refs/X并Z克NZ/ref_25.jpg；link_4c61502bc8→黎黎隆项目/assets/refs/X并Z克NZ/ref_28.jpg；link_8bbdc7d4ce→黎黎隆项目/assets/refs/X并Z克NZ/ref_32.png；link_b23b253b9c→黎黎隆项目/assets/refs/X并Z克NZ/ref_27.jpg；link_3c35466b4f→黎黎隆项目/assets/refs/X并Z克NZ/ref_13.jpg；link_686ca5b41b→黎黎隆项目/assets/refs/X并Z克NZ/ref_14.jpg；link_09dcaacccd→黎黎隆项目/assets/refs/X并Z克NZ/ref_16.webp；link_76b8742397→黎黎隆项目/assets/refs/X并Z克NZ/ref_31.jpg；link_232677675b→黎黎隆项目/assets/refs/X并Z克NZ/ref_08.jpg；link_091b599f7a→黎黎隆项目/assets/refs/X并Z克NZ/ref_11.jpg；link_e4ce8ec19b→黎黎隆项目/assets/refs/X并Z克NZ/ref_04.jpg；link_0f0e977443→黎黎隆项目/assets/refs/X并Z克NZ/ref_06.jpg；link_4aa58b76ce→黎黎隆项目/assets/refs/X并Z克NZ/ref_09.jpg；link_2061687b47→黎黎隆项目/assets/refs/X并Z克NZ/ref_05.webp；link_de579fbe65→黎黎隆项目/assets/refs/X并Z克NZ/ref_02.jpg；link_e79395ce38→黎黎隆项目/assets/refs/X并Z克NZ/ref_01.jpg；link_292f4cd6a5→黎黎隆项目/assets/refs/X并Z克NZ/ref_03.jpg；link_f2e92838ec→黎黎隆项目/assets/refs/X并Z克NZ/ref_15.jpg；link_f1d3438a41→黎黎隆项目/assets/refs/X并Z克NZ/ref_24.webp；link_9a1ae8c3de→黎黎隆项目/assets/refs/X并Z克NZ/ref_07.jpg；link_e93460135a→黎黎隆项目/assets/refs/X并Z克NZ/ref_22.png；link_e3ad15f5fe→黎黎隆项目/assets/refs/X并Z克NZ/ref_18.png；link_3668230b76→黎黎隆项目/assets/refs/X并Z克NZ/ref_23.jpg；link_e0876003b4→黎黎隆项目/assets/refs/X并Z克NZ/ref_19.png；link_fb4f3254f3→黎黎隆项目/assets/refs/X并Z克NZ/ref_21.jpg；link_6a4538fc73→黎黎隆项目/assets/refs/X并Z克NZ/ref_20.svg；link_add18995b8→黎黎隆项目/assets/refs/X并Z克NZ/ref_17.png；link_25f8b63912→黎黎隆项目/assets/refs/X并Z克NZ/ref_12.jpg；link_9aad593434→黎黎隆项目/assets/refs/X并Z克NZ/ref_10.jpg。
- Wikilinks: 。
- Markdown refs: 。
- URLs: note_b704ba26ea→https://movieart.artstation.com/projects/Kqn54；note_a34e6ad904→https://www.nature.com/articles/s41928-025-01552-6；note_6afcc8b6ef→https://www.nature.com/articles/s41467-025-57016-0；note_75cbdf7cf1→https://pmc.ncbi.nlm.nih.gov/articles/PMC11825180/；note_df8fab19a9→https://pmc.ncbi.nlm.nih.gov/articles/PMC6867085/；note_d1170df677→https://psiconauticastudio.artstation.com/projects/DLVv49；note_f1524328f4→https://curselady.artstation.com/projects/5WV9LO；note_a77f2e0a64→https://www.britishmuseum.org/collection/term/x105722；note_88ca601c55→https://kyunglix.artstation.com/projects/Wm3NLv；note_a3d97e6662→https://www.artstation.com/artwork/5WaQP8；note_386b09253b→https://brettnuckles.artstation.com/projects/RKaeXD；note_8640ac6519→https://evgeniisitnikov5.artstation.com/projects/dyVvlK；note_fa0c061ac8→https://www.artstation.com/artwork/3EWxvg；note_66954d23d7→https://www.nature.com/articles/s41598-017-08879-x；note_3c7f83d35f→https://pietrotommasiniart.artstation.com/projects/2BK4Rx；note_941f8adcc6→https://dansheard.artstation.com/projects/RnA8YO；note_755471c26c→https://domykchan.artstation.com/projects/A0kRN；note_295e43b5ca→https://nocterapax.artstation.com/projects/kNxk8K；note_143d7fdae2→https://zephusees.artstation.com/projects/DQXRO；note_02135b272b→https://hotch8.artstation.com/projects/x35Gl2；note_2d899f1432→https://chinazhouyang.artstation.com/projects/A9G2eN；note_e0116acba5→https://www.artstation.com/artwork/1nlJxq；note_9b54f1d947→https://gamepackstudio.artstation.com/projects/lGWQz5；note_edc95a4314→https://www.artstation.com/artwork/WmPNlG；note_42a3a2dcb5→https://stonewurks.artstation.com/projects/3GEzY；note_471b8e9ed0→https://selidevilfeather.artstation.com/projects/y4qBE8?album_id=1926472；note_94fb7c0ed9→https://charro.artstation.com/projects/R09gE；note_ced4883a46→https://photocontest.smithsonianmag.com/photocontest/detail/living-root-bridge/；note_073c9e142c→https://www.designboom.com/architecture/yong-ju-lee-bio-integrated-pavilion-mycelium-robotic-3d-printing-seoul-11-05-2025/；note_020ffa0480→https://www.nature.com/articles/d41586-021-01001-2；note_532d0e8e0f→https://pmc.ncbi.nlm.nih.gov/articles/PMC7161721/；note_9ca81f03a6→https://www.nature.com/articles/s44182-025-00056-x；note_5a378a619c→https://www.artstation.com/artwork/L480lv；note_0106390f36→https://commons.wikimedia.org/wiki/File:Cherry_tree_grafting_3.jpg；note_80254d6a67→https://www.nature.com/articles/s44182-025-00049-w；note_9e6245b28c→https://www.artstation.com/artwork/WP11Q；note_b9defece46→https://koikoipolar.artstation.com/projects/o02zPw；note_ba04643c8c→https://www.artstation.com/artwork/6NRb6n?school=3866455；note_68599516e3→https://www.artstation.com/artwork/NqZyAb；note_b9e82d3fe3→https://pmc.ncbi.nlm.nih.gov/articles/PMC8869402/；note_fe83a8cf96→https://www.artstation.com/artwork/nQB0yE；note_df44c0a926→https://www.artstation.com/artwork/5WRQ4A；note_7887936a32→https://commons.wikimedia.org/wiki/File:ShellMartinez-refi.jpg；note_d26412ae47→https://horible.artstation.com/projects/zxGY3m；note_0ee6f44d90→https://commons.wikimedia.org/wiki/File:Petroleum_distillation.png；note_3fe07ddb56→https://commons.wikimedia.org/wiki/File:Bioreactor_principle.svg；note_af2364fa17→https://www.nature.com/articles/s44182-026-00072-5；note_9372dd839e→https://commons.wikimedia.org/wiki/File:Ant_Killed_by_Fungus_-_Cockscomb_Wildlife_Sanctuary,_Belize.jpg。
- 原文工单引用（非归属裁决）: ；group IDs: group_196f906b78、group_d9ea52505b、group_c52ba57ead、group_f7e894daea、group_f5e042555a、group_1bac92cdbd、group_9d66436f47、group_be2c4042c2、group_784f46a0c9、group_d94a942f73、group_fcfd8dd2、group_1fe5c630、group_88e4be16、group_1070bdcc、group_c23d7a49、group_b23756b6、group_ed9d616c。

### `黎黎隆项目/02_机制/黎黎隆_X并Z克NZ_机制发散_R1_v1.0.canvas`
- blob `13374040a57e0f8b3229ab78efb92a9e40218884`; 46节点/37边；types{group:7,text:39}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `group_fcfd8dd2`、`group_c23d7a49`、`group_b23756b6`、`group_ed9d616c`、`group_1fe5c630`、`group_88e4be16`、`group_1070bdcc`、`core_431c2fd2`、`mech_c7559fb9`、`mech_18a41afd`、`mech_b7f517cc`、`mech_056ee255`、`mech_b72f187f`、`branch_f9206232`、`rule_c5792954`、`card_8a75624e`、`card_e3528d41`、`card_f55efeaa`、`card_689e6554`、`branch_b0d77e09`、`card_2d34e3f8`、`card_0a19ad31`、`card_aea345aa`、`card_8572e5bc`、`branch_9b38e457`、`card_7dde0ab2`、`card_2b616055`、`card_fba8ff08`、`card_42f62126`、`branch_734bbd4e`、`card_ef0dc9ac`、`card_d68b3a4b`、`branch_693f91bc`、`card_b566b74a`、`card_72ad0db6`、`card_6382e692`、`card_fee5f478`、`card_78e80f7c`、`card_635237bc`、`3dd8651514e9ded9`、`458b80b4353b24de`、`branch_b9623410`、`card_7a2b70dc`、`card_035592d8`、`card_da0f3478`、`card_427dd44d`.
- V4 edges: `e_a6729a30:core_431c2fd2>mech_c7559fb9`、`e_1a76211a:core_431c2fd2>mech_18a41afd`、`e_9aec8a5b:core_431c2fd2>mech_b7f517cc`、`e_5004ac51:core_431c2fd2>mech_056ee255`、`e_a6f175c2:core_431c2fd2>mech_b72f187f`、`e_81237d65:core_431c2fd2>branch_f9206232`、`e_7e1aec32:branch_f9206232>card_8a75624e`、`e_0dcdf95b:branch_f9206232>card_e3528d41`、`e_d14cb7b7:branch_f9206232>card_f55efeaa`、`e_fba86717:branch_f9206232>card_689e6554`、`e_a8f64a55:core_431c2fd2>branch_b0d77e09`、`e_64493bdc:branch_b0d77e09>card_2d34e3f8`、`e_905e6f1d:branch_b0d77e09>card_0a19ad31`、`e_c92cee3a:branch_b0d77e09>card_aea345aa`、`e_f9a78a90:branch_b0d77e09>card_8572e5bc`、`e_be5a04c8:core_431c2fd2>branch_9b38e457`、`e_30c5f6d6:branch_9b38e457>card_7dde0ab2`、`e_18347507:branch_9b38e457>card_2b616055`、`e_f1982b65:branch_9b38e457>card_fba8ff08`、`e_14698c95:branch_9b38e457>card_42f62126`、`e_fadfc98f:core_431c2fd2>branch_734bbd4e`、`e_d9a761f7:branch_734bbd4e>card_ef0dc9ac`、`e_8a7556ee:branch_734bbd4e>card_d68b3a4b`、`e_69566d81:branch_734bbd4e>card_6382e692`、`e_a59ea5f6:branch_734bbd4e>card_fee5f478`、`e_71b22cde:core_431c2fd2>branch_693f91bc`、`e_d66db78e:branch_693f91bc>card_b566b74a`、`e_1a3ac44c:branch_693f91bc>card_72ad0db6`、`e_31e2649f:branch_693f91bc>card_78e80f7c`、`e_0eae689f:branch_693f91bc>card_635237bc`、`e_446ac5c7:core_431c2fd2>branch_b9623410`、`e_2663f8d3:branch_b9623410>card_7a2b70dc`、`e_c59fecb0:branch_b9623410>card_035592d8`、`e_9a26ae7d:branch_b9623410>card_da0f3478`、`e_cb43ff1b:branch_b9623410>card_427dd44d`、`e_df19ffb9:core_431c2fd2>rule_c5792954`、`4130ae0fc0882343:card_635237bc>3dd8651514e9ded9`.
- File refs: 。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: group_fcfd8dd2、group_c23d7a49、group_b23756b6、group_ed9d616c、group_1fe5c630、group_88e4be16、group_1070bdcc。

### `黎黎隆项目/03_角色/角色库/00_角色总览.canvas`
- blob `e3eb5c5747d53397df4c5752716a29816cfb005a`; 11节点/10边；types{text:7,file:4}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `head`、`card`、`core`、`chain`、`visual`、`index`、`card-luoweien`、`anchor-luoweien`、`card-escape-apprentice`、`core-escape-apprentice`、`chain-escape-apprentice`.
- V4 edges: `e1:head>card`、`e2:card>core`、`e3:core>chain`、`e4:card>visual`、`e5:index>head`、`edge-luoweien:card-luoweien>anchor-luoweien`、`edge-luoweien-index:head>card-luoweien`、`edge-escape-index:head>card-escape-apprentice`、`edge-escape-core:card-escape-apprentice>core-escape-apprentice`、`edge-escape-chain:core-escape-apprentice>chain-escape-apprentice`.
- File refs: card→黎黎隆项目/03_角色/角色库/角色卡/CH-001_澈.md；index→黎黎隆项目/03_角色/角色库/00_角色总索引.md；card-luoweien→黎黎隆项目/03_角色/角色库/角色卡/CH-002_洛维恩.md；card-escape-apprentice→黎黎隆项目/03_角色/角色库/角色卡/CH-003_逃票魔法学徒.md。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。

### `黎黎隆项目/03_角色/角色库/02_H3专用角色库/CH-003_逃票魔法学徒_H3.canvas`
- blob `1836cb73f271e3e1aa2a93423971e746dd92ba91`; 2节点/0边；types{file:1,text:1}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `ch003h30000000001`、`ch003h30000000002`.
- V4 edges: ``.
- File refs: ch003h30000000001→黎黎隆项目/03_角色/角色库/02_H3专用角色库/assets/CH-003/CH-003_逃票魔法学徒_H3四格卡_v1.png。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。

### `黎黎隆项目/03_角色/角色库/02_H3专用角色库/CH-005_黎黎_H3.canvas`
- blob `ae6f1b942f8a6644634761d24722b4d4b7ac107a`; 2节点/0边；types{file:1,text:1}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `ch005h3000000001`、`ch005h3000000002`.
- V4 edges: ``.
- File refs: ch005h3000000001→黎黎隆项目/03_角色/角色库/02_H3专用角色库/assets/CH-005/CH-005_黎黎_H3四格卡_v2.png。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。

### `黎黎隆项目/03_角色/角色库/02_H3专用角色库/CH-013_冒险者_H3.canvas`
- blob `661110554869877f19d48132e1fc517aa4723a2b`; 2节点/0边；types{file:1,text:1}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `ch013h3000000001`、`ch013h3000000002`.
- V4 edges: ``.
- File refs: ch013h3000000001→黎黎隆项目/03_角色/角色库/02_H3专用角色库/assets/CH-013/CH-013_冒险者_H3四格卡_v1.png。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。

### `黎黎隆项目/03_角色/角色库/02_H3专用角色库/H3角色卡模板_角色魅力B端_9x16.canvas`
- blob `c06f0183b87bf348a89d9fb26e0d5e4065b8a593`; 6节点/0边；types{group:1,text:5}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `h3b0000000000001`、`h3b0000000000002`、`h3b0000000000003`、`h3b0000000000004`、`h3b0000000000005`、`h3b0000000000006`.
- V4 edges: ``.
- File refs: 。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: h3b0000000000001。

### `黎黎隆项目/03_角色/角色库/02_H3专用角色库/NPC-01_待命名披肩居民_H3.canvas`
- blob `b8d306eb2f42f260a95b4b96470ad308f22eadc6`; 2节点/0边；types{file:1,text:1}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `npc01h3000000001`、`npc01h3000000002`.
- V4 edges: ``.
- File refs: npc01h3000000001→黎黎隆项目/03_角色/角色库/02_H3专用角色库/assets/NPC-01/NPC-01_披肩居民_H3四格候选01.png。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: 。

### `黎黎隆项目/03_角色/角色库/07_工具/角色总Canvas.backup_20260928_2305.canvas`
- blob `f313b4740be3e5ca08b5f056fc7bf1c015a0eae0`; 171节点/7边；types{group:2,file:143,text:26}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `grp_red_grid_20260928`、`grp_body_templates_01`、`black_m_H23`、`black_m_N19`、`black_m_N27`、`cyan_s_S04`、`cyan_s_S08`、`cyan_ch_CH008`、`cyan_s_S19`、`cyan_ch_CH009`、`cyan_ch_CH011`、`cyan_s_S10`、`cyan_ch_CH004`、`cyan_s_S17`、`black_m_CH002`、`black_m_H17`、`black_m_H19`、`md_black_0`、`cyan_city_N06`、`md_cyan_0`、`cyan_city_H04`、`cyan_city_N05`、`cyan_ch_h`、`cyan_s_h`、`cyan_h`、`black_h`、`black_m_h`、`core`、`tool_h`、`tool3`、`tool4`、`cyan_city_H09`、`tool5`、`md_sum_0`、`pink_60_h`、`tool1`、`tool2`、`md_sums_h`、`md_sum_1`、`md_sum_2`、`md_sum_3`、`md_sum_4`、`cyan_city_H15`、`white_60_H21`、`white_s_S05`、`white_s_S07`、`white_60_H27`、`cyan_border_N21`、`cyan_s_S16`、`cyan_city_N07`、`md_sum_5`、`white_60_H18`、`white_s_S02`、`white_ch_NPC01`、`white_s_S03`、`white_60_H08`、`white_60_H20`、`cyan_city_N10`、`cyan_city_N03`、`red_o3_h`、`red_o2_h`、`red_60_h`、`cyan_city_H06`、`cyan_city_H07`、`cyan_border_H11`、`cyan_border_N16`、`white_s_S13`、`white_60_H12`、`white_60_H14`、`white_60_N15`、`cyan_border_N24`、`cyan_border_N29`、`white_ch_h`、`white_s_S15`、`white_60_H28`、`white_60_H16`、`white_s_S14`、`white_s_h`、`white_60_h`、`white_ch_CH012`、`white_s_S01`、`white_60_H01`、`md_white_0`、`white_s_S18`、`cyan_city_N09`、`cyan_city_N11`、`cyan_city_N13`、`cyan_city_H03`、`cyan_city_N02`、`cyan_city_N04`、`cyan_city_h`、`white_h`、`cyan_city_H02`、`cyan_border_H13`、`pink_ch_CH006`、`md_red_0`、`red_60_N26`、`red_60_N30`、`red_60_N17`、`pink_60_H24`、`pink_ch_CH010`、`cyan_border_h`、`red_60_H05`、`red_o2_CH007`、`red_o4_ZY02`、`pink_60_H30`、`pink_60_N20`、`red_60_H26`、`red_60_H25`、`red_60_H29`、`red_60_N14`、`pink_60_H22`、`red_o3_S12`、`red_o2_ZY04`、`red_60_N01`、`pink_ch_CH003`、`pink_60_N25`、`pink_60_N18`、`md_pink_0`、`pink_h`、`pink_60_N22`、`pink_60_H10`、`red_o4_CH001`、`red_o4_S09`、`pink_60_N28`、`pink_ch_h`、`pink_60_N08`、`red_o4_CH005`、`red_o4_CH013`、`red_h`、`red_o4_h`、`red_o4_S11`、`a8056ee83ed10755`、`07d3660e96329bbd`、`9d87b0e13e0cabe5`、`red_grid_N17`、`red_grid_S09`、`red_grid_N26`、`7ac6846c16e629d1`、`red_grid_N30`、`red_grid_H05`、`red_grid_H29`、`red_grid_S11`、`red_grid_H26`、`body_templates_01_rule`、`5a8c48e25e60c023`、`c9cab6814e1bc480`、`body_templates_01_notes`、`body_templates_01_scope`、`body_templates_01_title`、`body_templates_01_img`、`red_grid_20260928_title`、`red_grid_20260928_index`、`md_red_1`、`md_pink_1`、`md_red_2`、`red4_h`、`red4_H05`、`red4_H25`、`red4_H26`、`red4_H29`、`red4_N01`、`red4_N14`、`red4_N17`、`red4_N26`、`red4_N30`、`red4_S06`、`red4_S09`、`red4_S11`、`red4_S12`、`red4_idx`.
- V4 edges: `e_red_h:core>red_h`、`e_pink_h:core>pink_h`、`e_cyan_h:core>cyan_h`、`e_white_h:core>white_h`、`e_black_h:core>black_h`、`e_tool:core>tool_h`、`f367dc779d7ecd4f:red_h>grp_red_grid_20260928`.
- File refs: black_m_H23→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H23.png；black_m_N19→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N19.png；black_m_N27→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N27.png；cyan_s_S04→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S04.png；cyan_s_S08→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S08.png；cyan_ch_CH008→黎黎隆项目/03_角色/角色库/01_角色卡/CH-008_裂缝听者.md；cyan_s_S19→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S19.png；cyan_ch_CH009→黎黎隆项目/03_角色/角色库/01_角色卡/CH-009_旧轨引路员.md；cyan_ch_CH011→黎黎隆项目/03_角色/角色库/01_角色卡/CH-011_壳缝检修员.md；cyan_s_S10→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S10.png；cyan_ch_CH004→黎黎隆项目/03_角色/角色库/01_角色卡/CH-004_大叔.md；cyan_s_S17→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S17.png；black_m_CH002→黎黎隆项目/03_角色/角色库/01_角色卡/CH-002_洛维恩.md；black_m_H17→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H17.png；black_m_H19→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H19.png；md_black_0→黎黎隆项目/自由意志世界观/10_角色/黑桶_角色行.md；cyan_city_N06→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N06.png；md_cyan_0→黎黎隆项目/自由意志世界观/10_角色/青桶_角色行.md；cyan_city_H04→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H04.png；cyan_city_N05→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N05.png；tool3→黎黎隆项目/03_角色/角色库/07_工具/角色画风版本记录.md；tool4→黎黎隆项目/03_角色/角色库/07_工具/批量跑任务书_v1.0.md；cyan_city_H09→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H09.png；tool5→黎黎隆项目/自由意志世界观/10_角色/全桶跑卡说明_20260928.md；md_sum_0→黎黎隆项目/03_角色/角色库/03_线A_S卡19人/02_线A_独立探索19人.md；tool1→黎黎隆项目/03_角色/角色库/00_角色总索引.md；tool2→黎黎隆项目/03_角色/角色库/07_工具/角色卡模板.md；md_sum_1→黎黎隆项目/03_角色/角色库/03_线A_S卡19人/03_19位外貌因果与主十元候选.md；md_sum_2→黎黎隆项目/03_角色/角色库/03_线A_S卡19人/三轮挑选排序与裁切目录.md；md_sum_3→黎黎隆项目/03_角色/角色库/04_线B_60池/03_线B_融合60人.md；md_sum_4→黎黎隆项目/03_角色/角色库/04_线B_60池/黎黎隆角色编号总表_v0.1.md；cyan_city_H15→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H15.png；white_60_H21→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H21.png；white_s_S05→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S05.png；white_s_S07→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S07.png；white_60_H27→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H27.png；cyan_border_N21→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N21.png；cyan_s_S16→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S16.png；cyan_city_N07→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N07.png；md_sum_5→黎黎隆项目/03_角色/角色库/04_线B_60池/黎黎隆_角色头像总文件_按地方_v0.1.md；white_60_H18→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H18.png；white_s_S02→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S02.png；white_ch_NPC01→黎黎隆项目/03_角色/角色库/02_H3专用角色库/NPC-01_待命名披肩居民_H3.md；white_s_S03→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S03.png；white_60_H08→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H08.png；white_60_H20→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H20.png；cyan_city_N10→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N10.png；cyan_city_N03→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N03.png；cyan_city_H06→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H06.png；cyan_city_H07→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H07.png；cyan_border_H11→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H11.png；cyan_border_N16→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N16.png；white_s_S13→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S13.png；white_60_H12→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H12.png；white_60_H14→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H14.png；white_60_N15→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N15.png；cyan_border_N24→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N24.png；cyan_border_N29→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N29.png；white_s_S15→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S15.png；white_60_H28→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H28.png；white_60_H16→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H16.png；white_s_S14→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S14.png；white_ch_CH012→黎黎隆项目/03_角色/角色库/01_角色卡/CH-012_夜渡摆渡员.md；white_s_S01→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S01.png；white_60_H01→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H01.png；md_white_0→黎黎隆项目/自由意志世界观/10_角色/白桶_角色行.md；white_s_S18→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S18.png；cyan_city_N09→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N09.png；cyan_city_N11→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N11.png；cyan_city_N13→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N13.png；cyan_city_H03→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H03.png；cyan_city_N02→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N02.png；cyan_city_N04→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N04.png；cyan_city_H02→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H02.png；cyan_border_H13→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H13.png；pink_ch_CH006→黎黎隆项目/03_角色/角色库/01_角色卡/CH-006_奇美拉.md；md_red_0→黎黎隆项目/自由意志世界观/10_角色/红桶_角色行.md；red_60_N26→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N26.png；red_60_N30→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N30.png；red_60_N17→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N17.png；pink_60_H24→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H24.png；pink_ch_CH010→黎黎隆项目/03_角色/角色库/01_角色卡/CH-010_潮膜采集员.md；red_60_H05→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H05.png；red_o2_CH007→黎黎隆项目/03_角色/角色库/01_角色卡/CH-007_小和尚.md；red_o4_ZY02→黎黎隆项目/自由意志世界观/10_角色/H02_自由意志船员_航迹手_v0.1.md；pink_60_H30→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H30.png；pink_60_N20→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N20.png；red_60_H26→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H26.png；red_60_H25→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H25.png；red_60_H29→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H29.png；red_60_N14→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N14.png；pink_60_H22→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H22.png；red_o3_S12→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S12.png；red_o2_ZY04→黎黎隆项目/自由意志世界观/10_角色/ZY04_苦修僧人_无名者_v0.1.md；red_60_N01→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N01.png；pink_ch_CH003→黎黎隆项目/03_角色/角色库/01_角色卡/CH-003_逃票魔法学徒.md；pink_60_N25→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N25.png；pink_60_N18→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N18.png；md_pink_0→黎黎隆项目/自由意志世界观/10_角色/粉桶_角色行.md；pink_60_N22→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N22.png；pink_60_H10→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H10.png；red_o4_CH001→黎黎隆项目/03_角色/角色库/01_角色卡/CH-001_澈.md；red_o4_S09→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S09.png；pink_60_N28→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N28.png；pink_60_N08→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N08.png；red_o4_CH005→黎黎隆项目/03_角色/角色库/01_角色卡/CH-005_黎黎.md；red_o4_CH013→黎黎隆项目/03_角色/角色库/02_H3专用角色库/CH-013_冒险者_H3.md；red_o4_S11→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S11.png；a8056ee83ed10755→方/07_素材图/临时截图/Pasted image 20260928225152.png；07d3660e96329bbd→方/07_素材图/临时截图/Pasted image 20260928225207.png；9d87b0e13e0cabe5→方/07_素材图/临时截图/Pasted image 20260928225214.png；red_grid_N17→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/N17_四宫格候选.png；red_grid_S09→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/S09_四宫格候选.png；red_grid_N26→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/N26_四宫格候选.png；7ac6846c16e629d1→方/07_素材图/临时截图/Pasted image 20260928224927.png；red_grid_N30→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/N30_四宫格候选.png；red_grid_H05→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/H05_四宫格候选.png；red_grid_H29→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/H29_四宫格候选.png；red_grid_S11→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/S11_四宫格候选.png；red_grid_H26→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/H26_四宫格候选.png；5a8c48e25e60c023→方/07_素材图/临时截图/Pasted image 20260928224838.png；c9cab6814e1bc480→方/07_素材图/临时截图/Pasted image 20260928224842.png；body_templates_01_notes→黎黎隆项目/03_角色/角色库/体型模板_十元体型发散/01_模板_16格_观察记录.md；body_templates_01_scope→黎黎隆项目/03_角色/角色库/体型模板_十元体型发散/00_体型模板_十元体型发散_说明.md；body_templates_01_img→黎黎隆项目/03_角色/角色库/体型模板_十元体型发散/体型模板_01_男女体型十元发散_16格_CANDIDATE.png；red_grid_20260928_index→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/00_红桶四宫格候选总览.md；md_red_1→黎黎隆项目/自由意志世界观/10_角色/红粉跑卡说明_20260928.md；md_pink_1→黎黎隆项目/自由意志世界观/10_角色/粉桶_60池角色行.md；md_red_2→黎黎隆项目/自由意志世界观/09_红桶组织划分_v0.1.md；red4_H05→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/H05_四宫格候选.png；red4_H25→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/H25_四宫格候选.png；red4_H26→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/H26_四宫格候选.png；red4_H29→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/H29_四宫格候选.png；red4_N01→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/N01_四宫格候选.png；red4_N14→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/N14_四宫格候选.png；red4_N17→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/N17_四宫格候选.png；red4_N26→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/N26_四宫格候选.png；red4_N30→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/N30_四宫格候选.png；red4_S06→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/S06_四宫格候选.png；red4_S09→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/S09_四宫格候选.png；red4_S11→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/S11_四宫格候选.png；red4_S12→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/S12_四宫格候选.png；red4_idx→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/00_候选索引.md。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: grp_red_grid_20260928、grp_body_templates_01。

### `黎黎隆项目/03_角色/角色库/07_工具/角色总Canvas.backup_20260928_2352.canvas`
- blob `42afe03931b5cf11975016f1448976355ee076af`; 174节点/6边；types{group:2,file:134,text:38}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `grp_body_templates_01`、`black_m_H23`、`black_m_N19`、`black_m_N27`、`cyan_s_S04`、`cyan_s_S08`、`cyan_ch_CH008`、`cyan_s_S19`、`cyan_ch_CH009`、`cyan_ch_CH011`、`cyan_s_S10`、`cyan_ch_CH004`、`cyan_s_S17`、`black_m_CH002`、`black_m_H17`、`black_m_H19`、`md_black_0`、`cyan_city_N06`、`md_cyan_0`、`cyan_city_H04`、`cyan_city_N05`、`cyan_ch_h`、`cyan_s_h`、`cyan_h`、`black_h`、`black_m_h`、`core`、`tool_h`、`tool3`、`tool4`、`cyan_city_H09`、`tool5`、`md_sum_0`、`pink_60_h`、`tool1`、`tool2`、`md_sums_h`、`md_sum_1`、`md_sum_2`、`md_sum_3`、`md_sum_4`、`cyan_city_H15`、`white_60_H21`、`white_s_S05`、`white_s_S07`、`white_60_H27`、`cyan_border_N21`、`cyan_s_S16`、`cyan_city_N07`、`md_sum_5`、`white_60_H18`、`white_s_S02`、`white_ch_NPC01`、`white_s_S03`、`white_60_H08`、`white_60_H20`、`cyan_city_N10`、`cyan_city_N03`、`red_o3_h`、`red_o2_h`、`red_60_h`、`cyan_city_H06`、`cyan_city_H07`、`cyan_border_H11`、`cyan_border_N16`、`white_s_S13`、`white_60_H12`、`white_60_H14`、`white_60_N15`、`cyan_border_N24`、`cyan_border_N29`、`white_ch_h`、`white_s_S15`、`white_60_H28`、`white_60_H16`、`white_s_S14`、`white_s_h`、`white_60_h`、`white_ch_CH012`、`white_s_S01`、`white_60_H01`、`md_white_0`、`white_s_S18`、`cyan_city_N09`、`cyan_city_N11`、`cyan_city_N13`、`cyan_city_H03`、`cyan_city_N02`、`cyan_city_N04`、`cyan_city_h`、`white_h`、`cyan_city_H02`、`cyan_border_H13`、`pink_ch_CH006`、`md_red_0`、`red_60_N26`、`red_60_N30`、`red_60_N17`、`pink_60_H24`、`pink_ch_CH010`、`cyan_border_h`、`red_60_H05`、`red_o2_CH007`、`red_o4_ZY02`、`pink_60_H30`、`pink_60_N20`、`red_60_H26`、`red_60_H25`、`red_60_H29`、`red_60_N14`、`pink_60_H22`、`red_o3_S12`、`red_o2_ZY04`、`red_60_N01`、`pink_ch_CH003`、`pink_60_N25`、`pink_60_N18`、`md_pink_0`、`pink_h`、`pink_60_N22`、`pink_60_H10`、`red_o4_CH001`、`red_o4_S09`、`pink_60_N28`、`pink_ch_h`、`pink_60_N08`、`red_o4_CH005`、`red_o4_CH013`、`red_h`、`red_o4_h`、`red_o4_S11`、`a8056ee83ed10755`、`07d3660e96329bbd`、`9d87b0e13e0cabe5`、`7ac6846c16e629d1`、`body_templates_01_rule`、`5a8c48e25e60c023`、`c9cab6814e1bc480`、`body_templates_01_notes`、`body_templates_01_scope`、`body_templates_01_title`、`body_templates_01_img`、`md_red_1`、`md_pink_1`、`md_red_2`、`red4_h`、`red4_H05`、`red4_H25`、`red4_H26`、`red4_H29`、`red4_N01`、`red4_N14`、`red4_N17`、`red4_N26`、`red4_N30`、`red4_S06`、`red4_S09`、`red4_S11`、`red4_S12`、`red4_idx`、`red4_lbl_H05`、`red4_lbl_H25`、`red4_lbl_H26`、`red4_lbl_H29`、`red4_lbl_N01`、`red4_lbl_N14`、`red4_lbl_N17`、`red4_lbl_N26`、`red4_lbl_N30`、`red4_lbl_S06`、`red4_lbl_S09`、`red4_lbl_S11`、`red4_lbl_S12`、`grp_red4_20260928`.
- V4 edges: `e_red_h:core>red_h`、`e_pink_h:core>pink_h`、`e_cyan_h:core>cyan_h`、`e_white_h:core>white_h`、`e_black_h:core>black_h`、`e_tool:core>tool_h`.
- File refs: black_m_H23→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H23.png；black_m_N19→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N19.png；black_m_N27→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N27.png；cyan_s_S04→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S04.png；cyan_s_S08→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S08.png；cyan_ch_CH008→黎黎隆项目/03_角色/角色库/01_角色卡/CH-008_裂缝听者.md；cyan_s_S19→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S19.png；cyan_ch_CH009→黎黎隆项目/03_角色/角色库/01_角色卡/CH-009_旧轨引路员.md；cyan_ch_CH011→黎黎隆项目/03_角色/角色库/01_角色卡/CH-011_壳缝检修员.md；cyan_s_S10→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S10.png；cyan_ch_CH004→黎黎隆项目/03_角色/角色库/01_角色卡/CH-004_大叔.md；cyan_s_S17→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S17.png；black_m_CH002→黎黎隆项目/03_角色/角色库/01_角色卡/CH-002_洛维恩.md；black_m_H17→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H17.png；black_m_H19→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H19.png；md_black_0→黎黎隆项目/自由意志世界观/10_角色/黑桶_角色行.md；cyan_city_N06→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N06.png；md_cyan_0→黎黎隆项目/自由意志世界观/10_角色/青桶_角色行.md；cyan_city_H04→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H04.png；cyan_city_N05→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N05.png；tool3→黎黎隆项目/03_角色/角色库/07_工具/角色画风版本记录.md；tool4→黎黎隆项目/03_角色/角色库/07_工具/批量跑任务书_v1.0.md；cyan_city_H09→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H09.png；tool5→黎黎隆项目/自由意志世界观/10_角色/全桶跑卡说明_20260928.md；md_sum_0→黎黎隆项目/03_角色/角色库/03_线A_S卡19人/02_线A_独立探索19人.md；tool1→黎黎隆项目/03_角色/角色库/00_角色总索引.md；tool2→黎黎隆项目/03_角色/角色库/07_工具/角色卡模板.md；md_sum_1→黎黎隆项目/03_角色/角色库/03_线A_S卡19人/03_19位外貌因果与主十元候选.md；md_sum_2→黎黎隆项目/03_角色/角色库/03_线A_S卡19人/三轮挑选排序与裁切目录.md；md_sum_3→黎黎隆项目/03_角色/角色库/04_线B_60池/03_线B_融合60人.md；md_sum_4→黎黎隆项目/03_角色/角色库/04_线B_60池/黎黎隆角色编号总表_v0.1.md；cyan_city_H15→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H15.png；white_60_H21→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H21.png；white_s_S05→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S05.png；white_s_S07→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S07.png；white_60_H27→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H27.png；cyan_border_N21→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N21.png；cyan_s_S16→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S16.png；cyan_city_N07→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N07.png；md_sum_5→黎黎隆项目/03_角色/角色库/04_线B_60池/黎黎隆_角色头像总文件_按地方_v0.1.md；white_60_H18→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H18.png；white_s_S02→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S02.png；white_ch_NPC01→黎黎隆项目/03_角色/角色库/02_H3专用角色库/NPC-01_待命名披肩居民_H3.md；white_s_S03→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S03.png；white_60_H08→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H08.png；white_60_H20→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H20.png；cyan_city_N10→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N10.png；cyan_city_N03→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N03.png；cyan_city_H06→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H06.png；cyan_city_H07→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H07.png；cyan_border_H11→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H11.png；cyan_border_N16→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N16.png；white_s_S13→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S13.png；white_60_H12→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H12.png；white_60_H14→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H14.png；white_60_N15→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N15.png；cyan_border_N24→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N24.png；cyan_border_N29→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N29.png；white_s_S15→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S15.png；white_60_H28→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H28.png；white_60_H16→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H16.png；white_s_S14→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S14.png；white_ch_CH012→黎黎隆项目/03_角色/角色库/01_角色卡/CH-012_夜渡摆渡员.md；white_s_S01→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S01.png；white_60_H01→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H01.png；md_white_0→黎黎隆项目/自由意志世界观/10_角色/白桶_角色行.md；white_s_S18→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S18.png；cyan_city_N09→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N09.png；cyan_city_N11→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N11.png；cyan_city_N13→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N13.png；cyan_city_H03→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H03.png；cyan_city_N02→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N02.png；cyan_city_N04→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N04.png；cyan_city_H02→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H02.png；cyan_border_H13→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H13.png；pink_ch_CH006→黎黎隆项目/03_角色/角色库/01_角色卡/CH-006_奇美拉.md；md_red_0→黎黎隆项目/自由意志世界观/10_角色/红桶_角色行.md；red_60_N26→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N26.png；red_60_N30→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N30.png；red_60_N17→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N17.png；pink_60_H24→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H24.png；pink_ch_CH010→黎黎隆项目/03_角色/角色库/01_角色卡/CH-010_潮膜采集员.md；red_60_H05→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H05.png；red_o2_CH007→黎黎隆项目/03_角色/角色库/01_角色卡/CH-007_小和尚.md；red_o4_ZY02→黎黎隆项目/自由意志世界观/10_角色/H02_自由意志船员_航迹手_v0.1.md；pink_60_H30→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H30.png；pink_60_N20→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N20.png；red_60_H26→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H26.png；red_60_H25→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H25.png；red_60_H29→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H29.png；red_60_N14→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N14.png；pink_60_H22→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H22.png；red_o3_S12→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S12.png；red_o2_ZY04→黎黎隆项目/自由意志世界观/10_角色/ZY04_苦修僧人_无名者_v0.1.md；red_60_N01→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N01.png；pink_ch_CH003→黎黎隆项目/03_角色/角色库/01_角色卡/CH-003_逃票魔法学徒.md；pink_60_N25→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N25.png；pink_60_N18→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N18.png；md_pink_0→黎黎隆项目/自由意志世界观/10_角色/粉桶_角色行.md；pink_60_N22→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N22.png；pink_60_H10→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H10.png；red_o4_CH001→黎黎隆项目/03_角色/角色库/01_角色卡/CH-001_澈.md；red_o4_S09→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S09.png；pink_60_N28→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N28.png；pink_60_N08→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N08.png；red_o4_CH005→黎黎隆项目/03_角色/角色库/01_角色卡/CH-005_黎黎.md；red_o4_CH013→黎黎隆项目/03_角色/角色库/02_H3专用角色库/CH-013_冒险者_H3.md；red_o4_S11→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S11.png；a8056ee83ed10755→方/07_素材图/临时截图/Pasted image 20260928225152.png；07d3660e96329bbd→方/07_素材图/临时截图/Pasted image 20260928225207.png；9d87b0e13e0cabe5→方/07_素材图/临时截图/Pasted image 20260928225214.png；7ac6846c16e629d1→方/07_素材图/临时截图/Pasted image 20260928224927.png；5a8c48e25e60c023→方/07_素材图/临时截图/Pasted image 20260928224838.png；c9cab6814e1bc480→方/07_素材图/临时截图/Pasted image 20260928224842.png；body_templates_01_notes→黎黎隆项目/03_角色/角色库/体型模板_十元体型发散/01_模板_16格_观察记录.md；body_templates_01_scope→黎黎隆项目/03_角色/角色库/体型模板_十元体型发散/00_体型模板_十元体型发散_说明.md；body_templates_01_img→黎黎隆项目/03_角色/角色库/体型模板_十元体型发散/体型模板_01_男女体型十元发散_16格_CANDIDATE.png；md_red_1→黎黎隆项目/自由意志世界观/10_角色/红粉跑卡说明_20260928.md；md_pink_1→黎黎隆项目/自由意志世界观/10_角色/粉桶_60池角色行.md；md_red_2→黎黎隆项目/自由意志世界观/09_红桶组织划分_v0.1.md；red4_H05→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/H05_四宫格候选.png；red4_H25→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/H25_四宫格候选.png；red4_H26→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/H26_四宫格候选.png；red4_H29→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/H29_四宫格候选.png；red4_N01→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/N01_四宫格候选.png；red4_N14→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/N14_四宫格候选.png；red4_N17→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/N17_四宫格候选.png；red4_N26→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/N26_四宫格候选.png；red4_N30→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/N30_四宫格候选.png；red4_S06→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/S06_四宫格候选.png；red4_S09→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/S09_四宫格候选.png；red4_S11→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/S11_四宫格候选.png；red4_S12→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/S12_四宫格候选.png；red4_idx→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/00_候选索引.md。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: grp_body_templates_01、grp_red4_20260928。

### `黎黎隆项目/03_角色/角色库/07_工具/角色总Canvas.backup_20260929_0008.canvas`
- blob `f200cf5bbb222217fef99a13b775802fb1ec0ccf`; 182节点/6边；types{group:3,file:140,text:39}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `grp_body_templates_01`、`black_m_H23`、`black_m_N19`、`black_m_N27`、`cyan_s_S04`、`cyan_s_S08`、`cyan_ch_CH008`、`cyan_s_S19`、`cyan_ch_CH009`、`cyan_ch_CH011`、`cyan_s_S10`、`cyan_ch_CH004`、`cyan_s_S17`、`black_m_CH002`、`black_m_H17`、`black_m_H19`、`md_black_0`、`cyan_city_N06`、`md_cyan_0`、`cyan_city_H04`、`cyan_city_N05`、`cyan_ch_h`、`cyan_s_h`、`cyan_h`、`black_h`、`black_m_h`、`core`、`tool_h`、`tool3`、`tool4`、`cyan_city_H09`、`tool5`、`md_sum_0`、`pink_60_h`、`tool1`、`tool2`、`md_sums_h`、`md_sum_1`、`md_sum_2`、`md_sum_3`、`md_sum_4`、`cyan_city_H15`、`white_60_H21`、`white_s_S05`、`white_s_S07`、`white_60_H27`、`cyan_border_N21`、`cyan_s_S16`、`cyan_city_N07`、`md_sum_5`、`white_60_H18`、`white_s_S02`、`white_ch_NPC01`、`white_s_S03`、`white_60_H08`、`white_60_H20`、`cyan_city_N10`、`cyan_city_N03`、`red_o3_h`、`red_o2_h`、`red_60_h`、`cyan_city_H06`、`cyan_city_H07`、`cyan_border_H11`、`cyan_border_N16`、`white_s_S13`、`white_60_H12`、`white_60_H14`、`white_60_N15`、`cyan_border_N24`、`cyan_border_N29`、`white_ch_h`、`white_s_S15`、`white_60_H28`、`white_60_H16`、`white_s_S14`、`white_s_h`、`white_60_h`、`white_ch_CH012`、`white_s_S01`、`white_60_H01`、`md_white_0`、`white_s_S18`、`cyan_city_N09`、`cyan_city_N11`、`cyan_city_N13`、`cyan_city_H03`、`cyan_city_N02`、`cyan_city_N04`、`cyan_city_h`、`white_h`、`cyan_city_H02`、`cyan_border_H13`、`pink_ch_CH006`、`md_red_0`、`red_60_N26`、`red_60_N30`、`red_60_N17`、`pink_60_H24`、`pink_ch_CH010`、`cyan_border_h`、`red_60_H05`、`red_o2_CH007`、`red_o4_ZY02`、`pink_60_H30`、`pink_60_N20`、`red_60_H26`、`red_60_H25`、`red_60_H29`、`red_60_N14`、`pink_60_H22`、`red_o3_S12`、`red_o2_ZY04`、`red_60_N01`、`pink_ch_CH003`、`pink_60_N25`、`pink_60_N18`、`md_pink_0`、`pink_h`、`pink_60_N22`、`pink_60_H10`、`red_o4_CH001`、`red_o4_S09`、`pink_60_N28`、`pink_ch_h`、`pink_60_N08`、`red_o4_CH005`、`red_o4_CH013`、`red_h`、`red_o4_h`、`red_o4_S11`、`a8056ee83ed10755`、`07d3660e96329bbd`、`9d87b0e13e0cabe5`、`7ac6846c16e629d1`、`body_templates_01_rule`、`5a8c48e25e60c023`、`c9cab6814e1bc480`、`body_templates_01_notes`、`body_templates_01_scope`、`body_templates_01_title`、`body_templates_01_img`、`md_red_1`、`md_pink_1`、`md_red_2`、`red4_h`、`red4_H05`、`red4_H25`、`red4_H26`、`red4_H29`、`red4_N01`、`red4_N14`、`red4_N17`、`red4_N26`、`red4_N30`、`red4_S06`、`red4_S09`、`red4_S11`、`red4_S12`、`red4_idx`、`red4_lbl_H05`、`red4_lbl_H25`、`red4_lbl_H26`、`red4_lbl_H29`、`red4_lbl_N01`、`red4_lbl_N14`、`red4_lbl_N17`、`red4_lbl_N26`、`red4_lbl_N30`、`red4_lbl_S06`、`red4_lbl_S09`、`red4_lbl_S11`、`red4_lbl_S12`、`grp_red4_20260928`、`yt_obs_grp`、`yt_obs_h`、`yt_obs_set`、`yt_obs_s02`、`yt_obs_imgA`、`yt_obs_imgB`、`yt_obs_vidA`、`yt_obs_vidB`.
- V4 edges: `e_red_h:core>red_h`、`e_pink_h:core>pink_h`、`e_cyan_h:core>cyan_h`、`e_white_h:core>white_h`、`e_black_h:core>black_h`、`e_tool:core>tool_h`.
- File refs: black_m_H23→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H23.png；black_m_N19→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N19.png；black_m_N27→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N27.png；cyan_s_S04→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S04.png；cyan_s_S08→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S08.png；cyan_ch_CH008→黎黎隆项目/03_角色/角色库/01_角色卡/CH-008_裂缝听者.md；cyan_s_S19→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S19.png；cyan_ch_CH009→黎黎隆项目/03_角色/角色库/01_角色卡/CH-009_旧轨引路员.md；cyan_ch_CH011→黎黎隆项目/03_角色/角色库/01_角色卡/CH-011_壳缝检修员.md；cyan_s_S10→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S10.png；cyan_ch_CH004→黎黎隆项目/03_角色/角色库/01_角色卡/CH-004_大叔.md；cyan_s_S17→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S17.png；black_m_CH002→黎黎隆项目/03_角色/角色库/01_角色卡/CH-002_洛维恩.md；black_m_H17→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H17.png；black_m_H19→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H19.png；md_black_0→黎黎隆项目/自由意志世界观/10_角色/黑桶_角色行.md；cyan_city_N06→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N06.png；md_cyan_0→黎黎隆项目/自由意志世界观/10_角色/青桶_角色行.md；cyan_city_H04→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H04.png；cyan_city_N05→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N05.png；tool3→黎黎隆项目/03_角色/角色库/07_工具/角色画风版本记录.md；tool4→黎黎隆项目/03_角色/角色库/07_工具/批量跑任务书_v1.0.md；cyan_city_H09→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H09.png；tool5→黎黎隆项目/自由意志世界观/10_角色/全桶跑卡说明_20260928.md；md_sum_0→黎黎隆项目/03_角色/角色库/03_线A_S卡19人/02_线A_独立探索19人.md；tool1→黎黎隆项目/03_角色/角色库/00_角色总索引.md；tool2→黎黎隆项目/03_角色/角色库/07_工具/角色卡模板.md；md_sum_1→黎黎隆项目/03_角色/角色库/03_线A_S卡19人/03_19位外貌因果与主十元候选.md；md_sum_2→黎黎隆项目/03_角色/角色库/03_线A_S卡19人/三轮挑选排序与裁切目录.md；md_sum_3→黎黎隆项目/03_角色/角色库/04_线B_60池/03_线B_融合60人.md；md_sum_4→黎黎隆项目/03_角色/角色库/04_线B_60池/黎黎隆角色编号总表_v0.1.md；cyan_city_H15→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H15.png；white_60_H21→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H21.png；white_s_S05→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S05.png；white_s_S07→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S07.png；white_60_H27→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H27.png；cyan_border_N21→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N21.png；cyan_s_S16→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S16.png；cyan_city_N07→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N07.png；md_sum_5→黎黎隆项目/03_角色/角色库/04_线B_60池/黎黎隆_角色头像总文件_按地方_v0.1.md；white_60_H18→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H18.png；white_s_S02→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S02.png；white_ch_NPC01→黎黎隆项目/03_角色/角色库/02_H3专用角色库/NPC-01_待命名披肩居民_H3.md；white_s_S03→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S03.png；white_60_H08→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H08.png；white_60_H20→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H20.png；cyan_city_N10→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N10.png；cyan_city_N03→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N03.png；cyan_city_H06→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H06.png；cyan_city_H07→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H07.png；cyan_border_H11→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H11.png；cyan_border_N16→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N16.png；white_s_S13→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S13.png；white_60_H12→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H12.png；white_60_H14→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H14.png；white_60_N15→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N15.png；cyan_border_N24→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N24.png；cyan_border_N29→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N29.png；white_s_S15→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S15.png；white_60_H28→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H28.png；white_60_H16→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H16.png；white_s_S14→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S14.png；white_ch_CH012→黎黎隆项目/03_角色/角色库/01_角色卡/CH-012_夜渡摆渡员.md；white_s_S01→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S01.png；white_60_H01→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H01.png；md_white_0→黎黎隆项目/自由意志世界观/10_角色/白桶_角色行.md；white_s_S18→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S18.png；cyan_city_N09→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N09.png；cyan_city_N11→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N11.png；cyan_city_N13→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N13.png；cyan_city_H03→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H03.png；cyan_city_N02→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N02.png；cyan_city_N04→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N04.png；cyan_city_H02→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H02.png；cyan_border_H13→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H13.png；pink_ch_CH006→黎黎隆项目/03_角色/角色库/01_角色卡/CH-006_奇美拉.md；md_red_0→黎黎隆项目/自由意志世界观/10_角色/红桶_角色行.md；red_60_N26→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N26.png；red_60_N30→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N30.png；red_60_N17→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N17.png；pink_60_H24→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H24.png；pink_ch_CH010→黎黎隆项目/03_角色/角色库/01_角色卡/CH-010_潮膜采集员.md；red_60_H05→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H05.png；red_o2_CH007→黎黎隆项目/03_角色/角色库/01_角色卡/CH-007_小和尚.md；red_o4_ZY02→黎黎隆项目/自由意志世界观/10_角色/H02_自由意志船员_航迹手_v0.1.md；pink_60_H30→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H30.png；pink_60_N20→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N20.png；red_60_H26→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H26.png；red_60_H25→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H25.png；red_60_H29→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H29.png；red_60_N14→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N14.png；pink_60_H22→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H22.png；red_o3_S12→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S12.png；red_o2_ZY04→黎黎隆项目/自由意志世界观/10_角色/ZY04_苦修僧人_无名者_v0.1.md；red_60_N01→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N01.png；pink_ch_CH003→黎黎隆项目/03_角色/角色库/01_角色卡/CH-003_逃票魔法学徒.md；pink_60_N25→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N25.png；pink_60_N18→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N18.png；md_pink_0→黎黎隆项目/自由意志世界观/10_角色/粉桶_角色行.md；pink_60_N22→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N22.png；pink_60_H10→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H10.png；red_o4_CH001→黎黎隆项目/03_角色/角色库/01_角色卡/CH-001_澈.md；red_o4_S09→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S09.png；pink_60_N28→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N28.png；pink_60_N08→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N08.png；red_o4_CH005→黎黎隆项目/03_角色/角色库/01_角色卡/CH-005_黎黎.md；red_o4_CH013→黎黎隆项目/03_角色/角色库/02_H3专用角色库/CH-013_冒险者_H3.md；red_o4_S11→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S11.png；a8056ee83ed10755→方/07_素材图/临时截图/Pasted image 20260928225152.png；07d3660e96329bbd→方/07_素材图/临时截图/Pasted image 20260928225207.png；9d87b0e13e0cabe5→方/07_素材图/临时截图/Pasted image 20260928225214.png；7ac6846c16e629d1→方/07_素材图/临时截图/Pasted image 20260928224927.png；5a8c48e25e60c023→方/07_素材图/临时截图/Pasted image 20260928224838.png；c9cab6814e1bc480→方/07_素材图/临时截图/Pasted image 20260928224842.png；body_templates_01_notes→黎黎隆项目/03_角色/角色库/体型模板_十元体型发散/01_模板_16格_观察记录.md；body_templates_01_scope→黎黎隆项目/03_角色/角色库/体型模板_十元体型发散/00_体型模板_十元体型发散_说明.md；body_templates_01_img→黎黎隆项目/03_角色/角色库/体型模板_十元体型发散/体型模板_01_男女体型十元发散_16格_CANDIDATE.png；md_red_1→黎黎隆项目/自由意志世界观/10_角色/红粉跑卡说明_20260928.md；md_pink_1→黎黎隆项目/自由意志世界观/10_角色/粉桶_60池角色行.md；md_red_2→黎黎隆项目/自由意志世界观/09_红桶组织划分_v0.1.md；red4_H05→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/H05_四宫格候选.png；red4_H25→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/H25_四宫格候选.png；red4_H26→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/H26_四宫格候选.png；red4_H29→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/H29_四宫格候选.png；red4_N01→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/N01_四宫格候选.png；red4_N14→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/N14_四宫格候选.png；red4_N17→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/N17_四宫格候选.png；red4_N26→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/N26_四宫格候选.png；red4_N30→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/N30_四宫格候选.png；red4_S06→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/S06_四宫格候选.png；red4_S09→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/S09_四宫格候选.png；red4_S11→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/S11_四宫格候选.png；red4_S12→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/S12_四宫格候选.png；red4_idx→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/00_候选索引.md；yt_obs_set→黎黎隆项目/03_角色/22_NEW_CANDIDATES/遗蜕观测者_20260928/00_设定卡_遗蜕观测者.md；yt_obs_s02→黎黎隆项目/03_角色/22_NEW_CANDIDATES/遗蜕观测者_20260928/01_S02_肋骨村_分镜与H3提示词.md；yt_obs_imgA→黎黎隆项目/03_角色/22_NEW_CANDIDATES/遗蜕观测者_20260928/遗蜕观测者_设定图A_黑发拆袖版.jpg；yt_obs_imgB→黎黎隆项目/03_角色/22_NEW_CANDIDATES/遗蜕观测者_20260928/遗蜕观测者_设定图B_白发兜帽版.jpg；yt_obs_vidA→黎黎隆项目/03_角色/22_NEW_CANDIDATES/遗蜕观测者_20260928/S02_肋骨村_魅力视频_vA.mp4；yt_obs_vidB→黎黎隆项目/03_角色/22_NEW_CANDIDATES/遗蜕观测者_20260928/S02_肋骨村_魅力视频_vB.mp4。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: grp_body_templates_01、grp_red4_20260928、yt_obs_grp。

### `黎黎隆项目/03_角色/角色库/07_工具/角色总Canvas.backup_20260929_0240.canvas`
- blob `b328486b6f500e505fbb51e47ff83422ca477aa0`; 184节点/6边；types{group:3,file:142,text:39}; integrity{dupNode=[],dupEdge=[],dangling=[]}.
- V4 IDs: `grp_red4_20260928`、`grp_body_templates_01`、`yt_obs_grp`、`cyan_s_S04`、`cyan_s_S19`、`cyan_ch_CH009`、`cyan_ch_CH011`、`cyan_city_H15`、`cyan_border_N21`、`cyan_city_H07`、`cyan_border_N16`、`cyan_border_N24`、`cyan_city_N02`、`cyan_s_S08`、`cyan_ch_CH008`、`cyan_s_S10`、`cyan_ch_CH004`、`cyan_s_S17`、`black_m_CH002`、`black_m_H17`、`black_m_H19`、`cyan_city_H06`、`cyan_border_H11`、`cyan_ch_h`、`cyan_s_h`、`cyan_h`、`black_h`、`black_m_h`、`cyan_s_S16`、`cyan_city_h`、`cyan_city_H02`、`cyan_border_H13`、`cyan_border_h`、`core`、`tool_h`、`tool3`、`tool4`、`md_sum_0`、`tool1`、`tool2`、`md_sums_h`、`md_sum_1`、`md_white_0`、`md_sum_2`、`md_sum_3`、`md_sum_4`、`md_sum_5`、`white_60_H18`、`white_60_H12`、`white_60_H14`、`white_60_N15`、`white_s_S15`、`white_60_H16`、`white_60_H21`、`white_s_S05`、`white_s_S07`、`white_60_H27`、`white_s_S02`、`white_ch_NPC01`、`white_s_S13`、`white_60_H28`、`white_s_S14`、`white_s_S18`、`white_s_S03`、`white_60_H08`、`white_60_H20`、`white_ch_h`、`white_s_h`、`white_60_h`、`white_ch_CH012`、`white_s_S01`、`white_60_H01`、`white_h`、`cyan_city_N06`、`md_cyan_0`、`cyan_city_H04`、`cyan_city_N05`、`cyan_city_H09`、`cyan_city_N03`、`red_o3_h`、`red_o2_h`、`red_60_h`、`red_o4_h`、`black_m_H23`、`md_black_0`、`cyan_city_N07`、`cyan_city_N10`、`cyan_border_N29`、`cyan_city_N09`、`cyan_city_N11`、`cyan_city_N13`、`cyan_city_H03`、`cyan_city_N04`、`black_m_N19`、`black_m_N27`、`body_templates_01_rule`、`5a8c48e25e60c023`、`c9cab6814e1bc480`、`body_templates_01_notes`、`body_templates_01_scope`、`body_templates_01_title`、`body_templates_01_img`、`red_60_N26`、`red_60_N30`、`red_60_N17`、`red_60_H05`、`red_o2_CH007`、`red_60_H26`、`a8056ee83ed10755`、`07d3660e96329bbd`、`9d87b0e13e0cabe5`、`red4_h`、`red_60_H25`、`red_60_H29`、`red_60_N14`、`red_o3_S12`、`red_o2_ZY04`、`red_60_N01`、`red_o4_CH001`、`red_o4_CH005`、`red_o4_CH013`、`md_red_1`、`md_red_0`、`red_o4_ZY02`、`pink_60_N25`、`pink_60_N18`、`red_o4_S09`、`red_h`、`red_o4_S11`、`md_pink_1`、`md_red_2`、`pink_60_h`、`pink_ch_CH006`、`pink_ch_CH010`、`pink_60_H22`、`pink_ch_CH003`、`pink_60_N22`、`pink_60_H10`、`pink_60_N28`、`pink_ch_h`、`pink_60_N08`、`pink_60_H24`、`pink_60_H30`、`pink_60_N20`、`md_pink_0`、`pink_h`、`yt_obs_h`、`yt_obs_set`、`pink_ch_CH014`、`pink_ch_CH014_img`、`tool5`、`red4_S12`、`red4_idx`、`red4_lbl_N14`、`red4_lbl_N17`、`yt_obs_s02`、`yt_obs_imgA`、`yt_obs_imgB`、`yt_obs_vidA`、`yt_obs_vidB`、`red4_N26`、`red4_N30`、`red4_S06`、`red4_S09`、`red4_S11`、`red4_lbl_H29`、`red4_lbl_N01`、`red4_lbl_S09`、`red4_lbl_S11`、`red4_lbl_S12`、`red4_H05`、`red4_H25`、`red4_H26`、`red4_H29`、`red4_lbl_H05`、`red4_lbl_H25`、`red4_lbl_H26`、`red4_lbl_N26`、`red4_lbl_N30`、`red4_lbl_S06`、`red4_N01`、`red4_N14`、`red4_N17`、`7ac6846c16e629d1`.
- V4 edges: `e_red_h:core>red_h`、`e_pink_h:core>pink_h`、`e_cyan_h:core>cyan_h`、`e_white_h:core>white_h`、`e_black_h:core>black_h`、`e_tool:core>tool_h`.
- File refs: cyan_s_S04→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S04.png；cyan_s_S19→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S19.png；cyan_ch_CH009→黎黎隆项目/03_角色/角色库/01_角色卡/CH-009_旧轨引路员.md；cyan_ch_CH011→黎黎隆项目/03_角色/角色库/01_角色卡/CH-011_壳缝检修员.md；cyan_city_H15→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H15.png；cyan_border_N21→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N21.png；cyan_city_H07→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H07.png；cyan_border_N16→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N16.png；cyan_border_N24→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N24.png；cyan_city_N02→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N02.png；cyan_s_S08→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S08.png；cyan_ch_CH008→黎黎隆项目/03_角色/角色库/01_角色卡/CH-008_裂缝听者.md；cyan_s_S10→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S10.png；cyan_ch_CH004→黎黎隆项目/03_角色/角色库/01_角色卡/CH-004_大叔.md；cyan_s_S17→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S17.png；black_m_CH002→黎黎隆项目/03_角色/角色库/01_角色卡/CH-002_洛维恩.md；black_m_H17→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H17.png；black_m_H19→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H19.png；cyan_city_H06→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H06.png；cyan_border_H11→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H11.png；cyan_s_S16→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S16.png；cyan_city_H02→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H02.png；cyan_border_H13→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H13.png；tool3→黎黎隆项目/03_角色/角色库/07_工具/角色画风版本记录.md；tool4→黎黎隆项目/03_角色/角色库/07_工具/批量跑任务书_v1.0.md；md_sum_0→黎黎隆项目/03_角色/角色库/03_线A_S卡19人/02_线A_独立探索19人.md；tool1→黎黎隆项目/03_角色/角色库/00_角色总索引.md；tool2→黎黎隆项目/03_角色/角色库/07_工具/角色卡模板.md；md_sum_1→黎黎隆项目/03_角色/角色库/03_线A_S卡19人/03_19位外貌因果与主十元候选.md；md_white_0→黎黎隆项目/自由意志世界观/10_角色/白桶_角色行.md；md_sum_2→黎黎隆项目/03_角色/角色库/03_线A_S卡19人/三轮挑选排序与裁切目录.md；md_sum_3→黎黎隆项目/03_角色/角色库/04_线B_60池/03_线B_融合60人.md；md_sum_4→黎黎隆项目/03_角色/角色库/04_线B_60池/黎黎隆角色编号总表_v0.1.md；md_sum_5→黎黎隆项目/03_角色/角色库/04_线B_60池/黎黎隆_角色头像总文件_按地方_v0.1.md；white_60_H18→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H18.png；white_60_H12→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H12.png；white_60_H14→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H14.png；white_60_N15→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N15.png；white_s_S15→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S15.png；white_60_H16→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H16.png；white_60_H21→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H21.png；white_s_S05→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S05.png；white_s_S07→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S07.png；white_60_H27→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H27.png；white_s_S02→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S02.png；white_ch_NPC01→黎黎隆项目/03_角色/角色库/02_H3专用角色库/NPC-01_待命名披肩居民_H3.md；white_s_S13→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S13.png；white_60_H28→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H28.png；white_s_S14→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S14.png；white_s_S18→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S18.png；white_s_S03→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S03.png；white_60_H08→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H08.png；white_60_H20→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H20.png；white_ch_CH012→黎黎隆项目/03_角色/角色库/01_角色卡/CH-012_夜渡摆渡员.md；white_s_S01→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S01.png；white_60_H01→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H01.png；cyan_city_N06→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N06.png；md_cyan_0→黎黎隆项目/自由意志世界观/10_角色/青桶_角色行.md；cyan_city_H04→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H04.png；cyan_city_N05→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N05.png；cyan_city_H09→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H09.png；cyan_city_N03→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N03.png；black_m_H23→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H23.png；md_black_0→黎黎隆项目/自由意志世界观/10_角色/黑桶_角色行.md；cyan_city_N07→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N07.png；cyan_city_N10→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N10.png；cyan_border_N29→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N29.png；cyan_city_N09→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N09.png；cyan_city_N11→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N11.png；cyan_city_N13→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N13.png；cyan_city_H03→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H03.png；cyan_city_N04→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N04.png；black_m_N19→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N19.png；black_m_N27→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N27.png；5a8c48e25e60c023→方/07_素材图/临时截图/Pasted image 20260928224838.png；c9cab6814e1bc480→方/07_素材图/临时截图/Pasted image 20260928224842.png；body_templates_01_notes→黎黎隆项目/03_角色/角色库/体型模板_十元体型发散/01_模板_16格_观察记录.md；body_templates_01_scope→黎黎隆项目/03_角色/角色库/体型模板_十元体型发散/00_体型模板_十元体型发散_说明.md；body_templates_01_img→黎黎隆项目/03_角色/角色库/体型模板_十元体型发散/体型模板_01_男女体型十元发散_16格_CANDIDATE.png；red_60_N26→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N26.png；red_60_N30→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N30.png；red_60_N17→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N17.png；red_60_H05→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H05.png；red_o2_CH007→黎黎隆项目/03_角色/角色库/01_角色卡/CH-007_小和尚.md；red_60_H26→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H26.png；a8056ee83ed10755→方/07_素材图/临时截图/Pasted image 20260928225152.png；07d3660e96329bbd→方/07_素材图/临时截图/Pasted image 20260928225207.png；9d87b0e13e0cabe5→方/07_素材图/临时截图/Pasted image 20260928225214.png；red_60_H25→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H25.png；red_60_H29→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H29.png；red_60_N14→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N14.png；red_o3_S12→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S12.png；red_o2_ZY04→黎黎隆项目/自由意志世界观/10_角色/ZY04_苦修僧人_无名者_v0.1.md；red_60_N01→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N01.png；red_o4_CH001→黎黎隆项目/03_角色/角色库/01_角色卡/CH-001_澈.md；red_o4_CH005→黎黎隆项目/03_角色/角色库/01_角色卡/CH-005_黎黎.md；red_o4_CH013→黎黎隆项目/03_角色/角色库/02_H3专用角色库/CH-013_冒险者_H3.md；md_red_1→黎黎隆项目/自由意志世界观/10_角色/红粉跑卡说明_20260928.md；md_red_0→黎黎隆项目/自由意志世界观/10_角色/红桶_角色行.md；red_o4_ZY02→黎黎隆项目/自由意志世界观/10_角色/H02_自由意志船员_航迹手_v0.1.md；pink_60_N25→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N25.png；pink_60_N18→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N18.png；red_o4_S09→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S09.png；red_o4_S11→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/S11.png；md_pink_1→黎黎隆项目/自由意志世界观/10_角色/粉桶_60池角色行.md；md_red_2→黎黎隆项目/自由意志世界观/09_红桶组织划分_v0.1.md；pink_ch_CH006→黎黎隆项目/03_角色/角色库/01_角色卡/CH-006_奇美拉.md；pink_ch_CH010→黎黎隆项目/03_角色/角色库/01_角色卡/CH-010_潮膜采集员.md；pink_60_H22→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H22.png；pink_ch_CH003→黎黎隆项目/03_角色/角色库/01_角色卡/CH-003_逃票魔法学徒.md；pink_60_N22→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N22.png；pink_60_H10→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H10.png；pink_60_N28→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N28.png；pink_60_N08→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N08.png；pink_60_H24→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H24.png；pink_60_H30→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/H30.png；pink_60_N20→黎黎隆项目/03_角色/角色库/05_头像与高清素材/头像切片79/N20.png；md_pink_0→黎黎隆项目/自由意志世界观/10_角色/粉桶_角色行.md；yt_obs_set→黎黎隆项目/03_角色/22_NEW_CANDIDATES/遗蜕观测者_20260928/00_设定卡_遗蜕观测者.md；pink_ch_CH014→黎黎隆项目/03_角色/角色库/01_角色卡/CH-014_遗蜕观测者.md；pink_ch_CH014_img→黎黎隆项目/03_角色/22_NEW_CANDIDATES/遗蜕观测者_20260928/遗蜕观测者_设定图A_黑发拆袖版.jpg；tool5→黎黎隆项目/自由意志世界观/10_角色/全桶跑卡说明_20260928.md；red4_S12→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/S12_四宫格候选.png；red4_idx→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/00_候选索引.md；yt_obs_s02→黎黎隆项目/03_角色/22_NEW_CANDIDATES/遗蜕观测者_20260928/01_S02_肋骨村_分镜与H3提示词.md；yt_obs_imgA→黎黎隆项目/03_角色/22_NEW_CANDIDATES/遗蜕观测者_20260928/遗蜕观测者_设定图A_黑发拆袖版.jpg；yt_obs_imgB→黎黎隆项目/03_角色/22_NEW_CANDIDATES/遗蜕观测者_20260928/遗蜕观测者_设定图B_白发兜帽版.jpg；yt_obs_vidA→黎黎隆项目/03_角色/22_NEW_CANDIDATES/遗蜕观测者_20260928/S02_肋骨村_魅力视频_vA.mp4；yt_obs_vidB→黎黎隆项目/03_角色/22_NEW_CANDIDATES/遗蜕观测者_20260928/S02_肋骨村_魅力视频_vB.mp4；red4_N26→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/N26_四宫格候选.png；red4_N30→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/N30_四宫格候选.png；red4_S06→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/S06_四宫格候选.png；red4_S09→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/S09_四宫格候选.png；red4_S11→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/S11_四宫格候选.png；red4_H05→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/H05_四宫格候选.png；red4_H25→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/H25_四宫格候选.png；red4_H26→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/H26_四宫格候选.png；red4_H29→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/H29_四宫格候选.png；red4_N01→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/N01_四宫格候选.png；red4_N14→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/N14_四宫格候选.png；red4_N17→黎黎隆项目/03_角色/角色库/红桶头像四宫格候选_20260928/N17_四宫格候选.png；7ac6846c16e629d1→方/07_素材图/临时截图/Pasted image 20260928224927.png。
- Wikilinks: 。
- Markdown refs: 。
- URLs: 。
- 原文工单引用（非归属裁决）: ；group IDs: grp_red4_20260928、grp_body_templates_01、yt_obs_grp。
<!-- CANVAS-V4-BATCH-A38-END -->