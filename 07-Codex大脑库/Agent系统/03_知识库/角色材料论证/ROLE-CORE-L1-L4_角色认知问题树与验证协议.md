<<<<<<< HEAD
---
type: character-cognition-problem-system
id: ROLE-CORE-L1-L4
owner: AG-11
reviewers: [AG-02, AG-09, AG-13, AG-14]
status: DESIGN_REGISTERED_VALIDATION_OPEN
authority: research-method-not-canon
updated: 2026-11-08
linear_issue: 674-330
source_methods:
  - 07-Codex大脑库/Agent系统/03_知识库/角色材料论证/README_角色十元判定_双主路与关系反推实验.md
  - 07-Codex大脑库/Agent系统/01_Agent库/AG-11_角色Agent.md
---

# ROLE-CORE-L1–L4｜角色认知问题系统（AG-11主责）

> **一句话：让角色代理不仅能解释“他是什么元”，还能独立验证“他为什么选择、怎样改变别人、为什么非他不可”。**
> 本文件是四个角色认知Z的唯一问题树与实验接口；**不取代**既有头像/视觉生产的 Z-ROLE-L1/L2/L3（Linear 674-280/282）、不新造AG-16、不重写 L2 生克补、五维主题或项目角色 Canon。

## 第一屏｜四个独立Z与证据回流

```text
角色认知系统 ROLE-CORE-L1–L4   【研究方法已登记｜四层实证尚未完成】
                     ┌───────────────────┬───────────────────┐
                     │  L1 角色本体       │  L2 角色选择       │
作者原稿/人物事实 ──→│  稳定主核/向往/状态 │  处境→选择→代价    │←── 早中晚事件及反例
                     │  AG-11 A/B主路    │  AG-11 行为实验    │
                     └─────────┬─────────┴─────────┬─────────┘
                               │ 角色候选与行为证据 │
                     ┌─────────▼─────────┬─────────▼─────────┐
                     │  L3 角色关系       │  L4 角色×主题      │
另一对象/制度及事件 ─→│  双对象有向动态关系 │  人物能否承担主题   │←── 五维主题独立分析
                     │  AG-13 / AG-02    │  AG-09 / AG-11    │
                     └─────────┬─────────┴─────────┬─────────┘
                               └─────────┬─────────┘
                                         ↓
                     反例/失配/主题反审 ──→ 返回对应L1/L2/L3/L4，
                     仅更新候选与证据；不得自动改人物主元或项目Canon。
```

### 独立Z，不是生产流水线
- 每层各有 `z_id, goal, local_xn_set, nx_gaps, hypotheses, input_evidence, counterevidence, authority_state, experiment_state, output_packet, done_condition, stop_condition, next`。
- 可从任何层进入：分析电影通常由行为/关系事件反推问题；原创可由主题提出选角约束，再让L1/L2独立审查。**证据可双向流动，裁决权不可互相顶替**。
- `ROLE-CORE-L1..L4` 是**认知研究层**；`Z-ROLE-L1/L2/L3` 是**视觉身份/多视图/世界Canon生产层**；头像域 `L1→L4` Problem State 编译层是第三套不同概念。所有输出都要带 `layer_namespace`，禁止混用。
- 不把本方法的设计完成、GitHub写入、Linear工单In Progress冒充准确率已证实或本地Agent已自动运行。

## L1｜角色本体 Z（AG-11；方法A/B主责）
**Z目标**：区分稳定主核、稳定副核、向往/缺口、情境状态、外在行为、他者投射、结局自认；能在盲于主题标签时给出可反驳的主元候选。

**子问题 / NX**
- RC-L1-01｜一段高频行为是稳定主元、策略手段，还是向往之元？（《千年女优》NX本体/ZX向往/Z追逐表象是已知纠错）
- RC-L1-02｜单核/双核/主副怎么判？哪些跨场反例足以推翻Top1？
- RC-L1-03｜十项独立相似度的评估标准能否跨角色稳定？缺材料必须null而非0。
- RC-L1-04｜“痛苦/最高代价/最难放弃的选择”的灵魂抽离测试能否区分最近邻十元？
- RC-L1-05｜主题、职业、外观、结局、观众感受是否污染了人物主核判断？

**局部XN**：先独立读事件；A十元逐项0–100或null与证据/反证；B早中晚至少3个可核选择及竞争者；C关系反推仅做候选收缩；灵魂抽离；最后才读AG-09主题反馈。

**DONE**：至少一个跨作品保留集的盲标角色集上，报告Top1/Top3一致率、错误族、无法判定率和反例；未达到时只能METHOD_READY / EVIDENCE_OPEN，不能宣称角色判定准确。

## L2｜角色行为 Z（AG-11主责，AG-01/AG-12仅按需生成剧本候选）
**Z目标**：从独立的角色本体候选、已知处境与损益约束，提出可观察的**选择预测**，而非事后编写套话。

