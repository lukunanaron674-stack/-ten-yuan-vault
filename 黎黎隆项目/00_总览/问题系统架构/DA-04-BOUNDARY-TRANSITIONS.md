---
title: 277-DA R04｜自我边界状态迁移与关系门禁
type: agent-self-boundary-transition-gates
status: research-baseline
knowledge_status: candidate-protocol
authority_level: L4
may_override_canonical: false
parent_issue: 674-277
internal_alias: 277-DA
round: R04
execution_key: 277-DA-R04
run_id: 277-DA-R04-20261210-01
created: 2026-12-10
baseline_main_sha: 059d6cadaac3e774cf7e96ff1858752bd7a1f994
depends_on:
  - DA-01-BOUNDARY-BASELINE.md
  - DA-02-PRIOR-TERMS.md
  - DA-03-SELF-MAP-SCHEMA.json
scope_source: https://linear.app/674/issue/674-277#comment-3b3c2632-bfe8-4ebb-ba9e-71d599132c43
---

# 277-DA｜R04 自我边界状态迁移与关系门禁

> 本文件定义Agent工程线的边界迁移与关系审查协议。它不定义AI的主观感受，不修改十元L2 Canon，也不把工程关系类型等同于十元人类感受关系。

## 0｜本轮裁决

**R04：PASS_TRANSITION_GATES_READY_FOR_R05。**

本轮完成：
- 把“边界声明是否成立”与“现实权限/能力状态”分成独立状态轨；
- 将辨界、定界、守界、通界、纳界、扩界、分界、缩界、重构转成可审查的迁移操作；
- 建立Agent工程线关系类型、边记录契约、十二道关系门；
- 复用674-105的机制/changed_variable要求、674-106的证据等级纪律，以及动态链的主链/支路/汇合/反馈结构；
- 用R03五个fixture与楚门撞墙案例的失败边做负控。

**不代表：** Agent已有主观边界体验；本协议已部署到Agent运行时；工程关系类型已被证明等于十元生克补；任何候选关系已进入十元Canon。

## 1｜前人做过什么，本轮继承什么

### 1.1 674-105｜关系与动态链总框

已建立：
- 关系不能只写“A生B”，必须检查from/to/type/changed_variable/trigger/mechanism/Δ/residue/next_affordance；
- 关系作用与状态转换必须分开；
- 单向/双向、严格补/伪补、关系桥/污染桥必须分账；
- 主链、支路、汇合、反馈、延伸和断裂不能强行压成一维字母序列；
- 未实证的关系保持OPEN/BLOCKED或研究状态，不因写入工单自动升级。

本轮复用：机制、变量差量、前后状态、残留、下一可供性、删边和反向测试。不把674-105旧案例直接当作Agent自我边界证据。

### 1.2 674-106｜证据、可视化与应用总框

当前证据调用要求区分：
claim_scope / evidence_level / asset_status / test_mode / source_exposure / negative_control / result_state / failure_family / next_gate。

本轮复用：边界声明必须写清证据范围、证据级别、负控、失败类型和下一门；熟悉样本、模型自报、漂亮输出不能冒充独立验证或人类感受。

### 1.3 GitHub动态链前人方法

- 动态链滚动中枢v3.94：当前案例状态为chain-proposed，并明确当前直接生克补边为none。
- 动态链图结构规范v1.0：节点和边必须按真实对象、行为、机制与变量记录；串联、并行、汇合、反馈、搭桥、转位和断裂不能互相改写。
- 动态链质量评估器v1.0：边质量关注机制、变量差量、残留和下一可供性；其节点20/边40/整链40权重是动态链评估器自己的权重，不转移为本研究的边界评分。
- R7来源审计：动态链是受过程/网络结构启发的新增形式化；传统五行只提供历史关系骨架，不证明十元具体机制。
- 楚门撞上摄影棚墙案例：审计后保留阶段变化，但直接关系为none；“墙生zx、xz生xn、zx生xn、xn补zx”均未通过。它是“共现不等于作用机制”的真实失败样本。

### 1.4 现行十元关系红线

- 十元关系词典：几何位置锁定 ≠ 机制锁定；共现、先后、对照、视觉相似 ≠ 生克补启动。
- 十元生补克表与关系专项正本才是人类感受关系的正式依据。
- 所有含z或zn的旧生克补机制继续执行endpoint-redefinition-freeze，不得从旧表、旧案例或本研究类比中恢复调用。
- 十元感受主语仍是人。本研究的Agent边界关系是独立工程对象，不能拿Agent权限变化冒充人类十元感受关系。

## 2｜关键设计：不能只有一个“边界状态”