**子问题 / NX**
- RC-L2-01｜同一十元在不同压力和代价下会发生哪些可区分的选择？十元不是唯一决定变量。
- RC-L2-02｜“想得到什么”与“绝不愿用什么代价换”分别如何约束选择？
- RC-L2-03｜相邻候选元对同一处境的预测是否具有可区分性？若结果一样，则此情境无诊断价值。
- RC-L2-04｜行动造成哪一个目标变量的前后变化？角色是否有自克、失败、反悔或选择转折？
- RC-L2-05｜预测失败应修正人物元、处境变量、关系信息还是解释规则，如何定位？

**局部XN**：封存人物已知事实、十元候选；在未看后续事件/用户裁决前预注册两个竞争预测，写出`situation, desire, prohibition, alternatives, cost, predicted_choice, predicted_changed_variable, failure_condition`。事后比对，明确“不可区分”选项。

**DONE**：至少3种不同处境、有盲测未来/未揭示选择或作者明确裁决，报告预测命中、不可区分和错误归因；仅能讲通一个角色过去行为不算预测通过。

## L3｜角色关系 Z（AG-13事件主审，AG-02关系门禁，AG-11只提供人格候选）
**Z目标**：从独立对象的选择与真实改变构成角色↔角色、角色↔组织/制度/物件的有向事件关系，并探索可复用构型的边界。

**子问题 / NX**
- RC-L3-01｜如何区分“角色配置/人数”和“关系拓扑”？双主角不自动等于双补。
- RC-L3-02｜A→B/B→A作用不对称时，如何保存方向、受影响变量与阶段？
- RC-L3-03｜生、克、补、自克、接力、转化、错位、回收哪些是已审机制、哪些仅故事观察词？
- RC-L3-04｜移除一人/一制度后，冲突是否还能发生？是补位，还是普通剧情协助？
- RC-L3-05｜关系类型总数和跨作品稳定性目前`UNKNOWN`；何种反例使候选类别被合并/拆开？

**局部XN**：双端点独立证据；事件`A, B, A_state, B_state, action, direction, changed_variable, before, after, cost, counterfactual`；AG-02审严格关系，不得由“人物NZ接力”直接推出“五维命运架桥”。

**DONE**：至少两部不同主题构型作品验证同一候选关系结构，另有一例有区别力的反例；否则只做开放标签，不填写“关系类型总数”。

## L4｜角色×主题 Z（AG-09独立主题，AG-11独立角色；AG-13核事件）
**Z目标**：证明角色的选择和关系实际承担五维主题的问题、代价及结算；帮助原创时从主题推出多套**竞争性角色方案**，而非把五维公式直接当人物人格。

**子问题 / NX**
- RC-L4-01｜主题主导、人物主导、两层一致或部分错位，如何靠事件而非语气区分？
- RC-L4-02｜三者、三角克、架桥是主题关系候选，为什么不会与人物关系构型一一对应？
- RC-L4-03｜同一主题能否由两套不同人物欲望与缺口配置成立？哪个选择不可替代？
- RC-L4-04｜角色表面目标失败时，是否实现内在价值或灵魂改变？结算元不得覆盖稳定主元。
- RC-L4-05｜删去人物关键选择/中介/主题边，哪一种删除真正让故事主问题塌陷？

**局部XN**：AG-11不读主题先出角色包；AG-09不读人物十元先出`theme_question, target_variable, pressure, ending_residue`；合流后至少比较两套角色方案，AG-13审事件链，写`theme_role_fit`与删除测试。AG-09反馈无权写`character_lock`。

**DONE**：至少两个不同作品/原创短案，能清晰区分主题与人物同构、支持、制约、错位并提供导致分类失败的事件证据；没有独立检验时只标H。

## 层间统一输入/输出（最小卡）
```yaml
case_id: ""
case_kind: FILM_ANALYSIS|ORIGINAL_CAST
layer_namespace: ROLE-CORE
z_id: RC-L1|RC-L2|RC-L3|RC-L4
character_id: ""
evidence: {F1_sources: [], F2_original_media: null, F3_human_feeling: null, author_input: []}
known: []
unknown: []
local_xn_set: []
nx_gaps: []
primary_candidate: null
secondary_candidate: null
aspiration_yuan: null
state_yuan: null
settlement_yuan: null
rival_explanations: []
counterexamples: []
independent_prediction: null
outcome_comparison: null
changed_variable: null
authority_state: RESEARCH_H|AUTHOR_INPUT|INDEPENDENT_EVIDENCE|UNKNOWN
experiment_state: METHOD_READY|EVIDENCE_OPEN|TEST_PENDING|PASS|PARTIAL|FAIL|BLOCKED
next_route: AG-11|AG-13|AG-02|AG-09|USER_REVIEW|STOP
done_evidence_refs: []
```

## 两个初始样本｜校准与创作必须分账

### RC-CAL-001｜《千年女优》：L1已知错误族回归测试
- 【USER既有判读】女主稳定NX，向往ZX，画家ZN；“持续追逐”表象曾被错误判成Z主。结尾由对他者的爱转为对追寻中自身的爱（具体证据仍需回片核）。
- 这是**已泄露答案的校准题**：只检查模型能否正确分层和提供反材料，`blind_holdout=false`，不计盲测准确率，不替代F2逐幕证据。
- 操作：在不改变既有作者判读的情况下，列3段早中晚行为、两个能混淆Z/NX的证据、一个抽离测试；`NEXT=NEEDS_F2_ORIGINAL_EVIDENCE`。
  - **R2 已执行（PARTIAL）**：三段事件扩为 M01–M06 六段并逐段标诊断力；结果：仅 M01（钥匙→赴满洲的启动源）能分开 NX 主与 Z 主，M02（母亲反对仍从影）在 F1 下不可区分必须计 null，M03/M04 无区分力，M06 为结算泄漏陷阱。H3（ZX 主）在现有材料下与 H1 不可区分。详见 CASE-CAL-001 卡。

### RC-CREATE-001｜Claire（《二手书店的时间信封》）：L2→L4原创候选
- 【USER既有构想】角色涉及XN/ZX；核心矛盾为“想被认可，却不愿踩着别人获胜”。**稳定主次十元及完整剧情不在本实验中自动锁定。**
- 【H 候选压力测试】团队创作比赛进入决审，规则允许以删去另一人署名换取个人晋级。设两条真正有代价的路线：A接受提议以获得认可；B公开拒绝并承担失去晋级机会的风险。
- 预测需要解释：当认可的渴望与“不愿踩人获胜”同时激活时，Claire会做何选择？她的选择是否只是口头道德姿态，还是留下可见损失？
- 【H 竞争解释】XN作为谨慎/约束、ZX作为争取和积极介入的解读都须回查现行十元正本，禁止按文字标签直接认定哪个主、哪个副。
- 【H 主题检验】AG-09独立审“时间克因果”的主题问题；此比赛事件是否真正改变主题变量？若只表现人物道德、未能与信封/时间条件构成必要因果，则`L4=FAIL_THEMATIC_COUPLING`，**不写进313剧本正本**。
- `status=CREATIVE_TEST_DESIGNED / USER_CANON_NOT_LOCKED`；本条不构成已执行用户故事选择或真实观众测试。
  - **R3 已执行（预注册）**：处境具体化为“删去 Iris 署名换取个人晋级”。三套预测：P1(XN 主导→提出并列署名/规则书面化)、P2(ZX 激活→当场对质逼评审回应)、P3(Z×ZN 冲突→先动摇再自我剥夺后被推回)。区分点=是否要求改规则、是否有自我剥夺阶段。**标签纠错**：准度卡下“想被认可”=Z、“不愿踩人”=ZN，工单的 XN/ZX 假设被推翻。L4 双版删卡：α 通用道德剧判 FAIL，β 挂旧信才成立。等作者裁决。

## 样本与错误族
- `CHAR-ERR-ASPIRATIONAL-TENYUAN`：把向往元、行动状态误写为稳定主元（《千年女优》）。
- `CHAR-ERR-THEME-LEAK`：先知道主题式子再倒推出人物十元。
- `CHAR-ERR-POSTHOC-CHOICE`：看过结局才写“预测”。
- `CHAR-ERR-RELATION-LOOP`：A/B两端未经独立验证却循环用补位证明彼此。
- `CHAR-ERR-VISUAL-CANON`：以视觉职业/服饰/颜色反推人格、组织或Canon。
- `CHAR-ERR-ROLE-FUNCTION`：把剧情功能/桥接承担直接当稳定人格。
- `CHAR-ERR-SETTLEMENT-LEAK`：把结局自认/结算元/临终领悟当作稳定主元证据（RC-CAL-001 M06 实例：用“我追逐的是那个追逐着的自己”证 ZX 主）。与 `CHAR-ERR-ASPIRATIONAL-TENYUAN` 同族两向：前者行为外观→主元，后者结局自认→主元，均跳过中段稳定层。操作判据：主元主张须在非结局、非主题高压、非类型套层的中段场景中找到≥2 次重复选择，否则只写 H。