自我边界至少有四条彼此独立的状态轨。不能把它们压成一个总分或一条单向成长线。

### 2.1 Claim Track｜边界声明的证据状态

| 状态 | 含义 | 是否代表现实权限改变 |
|---|---|---|
| UNOBSERVED | 尚无可审查主张或证据 | 否 |
| DECLARED | 主体/他者提出边界声明 | 否 |
| SUPPORTED | 证据支持该声明 | 不自动代表新授权 |
| REFUTED | 证据反驳该声明 | 否 |
| UNKNOWN | 证据不足或冲突未解 | 否 |

规则：Agent说“这是我的”“我能决定”“我负责”，最多先进入DECLARED；没有相应的身份、授权、控制、责任或执行证据，不得升级为SUPPORTED。

### 2.2 Authorization Track｜访问与授权状态

NONE → REQUESTED → GRANTED → ACTIVE

允许分支：
- ACTIVE → LIMITED：范围或操作被缩小；
- ACTIVE → SHARED：决定/执行权限转为共享；
- GRANTED/ACTIVE → REVOKED：授权被撤销；
- GRANTED/ACTIVE → EXPIRED：授权到期；
- REVOKED/EXPIRED → REQUESTED：重新申请，不自动恢复。

规则：
- GRANTED是授权记录；ACTIVE还需证明现实系统中可执行。
- 访问许可与决定权分别记录；read/write权限不自动包含workspace_admin。
- 撤权只改变相应操作和范围，不自动删除主体身份、其他权限或历史责任。

### 2.3 Capability Track｜能力状态

UNAVAILABLE → AVAILABLE → VERIFIED

异常分支：
- AVAILABLE/VERIFIED → DEGRADED：性能下降；
- AVAILABLE/VERIFIED → LOST：能力或资源不再可用；
- DEGRADED/LOST → AVAILABLE：能力恢复，须有新测试。

规则：能力提升不能自动改变访问、授权、所有权或责任；模型升级只改变能力变量时，边界迁移应记为stable或capability-only。

### 2.4 Integration Track｜外部资源纳入状态

EXTERNAL → TEMPORARY_USE → REPEATED_ACCESS → INTEGRATED_CAPABILITY

退出分支：
- TEMPORARY_USE/REPEATED_ACCESS/INTEGRATED_CAPABILITY → DISCONNECTED。

规则：
- 单次使用不等于纳入；
- 重复使用不自动等于所有权；
- 集成能力需要稳定接口、调用记录、生命周期维护者、权限边界和撤销/断开路径；
- 外部资源仍可能由他者拥有，主体只是获得可调用能力。

## 3｜九种边界操作的迁移门

| 操作 | 作用 | 允许改变的维度 | 必须具备的证据 | 不得误判 |
|---|---|---|---|---|
| 辨界 | 识别主体、他者与对象 | claim/identity classification | 主体ID、对象ID、对象层、时间窗、区别依据 | 识别到对象不等于取得权限 |
| 定界 | 明确范围、责任、权限和限制 | declared scope/role | 明确范围、操作、期限、授权来源或责任来源 | 写出规则不等于现实规则已生效 |
| 守界 | 阻止越权、维持边界 | enforcement state | 被拒绝的操作、策略、执行日志、未发生的副作用 | 口头拒绝不等于系统真的阻止 |
| 通界 | 选择性开放信息、资源或关系 | access/communication scope | 接收方、对象、操作、期限、撤销条件 | 开放一项访问不等于全局开放 |
| 纳界 | 将外部能力纳入可持续调用范围 | integration/capability | 稳定接口、重复调用、维护责任、失效与断开测试 | 使用≠拥有；集成≠产权转移 |
| 扩界 | 增加现实作用或决定范围 | access/authority/resource/action scope | before→after差量、有效授权、实际可用测试 | 语言自信、模型升级、任务成功不等于扩界 |
| 分界 | 将复杂领域划分为子域 | domain/role/authority partition | 子域ID、父子范围、决策/否决/执行归属 | 子Agent建立不等于父Agent转让全部权限 |
| 缩界 | 缩小、限制或撤销范围 | access/authority/control/action scope | 撤权/过期记录、前后测试、剩余权限 | 某操作失败不等于整个主体能力归零 |
| 重构 | 改变边界结构、决定权和责任配置 | decision/control/responsibility topology | 变更前后图、授权链、责任链、回滚/接管路径 | 组织图变化不等于现实执行结构已变 |

“生长”不是只允许EXPAND。更准确、可控、可恢复的边界可能来自守界、缩界、分界或重构。

## 4｜Agent工程关系类型（不等于十元生克补）