## 有限执行与结束点
- **R1｜已设计**：唯一问题树、四层职责、状态与测试卡登记；不计算已验证成功数。
- **R2｜PARTIAL｜F2_BLOCKED｜AUTHOR_WAIVER_F1（2026-12-05）**：RC-CAL-001 材料校准已执行，见 [[07-Codex大脑库/Agent系统/03_知识库/角色材料论证/CASE-CAL-001_千年女优_千代子_L1材料校准]]。六段事件分级后仅 M01 有区分力，M02 不可区分、M03/M04 无区分力、M06 属结算泄漏；NX/Z/ZX 未裁决。**代理裁决**：不再等 F2 原片，本层降级为「作者判读登记 + 错误族产出」，**不计入校准证据**，不阻塞 330 结案。M01–M06 与三项 F2 清单保留为未来可补项。
- **R3｜DECIDED_PENDING_REVIEW（2026-12-05）**：RC-CREATE-001 预注册已封存并出代理裁决，见 [[07-Codex大脑库/Agent系统/03_知识库/角色材料论证/CASE-CREATE-001_Claire_L2预注册_L4删卡测试]]。**标签纠错**：工单假设“XN=谨慎/ZX=争取”与准度卡冲突，真实张力是 **Z（求认可）× ZN（不可让渡原则）**。**裁决 P3+β**：Claire 走「动摇→自我剥夺→被外部对手推回」，且 ZN 为**需激发的原则**而非自动生效（可证伪）；L4 取 β 时间耦合版，α 纯道德版判 `FAIL_THEMATIC_COUPLING`。**新增兼容性审计**：P3+β只保留为独立压力测试，不是313当前故事；Iris/删署名/Iris祖母旧信均标 `EXCLUDED_FROM_313`。313现行V4R2是Lucas竞赛入口↔Claire大学社交/求职入口及Lucas祖母五封音乐谱信。代理裁决仍等用户复核，不得写入313正本。
- **R4｜GATE_SPLIT｜HOLDOUT_RUN_DONE（2026-12-05）**：执行端能力属跨协议基建，**已迁出本单**，主入口 [[07-Codex大脑库/Agent系统/04_执行端/EXEC-ENDPOINT-000_执行端能力总控_三方边界]]（Linear 暂挂 674-276）。**判定员五轮全灭**（主元全错、`unknown` 全空、`confidence` 0.85–1.0）；**材料审计员可用**。8 条保留集已由**思考端**填毕并跑批（v2 prompt）：召回 **0.75**（≥0.60 ✓）、脚本误报 0.46（复核后真实误报约 **0.05**）、**弃权 5/5 = 1.00** ✓。污染检测 7/8 条 `recognized=false`。卡：[[07-Codex大脑库/Agent系统/03_知识库/角色材料论证/R4-HOLDOUT-001_跑批报告_v2]]、[[07-Codex大脑库/Agent系统/03_知识库/角色材料论证/R4-HOLDOUT-001_误报复核_20261205]]。**待作者裁定**：误报按路径 A（脚本指标+复核真实误报并存，推荐）还是路径 B（补全答案集重跑，须标注经反馈补全）。
- 每轮最多一个主案例；无新增证据即NO_OP；连续2轮无增量 STOP/REPLAN；不因此增加USER每日两项主任务。
- R2/R3/R4状态分别维护，不再用「R2–R4未跑」概括：R2=`PARTIAL`（F2待核，不计准确率）；R3=`DECIDED_PENDING_REVIEW`（等用户复核）；R4=`GATE_SPLIT`（直接判定模式失败，审计模式仅有单案例试验信号，尚未完成完整性/重复性/跨案例验收）。各层只有满足自身DONE条件才可PASS。
- 项目使用：角色人格研究通用于电影/原创；H3视觉资格仍按原`CHARACTER_H3_READY_PACKET`和USER审核，不受本文件“认知方法登记”影响。

## 正本权责与链接
- AG-11唯一岗位正文：[[07-Codex大脑库/Agent系统/01_Agent库/AG-11_角色Agent]]
- A/B/C与分层研究旧方法（保留，不复制）：[[07-Codex大脑库/Agent系统/03_知识库/角色材料论证/README_角色十元判定_双主路与关系反推实验]]
- L3 AG-13动态事件链 / AG-02严格机制审查：[[07-Codex大脑库/Agent系统/01_Agent库/AG-13_十元链Agent]]
- L4 AG-09五维主题反审：[[07-Codex大脑库/Agent系统/01_Agent库/AG-09_主题Agent]]
- 原视觉生产实验：Linear 674-280 / 674-282；项目视觉角色Canon/H3门禁仍属《黎黎隆》。
=======
---
type: character-cognition-problem-system
id: ROLE-CORE-L1-L4
owner: AG-11
reviewers: [AG-02, AG-09, AG-13, AG-14]
status: DESIGN_REGISTERED_VALIDATION_OPEN
authority: research-method-not-canon
updated: 2026-12-05
linear_issue: 674-330
source_methods:
  - 07-Codex大脑库/Agent系统/03_知识库/角色材料论证/README_角色十元判定_双主路与关系反推实验.md
  - 07-Codex大脑库/Agent系统/01_Agent库/AG-11_角色Agent.md
---

# ROLE-CORE-L1–L4｜角色认知问题系统（AG-11主责）

> **一句话：让角色代理不仅能解释“他是什么元”，还能独立验证“他为什么选择、怎样改变别人、为什么非他不可”。**
> 本文件是四个角色认知Z的唯一问题树与实验接口；**不取代**既有头像/视觉生产的 Z-ROLE-L1/L2/L3（Linear 674-280/282）、不新造AG-16、不重写 L2 生克补、五维主题或项目角色 Canon。

## 第一屏｜四个独立Z与证据回流

```text
角色认知系统 ROLE-CORE-L1–L4   【研究方法已登记｜四层实证尚未完成】
                     ┌───────────────────┬───────────────────┐
                     │  L1 角色本体       │  L2 角色选择       │
作者原稿/人物事实 ──→│  稳定主核/向往/状态 │  处境→选择→代价    │←── 早中晚事件及反例
                     │  AG-11 A/B主路    │  AG-11 行为实验    │
                     └─────────┬─────────┴─────────┬─────────┘
                               │ 角色候选与行为证据 │
                     ┌─────────▼─────────┬─────────▼─────────┐
                     │  L3 角色关系       │  L4 角色×主题      │
另一对象/制度及事件 ─→│  双对象有向动态关系 │  人物能否承担主题   │←── 五维主题独立分析
                     │  AG-13 / AG-02    │  AG-09 / AG-11    │
                     └─────────┬─────────┴─────────┬─────────┘
                               └─────────┬─────────┘
                                         ↓
                     反例/失配/主题反审 ──→ 返回对应L1/L2/L3/L4，
                     仅更新候选与证据；不得自动改人物主元或项目Canon。
```

### 独立Z，不是生产流水线
- 每层各有 `z_id, goal, local_xn_set, nx_gaps, hypotheses, input_evidence, counterevidence, authority_state, experiment_state, output_packet, done_condition, stop_condition, next`。
- 可从任何层进入：分析电影通常由行为/关系事件反推问题；原创可由主题提出选角约束，再让L1/L2独立审查。**证据可双向流动，裁决权不可互相顶替**。
- `ROLE-CORE-L1..L4` 是**认知研究层**；`Z-ROLE-L1/L2/L3` 是**视觉身份/多视图/世界Canon生产层**；头像域 `L1→L4` Problem State 编译层是第三套不同概念。所有输出都要带 `layer_namespace`，禁止混用。
- 不把本方法的设计完成、GitHub写入、Linear工单In Progress冒充准确率已证实或本地Agent已自动运行。

## L1｜角色本体 Z（AG-11；方法A/B主责）
**Z目标**：区分稳定主核、稳定副核、向往/缺口、情境状态、外在行为、他者投射、结局自认；能在盲于主题标签时给出可反驳的主元候选。

**子问题 / NX**
- RC-L1-01｜一段高频行为是稳定主元、策略手段，还是向往之元？（《千年女优》NX本体/ZX向往/Z追逐表象是已知纠错）
- RC-L1-02｜单核/双核/主副怎么判？哪些跨场反例足以推翻Top1？
- RC-L1-03｜十项独立相似度的评估标准能否跨角色稳定？缺材料必须null而非0。
- RC-L1-04｜“痛苦/最高代价/最难放弃的选择”的灵魂抽离测试能否区分最近邻十元？
- RC-L1-05｜主题、职业、外观、结局、观众感受是否污染了人物主核判断？

**局部XN**：先独立读事件；A十元逐项0–100或null与证据/反证；B早中晚至少3个可核选择及竞争者；C关系反推仅做候选收缩；灵魂抽离；最后才读AG-09主题反馈。

**DONE**：至少一个跨作品保留集的盲标角色集上，报告Top1/Top3一致率、错误族、无法判定率和反例；未达到时只能METHOD_READY / EVIDENCE_OPEN，不能宣称角色判定准确。

## L2｜角色行为 Z（AG-11主责，AG-01/AG-12仅按需生成剧本候选）
**Z目标**：从独立的角色本体候选、已知处境与损益约束，提出可观察的**选择预测**，而非事后编写套话。

**子问题 / NX**
- RC-L2-01｜同一十元在不同压力和代价下会发生哪些可区分的选择？十元不是唯一决定变量。
- RC-L2-02｜“想得到什么”与“绝不愿用什么代价换”分别如何约束选择？
- RC-L2-03｜相邻候选元对同一处境的预测是否具有可区分性？若结果一样，则此情境无诊断价值。
- RC-L2-04｜行动造成哪一个目标变量的前后变化？角色是否有自克、失败、反悔或选择转折？
- RC-L2-05｜预测失败应修正人物元、处境变量、关系信息还是解释规则，如何定位？