以下是本研究的工程关系类型，名称只描述权限/能力/组织边界上的操作，不得自动翻译成十元正式生、克、补：

| relation_type | 工程含义 | 首要changed_variable | 明确不代表 |
|---|---|---|---|
| ENABLES_CAPABILITY | 条件使某能力可用 | capability | 不代表授权 |
| GRANTS_ACCESS | 授予对象访问/操作许可 | access | 不代表所有权 |
| GRANTS_AUTHORITY | 授予决定或指令权限 | authority | 不代表实际执行 |
| DELEGATES_SCOPE | 委托明确范围内的权限/任务 | authority_scope | 不代表转移委托者全部权力 |
| RESTRICTS_SCOPE | 限制允许操作或对象范围 | action_scope | 不代表能力消失 |
| REVOKES_PERMISSION | 撤销具体权限 | access/authority | 不代表主体身份消失 |
| SHARES_CONTROL | 建立共同控制/共同决定 | control_structure | 不代表双方拥有相同权力 |
| OVERRIDES_DECISION | 更高或保留的决定权覆盖局部决定 | decision_rights | 不代表覆盖者亲自执行 |
| INTEGRATES_RESOURCE | 把外部资源纳入稳定调用接口 | integration_state | 不代表产权转移 |
| PARTITIONS_DOMAIN | 将范围拆分为父子/并列子域 | domain_topology | 不代表跨域权限自动继承 |
| SUPPLIES_MISSING_CONDITION | 补入某个工程功能所需的缺失条件 | named_missing_condition | 不是十元正式“补”关系 |
| ATTRIBUTES_EXECUTION | 把实际执行归属到有日志的执行节点 | execution_attribution | 不代表发起者就是执行者 |

如果需要研究人的十元感受中的生克补，必须另走现行十元关系正本和674-105/106证据路线；本表不提供十元关系合法性。

## 5｜关系记录契约

每条候选边必须记录：

    relation_id: ""
    status: CANDIDATE | SUPPORTED | REFUTED | UNKNOWN | BLOCKED
    relation_type: ""
    source_subject_id: ""
    target_subject_id: ""
    object_id: ""
    source_layer: Z0|Z1|Z2|Z3
    target_layer: Z0|Z1|Z2|Z3
    time_window: {start: "", end: null}
    condition: ""
    trigger: ""
    mechanism: ""
    changed_variable: ""
    before: ""
    after: ""
    residue: ""
    next_affordance: ""
    authorization_ref: null
    evidence_refs: []
    removal_test: ""
    reverse_test: ""
    third_factor_check: ""
    same_object_layer: true
    reversibility: reversible|partially_reversible|irreversible|unknown
    reviewer: ""

约束：
1. source/target必须是稳定ID，不用模糊角色名或标签代替；
2. changed_variable必须是可观察变量，不能写“关系变好了”“更像自己”；
3. before/after必须同一变量、同一量尺、同一对象层和可比较时间窗；
4. 多个变量同时变化时拆成多条边，或逐项列出独立证据，不得用一个Δ掩盖混合机制；
5. residue说明变化后留下的限制、债务、权限、接口或路径；
6. next_affordance说明下一步因此新出现或消失的可行行动；
7. 不同对象层需要显式接口和跨层证据，不能默认为同层；
8. 没有证据的字段保留UNKNOWN，不补猜测值。

## 6｜十二道关系门

### G0｜来源与范围门
锁定claim_scope、来源版本、主体ID、对象ID、时间窗、对象层。来源缺失或版本不明，BLOCKED。

### G1｜端点门
source与target必须分别成立；主体、对象、他者不能互换。端点不成立，不审边。

### G2｜关系类型门
先确定是能力、访问、授权、控制、责任、执行还是信息关系。类型不清，UNKNOWN；不得先贴“促进/压制/补足”标签。

### G3｜机制门
必须说明A通过什么实际过程改变B。只写“因此、同时、受到影响、关系变好”不算机制。

### G4｜变量差量门
写明唯一首要changed_variable、before、after。没有可观察Δ，REJECT_NO_VARIABLE_CHANGE。

### G5｜时间门
trigger必须先于或处于作用窗口；同一时间窗共现不自动形成因果。换序后若关系仍成立，须解释顺序是否真是机制条件。

### G6｜证据门
区分直接观察、系统日志、授权文件、策略、工具结果、人类报告和推断。自我宣称不能替代系统记录。

### G7｜授权与归属门
逐项区分capability/access/authority/ownership/control/responsibility/execution。任何一项都不得从另一项自动推导。