**局部XN**：封存人物已知事实、十元候选；在未看后续事件/用户裁决前预注册两个竞争预测，写出`situation, desire, prohibition, alternatives, cost, predicted_choice, predicted_changed_variable, failure_condition`。事后比对，明确“不可区分”选项。

**DONE**：至少3种不同处境、有盲测未来/未揭示选择或作者明确裁决，报告预测命中、不可区分和错误归因；仅能讲通一个角色过去行为不算预测通过。

## L3｜角色关系 Z（AG-13事件主审，AG-02关系门禁，AG-11只提供人格候选）
**Z目标**：从独立对象的选择与真实改变构成角色↔角色、角色↔组织/制度/物件的有向事件关系，并探索可复用构型的边界。

**子问题 / NX**
- RC-L3-01｜如何区分“角色配置/人数”和“关系拓扑”？双主角不自动等于双补。
- RC-L3-02｜A→B/B→A作用不对称时，如何保存方向、受影响变量与阶段？
- RC-L3-03｜生、克、补、自克、接力、转化、错位、回收哪些是已审机制、哪些仅故事观察词？
- RC-L3-04｜移除一人/一制度后，冲突是否还能发生？是补位，还是普通剧情协助？
- RC-L3-05｜关系类型总数和跨作品稳定性目前`UNKNOWN`；何种反例使候选类别被合并/拆开？

**局部XN**：双端点独立证据；事件`A, B, A_state, B_state, action, direction, changed_variable, before, after, cost, counterfactual`；AG-02审严格关系，不得由“人物NZ接力”直接推出“五维命运架桥”。

**DONE**：至少两部不同主题构型作品验证同一候选关系结构，另有一例有区别力的反例；否则只做开放标签，不填写“关系类型总数”。

## L4｜角色×主题 Z（AG-09独立主题，AG-11独立角色；AG-13核事件）
**Z目标**：证明角色的选择和关系实际承担五维主题的问题、代价及结算；帮助原创时从主题推出多套**竞争性角色方案**，而非把五维公式直接当人物人格。

**子问题 / NX**
- RC-L4-01｜主题主导、人物主导、两层一致或部分错位，如何靠事件而非语气区分？
- RC-L4-02｜三者、三角克、架桥是主题关系候选，为什么不会与人物关系构型一一对应？
- RC-L4-03｜同一主题能否由两套不同人物欲望与缺口配置成立？哪个选择不可替代？
- RC-L4-04｜角色表面目标失败时，是否实现内在价值或灵魂改变？结算元不得覆盖稳定主元。
- RC-L4-05｜删去人物关键选择/中介/主题边，哪一种删除真正让故事主问题塌陷？

**局部XN**：AG-11不读主题先出角色包；AG-09不读人物十元先出`theme_question, target_variable, pressure, ending_residue`；合流后至少比较两套角色方案，AG-13审事件链，写`theme_role_fit`与删除测试。AG-09反馈无权写`character_lock`。

**DONE**：至少两个不同作品/原创短案，能清晰区分主题与人物同构、支持、制约、错位并提供导致分类失败的事件证据；没有独立检验时只标H。

## 层间统一输入/输出（最小卡）
```yaml
case_id: ""
case_kind: FILM_ANALYSIS|ORIGINAL_CAST
layer_namespace: ROLE-CORE
z_id: RC-L1|RC-L2|RC-L3|RC-L4
character_id: ""
evidence: {F1_sources: [], F2_original_media: null, F3_human_feeling: null, author_input: []}
known: []
unknown: []
local_xn_set: []
nx_gaps: []
primary_candidate: null
secondary_candidate: null
aspiration_yuan: null
state_yuan: null
settlement_yuan: null
rival_explanations: []
counterexamples: []
independent_prediction: null
outcome_comparison: null
changed_variable: null
authority_state: RESEARCH_H|AUTHOR_INPUT|INDEPENDENT_EVIDENCE|UNKNOWN
experiment_state: METHOD_READY|EVIDENCE_OPEN|TEST_PENDING|PASS|PARTIAL|FAIL|BLOCKED
next_route: AG-11|AG-13|AG-02|AG-09|USER_REVIEW|STOP
done_evidence_refs: []
```

## 当前案例｜校准、压力测试与正本故事分账