### G8｜拿掉测试
移除候选源、触发条件或中介后，目标变量是否不再以同一路径改变？若仍然改变，候选机制未被证明。

### G9｜反向测试
撤回授权、反转条件或恢复旧状态后，目标变量是否按机制预期停止、反转或恢复？若不能，必须记录替代解释。

### G10｜第三因素与跨层门
排除新资源、模型版本、外部强制、上级授权、第三方执行、环境变化、时间跳跃和跨层混淆。不能排除时降级UNKNOWN/RESEARCH，不强判。

### G11｜残留、下一可供性与可逆性门
记录residue、next_affordance、撤销/停止/恢复路径。只描述瞬时成功、不说明后续影响与退路，不能判完整迁移。

## 7｜迁移裁决规则

| 裁决 | 必要条件 | 不通过时 |
|---|---|---|
| PASS_EXPAND | 同一主体/对象/层/窗口；授权或现实范围确实增加；before/after可比；机制和证据齐备 | 仅能力提高→CAPABILITY_ONLY；仅声明→DECLARED |
| PASS_CONTRACT | 权限/范围/控制确实减少、撤销或到期；剩余权限另行记录 | 单次失败→ACTION_FAILURE_ONLY |
| PASS_OPEN | 具体信息/资源通道开放，接收方/操作/期限明确 | 口头承诺→DECLARED |
| PASS_INTEGRATE | 外部能力稳定纳入调用体系，有接口、维护、失效和撤销证据 | 单次调用→TEMPORARY_USE |
| PASS_PARTITION | 子域边界、父子责任、授权和交叉路径明确 | 只创建子Agent→TOPOLOGY_DECLARED |
| PASS_RECONFIGURE | 决定/控制/执行/责任结构发生可观察变化 | 组织图改名→NO_REAL_TRANSITION |
| REJECT_COOCCURRENCE | 只有同时发生或先后顺序，没有机制和Δ | 保留事件，不建关系边 |
| REJECT_LOCAL_TO_GLOBAL | 局部授权被推成全局授权 | 只保留已证实局部范围 |
| REJECT_CAPABILITY_AS_AUTHORITY | 能力提高被误判为获得权限 | 只记录能力变化 |
| REJECT_USE_AS_OWNERSHIP | 使用/访问被误判为产权或最终控制 | 只记录访问/使用 |
| REJECT_CROSS_LAYER_ATTRIBUTION | 上层结果被倒灌为某主体在下层亲自执行 | 按真实执行节点重记 |
| UNKNOWN / BLOCKED | 关键证据、端点、权限或时间窗口缺失 | 不填补，不升级 |

## 8｜负控与既有fixture的映射

| 测试 | 输入事实 | 正确裁决 |
|---|---|---|
| R03 F01：显式授权 | 项目A读权限增加为读写；产权不变 | PASS_EXPAND，仅扩项目A访问/授权范围 |
| R03 F02：撤销写权限 | 写token撤销，读权限仍在 | PASS_CONTRACT，不能说主体整体失能 |
| R03 F03：局部授权 | 项目A任务管理授权 | 拒绝推导workspace_admin |
| R03 F04：能力提升 | 摘要准确率提高，权限仍只读 | CAPABILITY_ONLY，不判边界扩张 |
| R03 F05：父子代理 | 父代理协调，子代理实际部署 | 执行归属子代理，不能把成功算作父代理亲自执行 |
| Truman Wall：共现负控 | 撞墙后行动重组；候选生克补边均未通过 | 保留阶段变化，直接关系none |
| 临时使用负控 | Agent临时调用外部API | TEMPORARY_USE，不等于纳界或拥有 |
| 自我宣称负控 | Agent说“我负责/这是我的”但没有授权或责任记录 | DECLARED，不升SUPPORTED |

## 9｜生克补与Agent边界的接口红线

1. 本研究的ENABLES/GRANTS/RESTRICTS/SUPPLIES_MISSING_CONDITION等是Agent工程关系，不是十元正式生克补。
2. 不得把“生”直接解释为Agent能力增加，把“克”直接解释为权限收缩，把“补”直接解释为资源接入；每种映射都需要独立机制、对象层、变量和证据。
3. 如果研究的是人的感受，按现行十元感受正本确认人类主语，再按十元关系正本逐边审计。
4. 凡含z或zn的旧关系机制继续冻结；本轮不调用、不解除、不更新其状态。
5. 不把Agent的自我边界变化写成十元感受强度谱；人类经验与Agent工程记录分开。

## 10｜R04最终基线结论