### RC-CAL-001｜《千年女优》：L1已知错误族回归测试
- 【USER既有判读】女主稳定NX，向往ZX，画家ZN；“持续追逐”表象曾被错误判成Z主。结尾由对他者的爱转为对追寻中自身的爱（具体证据仍需回片核）。
- 这是**已泄露答案的校准题**：只检查模型能否正确分层和提供反材料，`blind_holdout=false`，不计盲测准确率，不替代F2逐幕证据。
- 操作：在不改变既有作者判读的情况下，列3段早中晚行为、两个能混淆Z/NX的证据、一个抽离测试；`NEXT=NEEDS_F2_ORIGINAL_EVIDENCE`。
  - **R2 已执行（PARTIAL）**：三段事件扩为 M01–M06 六段并逐段标诊断力；结果：仅 M01（钥匙→赴满洲的启动源）能分开 NX 主与 Z 主，M02（母亲反对仍从影）在 F1 下不可区分必须计 null，M03/M04 无区分力，M06 为结算泄漏陷阱。H3（ZX 主）在现有材料下与 H1 不可区分。详见 CASE-CAL-001 卡。

### RC-CREATE-001｜Claire（《二手书店的时间信封》）：L2→L4原创候选
- 【USER既有构想】角色涉及XN/ZX；核心矛盾为“想被认可，却不愿踩着别人获胜”。**稳定主次十元及完整剧情不在本实验中自动锁定。**
- 【H 候选压力测试】团队创作比赛进入决审，规则允许以删去另一人署名换取个人晋级。设两条真正有代价的路线：A接受提议以获得认可；B公开拒绝并承担失去晋级机会的风险。
- 预测需要解释：当认可的渴望与“不愿踩人获胜”同时激活时，Claire会做何选择？她的选择是否只是口头道德姿态，还是留下可见损失？
- 【H 竞争解释】XN作为谨慎/约束、ZX作为争取和积极介入的解读都须回查现行十元正本，禁止按文字标签直接认定哪个主、哪个副。
- 【H 主题检验】AG-09独立审“时间克因果”的主题问题；此比赛事件是否真正改变主题变量？若只表现人物道德、未能与信封/时间条件构成必要因果，则`L4=FAIL_THEMATIC_COUPLING`，**不写进313剧本正本**。
- `status=CREATIVE_TEST_DESIGNED / USER_CANON_NOT_LOCKED`；本条不构成已执行用户故事选择或真实观众测试。
  - **R3已执行｜AUTHOR_PROXY_DECISION_ACCEPTED_TEST_ONLY**：处境为“删去Iris署名换取个人晋级”，P1/P2/P3预测与α/β删卡已封存；按用户授权由Chat代行裁决后接受P3+β，**仅作隔离压力测试**。现行L2纠错：Z是把对象提升为最高中心，“求认可”仅为条件子型；ZN是保留自己与他者各自独立的意义、选择和成立资格，不能简化为私人道德原则。P3仍非Claire稳定主次元定案；“需要外部对手拒绝被让”仍是单案例H。β只在隔离假设中成立，不代表313主题耦合通过；Iris/删署名/Iris祖母旧信均EXCLUDED_FROM_313，不改313 V4R2。用户保留事后推翻权。

### RC-L4-313-001｜《二手书店的时间信封》V4R2主题耦合审计（E01–E11事件账已登记）
- 当前正本方向：时间克因果、命运架桥；Lucas→Claire公开竞赛入口、Claire→Lucas大学社交/音乐工作入口；双方自己决定，祖母已故不可逆。
- Chat文本审计发现：信②当前没有可观察动作变化；信③的动作变化不清；双桥删除测试尚未证明人物桥不可替代；五封信的细节仍有H/USER_REVIEW边界。
- 主题桥（过去谱信/蓝线旧书/A-B-C）与两条人物桥、物件桥分开审计；不得把双向帮助自动记为严格补。
- 状态PARTIAL/H，不改313正本，不改人物十元。详见 [[07-Codex大脑库/Agent系统/03_知识库/角色材料论证/CASE-L4-313-001_二手书店时间信封_V4R2主题耦合审计]]。
## 样本与错误族
- `CHAR-ERR-ASPIRATIONAL-TENYUAN`：把向往元、行动状态误写为稳定主元（《千年女优》）。
- `CHAR-ERR-THEME-LEAK`：先知道主题式子再倒推出人物十元。
- `CHAR-ERR-POSTHOC-CHOICE`：看过结局才写“预测”。
- `CHAR-ERR-RELATION-LOOP`：A/B两端未经独立验证却循环用补位证明彼此。
- `CHAR-ERR-VISUAL-CANON`：以视觉职业/服饰/颜色反推人格、组织或Canon。
- `CHAR-ERR-ROLE-FUNCTION`：把剧情功能/桥接承担直接当稳定人格。
- `CHAR-ERR-SETTLEMENT-LEAK`：把结局自认/结算元/临终领悟当作稳定主元证据（RC-CAL-001 M06 实例：用“我追逐的是那个追逐着的自己”证 ZX 主）。与 `CHAR-ERR-ASPIRATIONAL-TENYUAN` 同族两向：前者行为外观→主元，后者结局自认→主元，均跳过中段稳定层。操作判据：主元主张须在非结局、非主题高压、非类型套层的中段场景中找到≥2 次重复选择，否则只写 H。

## 有限执行与结束点
- **R1｜已设计**：唯一问题树、四层职责、状态与测试卡登记；不计算已验证成功数。
- **R2｜PARTIAL｜F2_BLOCKED｜AUTHOR_WAIVER_F1（2026-12-05）**：RC-CAL-001 材料校准已执行，见 [[07-Codex大脑库/Agent系统/03_知识库/角色材料论证/CASE-CAL-001_千年女优_千代子_L1材料校准]]。六段事件分级后仅 M01 有区分力，M02 不可区分、M03/M04 无区分力、M06 属结算泄漏；NX/Z/ZX 未裁决。**代理裁决**：不再等 F2 原片，本层降级为「作者判读登记 + 错误族产出」，**不计入校准证据**，不阻塞 330 结案。M01–M06 与三项 F2 清单保留为未来可补项。
- **R3｜AUTHOR_PROXY_DECISION_ACCEPTED_TEST_ONLY（2026-12-05）**：RC-CREATE-001的P1/P2/P3预注册与α/β删卡测试已封存；USER授权Chat代行裁决后接受P3+β，**仅作为独立压力测试的代理作者裁决**。现行L2兼容性修正：Z是把对象提升为最高中心，「求认可」仅为条件子型；ZN是保留自己与他者各自独立的意义、选择和成立资格，不能简化为私人道德原则。故P3精确记为Z候选×ZN候选，仍非Claire稳定主次元定案；「需要外部对手拒绝被让」仍是单案例H。β只在隔离假设中成立，**不代表313主题耦合通过**；Iris/删署名/Iris祖母旧信均为`EXCLUDED_FROM_313`，不改313 V4R2或人物Canon。保留用户事后推翻权，详见CASE-CREATE-001。
- **RC-L4-313-001｜PARTIAL/H_EVIDENCE_GAPS_OPEN（2026-12-05）**：V4R2双向桥、E01–E11事件账、AG-09主题反馈与AG-02关系预审已归档至`CASE-L4-313-001_二手书店时间信封_V4R2主题耦合审计.md`。角色校准按674-313最新11-10 USER方向：Claire XN（XN克ZX位置）、Lucas NX（Z克NX承受端；关系未锁）；不能沿用11-08旧值。人物双桥目前SUPPORTIVE_H，祖母谱信为THEME_BRIDGE_H，Marcel为PLOT_GATE_H，无严格L2关系通过；信②/③/④动作差异、Marcel实物流转、双桥必要性、时间克因果变量仍有缺口；原音乐比赛取消与校园音乐工作试奏须分开。所有修订保持H，不改313正本。
- **执行端R4 / 保留集 / 跑批（已移出330）**：详细门禁、8槽保留集、答案封存与`r4_audit.py`状态统一归入 `EXEC-ENDPOINT-000`，Linear暂挂 `674-276`；本文件不再将其作为ROLE-CORE验收项。**本单的L4角色×主题研究层仍在范围内**，与执行端R4不是同一层。
- 每轮最多一个主案例；无新增证据即NO_OP；连续2轮无增量 STOP/REPLAN；不因此增加USER每日两项主任务。
- R2/R3与范围外执行端状态分别维护：R2=`PARTIAL`（F2待核，不计准确率）；R3=`AUTHOR_PROXY_DECISION_ACCEPTED_TEST_ONLY`（P3+β仅隔离压力测试，非Canon/非独立证据，保留用户事后推翻权）；执行端R4/保留集/跑批已迁至`EXEC-ENDPOINT-000`并暂挂`674-276`，不再作为330验收项。ROLE-CORE的L4角色×主题层仍属于本单。各层只有满足自身DONE条件才可PASS。
- 项目使用：角色人格研究通用于电影/原创；H3视觉资格仍按原`CHARACTER_H3_READY_PACKET`和USER审核，不受本文件“认知方法登记”影响。

## 正本权责与链接
- AG-11唯一岗位正文：[[07-Codex大脑库/Agent系统/01_Agent库/AG-11_角色Agent]]
- A/B/C与分层研究旧方法（保留，不复制）：[[07-Codex大脑库/Agent系统/03_知识库/角色材料论证/README_角色十元判定_双主路与关系反推实验]]
- L3 AG-13动态事件链 / AG-02严格机制审查：[[07-Codex大脑库/Agent系统/01_Agent库/AG-13_十元链Agent]]
- L4 AG-09五维主题反审：[[07-Codex大脑库/Agent系统/01_Agent库/AG-09_主题Agent]]
- 原视觉生产实验：Linear 674-280 / 674-282；项目视觉角色Canon/H3门禁仍属《黎黎隆》。
>>>>>>> origin/main