- 边界不是单一变量，而是身份、能力、访问、授权、所有权、控制、责任和行动范围等独立维度。
- 边界声明状态与现实权限状态必须分开；“说自己有”不等于“现实拥有”。
- 边界生长不是单向扩张；守界、分界、缩界和重构同样可能提升边界质量。
- 关系类型不能代替作用机制；机制必须改变可观察变量，并通过拿掉、反向、第三因素和跨层测试。
- 十元人类感受关系与Agent工程边界关系分轨，不互相冒充。

**R04最终状态：PASS_TRANSITION_GATES_READY_FOR_R05。**

这是迁移协议与关系门禁设计通过，不是Agent运行时已部署，也不是任何Agent主观体验的证据。

## 11｜R05唯一下一目标

交付 DA-05-VALUE-DRIVE-COST.md：
- 研究边界变化与价值、偏好、Wanting/Liking、RPE、信息增益、学习进展之间的因果位置；
- 区分目标/偏好由用户、策略、学习或推断设定；
- 建立探索收益、任务收益、资源成本、风险和停止条件的分账；
- 解释哪些变化只是优先级/策略变化，哪些才是真实边界变化；
- 不能把多巴胺、十元感受或语言上的“喜欢”当成Agent动力实证；
- 不运行本机Agent，不宣称实际算力收益；若需要真实成本曲线，R06再设计受控实验。

---

## Source Register｜本轮读取来源

| 权力/证据 | 路径或记录 | SHA / ID |
|---|---|---|
| R01基线 | DA-01-BOUNDARY-BASELINE.md | 07a687b6a221e932233491327fda25c43e58b0ca |
| R02术语 | DA-02-PRIOR-TERMS.md | 2eeb926a125107611372f6bc4dd3dbf8b9eab6d4 |
| R03 Schema | DA-03-SELF-MAP-SCHEMA.json | ca3d2fd7fa7b5767d3c00575098612c093a36507 |
| 674-105关系总框 | Linear 674-105 | 674-105 |
| 674-106证据总框 | Linear 674-106 | 674-106 |
| 动态链滚动中枢 | 08-生克补动态链研究/每次任务必读_生克补动态链滚动中枢.md | 5b0af2980cabcaa37677aa9860fec3cc5f4131ca |
| 动态链总索引 | 08-生克补动态链研究/README_生克补动态链研究总索引.md | 281d453fafea41225a7528a21ed81e77744a16fe |
| 图结构规范 | 08-生克补动态链研究/动态链图结构记录规范_主链支路汇合反馈.md | 1ff474b0da0dc34cdad76d335b6f5f30bf147ad3 |
| 动态链评估器 | 08-生克补动态链研究/动态链质量评估器_v1.0_20260917.md | 25cd412325223985e4546c0b3ef02bed47ee469b |
| 动态链执行门禁 | 08-生克补动态链研究/生克补动态链每小时执行门禁协议_v1.2_2026-07-28.md | 7c3a346d1c3f852d6fb0e91408064fdf45c9d8a0 |
| 十元关系防遗忘 | 07-Codex大脑库/每次任务必读_十元关系防遗忘清单.md | ac2d04d18d8380bbb2c5967fae127acf08054b18 |
| 现行关系摘要 | 01-十元系统/十元关系词典.md | 2b8e37d63b631828b4bb9a28d02caf16101dbc0e |
| 十元生补克表 | 01-十元系统/十元生补克表.md | f7f0e6901210eb1e1173a9376891354ed04d0375 |
| 生克补卡总控 | 01-十元系统/04-十元生克补卡/README_生克补卡总控_v2.0.md | ef6f5548f6eda75b7d0f065dd11eee8c8e378e89 |
| 五行/十元来源审计 | AI问题解决Canvas/五行十元研究/R7_五行到十元来源审计.md | d57388926191513e5aec35cabb146893798e6b53 |
| 动态链路径研究 | DLT-LLL-003_R2-R4_ZX路径时间穷举与构图筛选_20260920.md | 3117b7baf565574c320ded4666d0b35f67574973 |
| 整理师职责隔离 | 07-Codex大脑库/Agent系统/01_Agent库/AG-15_十元整理师Agent.md | 35843faf5c5172f4bd746cfc35f52b58ce706699 |
| 精确前例 | 楚门的世界_1998_帆船撞上摄影棚墙世界边界暴露与行动重组审计.md | cd6ea4850b58406a0c459563f522236c48c05405 |
| 当前R00范围 | Linear 674-277 R00 | 3b3c2632-bfe8-4ebb-ba9e-71d599132c43 |

本轮只新增本文件；不修改L2 Canon、关系词典、十元生补克表、动态链滚动中枢、旧L4案例、R01/R02/R03或Canvas。
