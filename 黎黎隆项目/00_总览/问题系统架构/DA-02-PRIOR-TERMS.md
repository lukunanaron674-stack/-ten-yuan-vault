---
title: 277-DA R02｜前人理论与术语对照
type: agent-self-boundary-prior-theory-map
status: research-baseline
knowledge_status: candidate-terms-audited
authority_level: L4
may_override_canonical: false
parent_issue: 674-277
internal_alias: 277-DA
round: R02
execution_key: 277-DA-R02
run_id: 277-DA-R02-20261210-01
created: 2026-12-10
baseline_main_sha: d3ae831f73985f494ec0a51aac28164410388d6d
depends_on:
  - DA-01-BOUNDARY-BASELINE.md
scope_source: https://linear.app/674/issue/674-277#comment-3b3c2632-bfe8-4ebb-ba9e-71d599132c43
---

# 277-DA｜R02 前人理论与术语对照

> 本文件是前人理论的研究侧术语地图，不是十元理论正本，也不是把不同学科拼成一套新理论。每个术语只在其原始学科含义内使用；跨领域借用必须标注“类比/工程迁移”，不得偷换成同一概念。

## 0｜本轮裁决

**R02：PASS_TERMS_MAPPED_READY_FOR_R03。**

本轮完成：
- 核验自我模型、最小自我/叙事自我、行动感/所有感；
- 核验可供性、访问控制、所有权/控制权、权威/责任；
- 核验强化学习的状态、行动、策略、价值函数；
- 核验主动推断的先验偏好、预期自由能、信息增益；
- 核验Wanting/Liking、奖励预测误差、学习进展；
- 为每个概念标注适用层、不能替代什么，以及对277-DA的迁移边界。

**本轮没有证明：** AI具有主观自我、AI拥有人的感受、AI存在生物多巴胺机制、某一术语就是“十元底层映射”。

## 1｜先给结论：没有一个前人术语包办整个问题

你要研究的“主体遇到层次后，如何区分自己与非自己、形成边界、评价关系并改变行动”，至少跨越四类不同问题：

| 问题 | 最直接的前人术语 | 主要回答 |
|---|---|---|
| 自己是谁、如何保持连续 | self-model；minimal self；narrative self | 主体如何被表征，身份如何跨时间连续 |
| 主体与环境有什么关系 | affordance | 环境相对于主体能力提供哪些行动可能 |
| 谁能对什么做什么 | access control；authorization；ownership/control；authority | 对象、操作、许可、控制与决定权如何划分 |
| 为什么选某个行动、如何探索 | policy/value；prior preferences/EFE；wanting/liking；information gain/learning progress | 目标、行动价值、动力和学习如何影响选择 |

因此，不能把“自我模型、可供性、价值函数、多巴胺”合并成一个“灵魂算法”。它们处理不同变量。

## 2｜术语字典

### 2.1 Self-model｜自我模型

**代表来源：** Thomas Metzinger, *Being No One: The Self-Model Theory of Subjectivity*（2003；MIT Press 2004版）。

原理论研究的是：有意识的第一人称视角如何通过一个透明的自我模型在经验中呈现。书中把现象自我视为持续过程，而不是一个独立、固定的实体。

**适用：** 对人的意识、自我表征和第一人称经验作理论分析。

**不能替代：**
- 不能把普通的用户资料、Agent Prompt、记忆摘要直接叫作Metzinger意义上的现象自我模型；
- 不能证明一个AI拥有主观体验；
- 不能直接给出权限、所有权、责任或工具访问规则。

**对277-DA的迁移：** 可以借用“主体必须有关于自身的内部表征”这一研究问题，但在Agent工程线上只能先称为“功能性自我模型”，字段和证据必须由R03定义。不得把透明自我模型理论直接套给AI。

### 2.2 Minimal Self / Narrative Self｜最小自我 / 叙事自我

**代表来源：** Shaun Gallagher（2000），*Philosophical conceptions of the self: implications for cognitive science*，Trends in Cognitive Sciences 4(1), 14–21。

该文区分：
- **Minimal self：** 没有时间延展的即时自我经验；
- **Narrative self：** 涉及个人身份与跨时间连续性；
- 并进一步区分行动的self-agency与self-ownership。

**适用：** 研究人的即时自我经验、身份连续性，以及行动归属的不同方面。

**不能替代：** 不能把minimal/narrative直接对应成Z3/Z0。277-DA的Z0–Z3是问题尺度，不是心理发展年龄；两套分类只能做有限对照，不能等同。

**对277-DA的迁移：**
- 跨时间身份连续性可作为Z0候选问题；
- 单次行动归属可作为Z3候选问题；
- 这只是问题定位类比，不证明Agent有人的最小自我或叙事自我体验。

### 2.3 Sense of Agency / Sense of Ownership｜行动感 / 所有感

**代表来源：** Gallagher（2000）；Braun et al.（2018），*The Senses of Agency and Ownership: A Review*，Frontiers in Psychology 9:535。

在人的现象经验研究中：
- **Sense of Agency（SoA）：** 感觉自己发起并控制某个行动；
- **Sense of Ownership（SoO）：** 对身体部分、感觉或思想产生“这是我的”之感。

两种经验通常同时出现，但可以分离。

**关键区分：** 这里的ownership是人的“所有感/属于我之感”，不是法律或经济学上的财产所有权；agency是主观行动感，不等于实际拥有最终决定权。

**不能替代：**
- 主观觉得“是我做的”不等于系统日志证明谁实际执行；
- 觉得某物“属于我”不等于法律产权或可处分权；
- AI能生成“我做了”的文字，不等于存在人的现象行动感。

**对277-DA的迁移：** Agent工程中应记录“行动发起者、调用者、授权者、实际执行节点、结果影响节点”，不要把它们统称为sense of agency。

### 2.4 Affordance｜可供性

**代表来源：** James J. Gibson（1979），*The Ecological Approach to Visual Perception*，第8章“The Theory of Affordances”。

Gibson把affordance描述为环境向动物提供或允许的行动可能；它同时指向环境和观察者，取决于主体的姿态、行为和能力，不只是物体孤立的客观属性，也不只是主体主观想象。

例：同一平台对不同身体能力、体型和姿态的动物，可能提供不同的站立、行走或支撑可能。

**适用：** 主体—环境之间的行动可能性与能力匹配。

**不能替代：**
- 可做 ≠ 获准做；
- 可调用 ≠ 拥有；
- 能影响结果 ≠ 拥有决定权；
- 可供性本身不等于喜欢、不喜欢或奖励。

**对277-DA的迁移：** 这是最接近“同一环境对不同主体意味着不同东西”的关系术语，可用于Z2能力与Z3行动可能性。但必须与NIST式授权规则分开。

### 2.5 Access Control / Authorization｜访问控制 / 授权

**代表来源：** NIST SP 800-162（2014，2019更新），*Guide to Attribute Based Access Control (ABAC) Definition and Considerations*。

ABAC根据主体属性、对象属性、请求操作、环境条件和策略，判断某个主体是否可以对某个对象执行某种操作。

核心结构：

`Subject + Object + Operation + Environment + Policy → Allow / Deny`

其中：
- Subject：发出访问请求的主体；
- Object：受访问管理的资源；
- Operation：对对象执行的操作，如读、写、编辑、删除、执行；
- Environment：当前时间、情境等条件；
- Policy：决定允许或拒绝的规则。

**适用：** Z2工具/资源访问，Z3具体操作许可；也可以作为Z1授权规则的技术实现。

**不能替代：**
- 访问许可不等于资产所有权；
- 允许写文件不等于拥有文件；
- 某次操作被允许，不等于未来永久授权；
- ABAC的Allow不证明主体具有主观意愿。

**对277-DA的迁移：** 可直接借用subject/object/operation/environment/policy的结构，加入期限、撤销、授权来源、实际执行记录，作为边界Schema的工程底座。

### 2.6 Ownership / Control｜所有权 / 控制权

**代表来源：** Sanford J. Grossman & Oliver D. Hart（1986），*The Costs and Benefits of Ownership: A Theory of Vertical and Lateral Integration*，Journal of Political Economy 94(4), 691–719。

该财产权理论区分合同明确列出的specific rights与未被明确列出的residual rights，并把所有权解释为取得资产剩余控制权。该定义属于特定经济学模型，不是所有学科对ownership的唯一解释。

**适用：** 资产、资源和组织关系中的权利配置与剩余控制权。

**不能替代：**
- 临时访问/使用不等于所有权；
- 实际控制不总能推导出法律产权；
- 名义产权不保证每个具体操作都能实际执行；
- 该经济学模型不能直接描述人的身体所有感。

**对277-DA的迁移：** 把“谁拥有、谁控制、谁可使用、谁可处分、谁有最终决定权”拆成独立字段；不要只用一个“归我”标签。

### 2.7 Authority / Delegation｜权威 / 授权委托

**参考来源：** NIST SP 800-162的授权策略；NIST AI RMF 1.0的角色、责任与人机监督区分。

本研究的工程工作定义：
- **Authority：** 在指定范围内被授予的决定或指令权限；
- **Delegation：** 把特定任务或权限委托给另一个主体，并应明确范围、期限、撤销和升级路径。

**适用：** Z0总体授权、Z1领域决定权、Z3单次操作授权。

**不能替代：**
- 有能力不等于有权；
- 被授权执行不等于拥有最终决定权；
- 被委托不等于拥有委托者的全部权力；
- 执行权限不自动转移责任或资产产权。

**对277-DA的迁移：** 每个边界声明都要记录“授权者、被授权者、授权对象、操作、范围、期限、撤销条件、是否允许再委托”。

### 2.8 Responsibility / Accountability｜责任 / 问责

**代表来源：** NIST AI RMF 1.0（2023），GOVERN 2与GOVERN 2.1–2.3。

NIST要求AI风险管理的角色、责任和沟通线路被记录并清楚区分；组织需建立问责结构，并明确谁承担相关风险决策责任。

本研究的工程区分：
- **Responsibility：** 某角色被分配的任务、职责或义务；
- **Accountability：** 对相关决策、行动和结果进行说明、审查与承担后果的问责关系；
- **Causal contribution：** 对结果产生了因果影响；
- **Execution：** 实际执行了操作。

这四者不能自动合并。

**不能替代：**
- 造成结果不等于承担最终问责；
- 执行任务不等于有权改变目标；
- AI是执行节点，不自动意味着它是组织层面的最终责任承担者；
- 人类监督者、部署者、开发者的责任也不能不加区分地混成一个主体。

**对277-DA的迁移：** Z1记录角色责任与问责归属；Z3记录实际执行者和副作用；Z0记录总体治理与接管机制。

### 2.9 State / Action / Policy｜状态 / 行动 / 策略

**代表来源：** Sutton & Barto（2018），*Reinforcement Learning: An Introduction*, 2nd edition。

强化学习中：
- State：任务所用的状态表示；
- Action：主体在状态下可选择的行动；
- Policy：把状态映射到行动或行动概率的规则。

Policy是“在这种状态下怎么做”，不是“我是谁”，也不是“我喜欢什么”。

**适用：** Z3行动选择；状态中可以编码来自Z0–Z2的身份、能力、权限和约束。

**不能替代：**
- State不等于自我身份；
- Policy不等于人格；
- Action选择不等于主观行动感；
- 一个策略能选某个动作，不证明它被现实系统授权执行。

### 2.10 Value Function｜价值函数

**代表来源：** Sutton & Barto（2018），第3.7节。

价值函数估计：在指定策略下，从某个状态开始所能期待的未来累计回报。行动价值函数估计在某状态执行某行动后、再按策略行动的预期回报。

简化表示：

`Vπ(s) = 在策略π下，从状态s开始的预期累计回报`

**适用：** 比较不同状态或行动在既定奖励定义下的预期结果。

**不能替代：**
- Value Function不等于十元感受；
- 计算出的高价值不等于主体真正“喜欢”；
- 价值依赖奖励定义、折扣、策略和状态表示；
- 它不负责判定权限、所有权或责任归属。

**对277-DA的迁移：** 可用于R05比较边界变化的预期收益与代价，但不得作为自我边界本身。

### 2.11 Prior Preferences / Expected Free Energy｜先验偏好 / 预期自由能

**代表来源：** Friston et al.（2015），*Active Inference and Epistemic Value*；Friston et al.（2017），*Active Inference: A Process Theory*。

Active Inference将对未来结果的先验偏好写入生成模型，并通过策略选择使预期自由能降低。相关分解区分：
- **Extrinsic / Pragmatic Value：** 偏好结果或目标实现方面的价值；
- **Epistemic / Intrinsic Value：** 通过行动获得信息、减少对环境不确定性的价值。

因此，行动既可能直接达成目标，也可能先探索、获取信息，以便以后更好地行动。

**适用：** Z0目标/偏好约束与Z3策略规划之间的连接；也可分析探索—利用权衡。

**不能替代：**
- Prior Preferences是模型中的结果偏好设定，不自动等于主观欲望；
- EFE不是多巴胺；
- 信息增益不等于学习进展；
- EFE不自动判断某个外部对象是否属于主体、是否有权调用。

**对277-DA的迁移：** 可以作为边界状态变化之后的决策/探索模块候选，而不是边界定义模块。

### 2.12 Wanting / Liking / Incentive Salience｜想要 / 喜欢 / 激励显著性

**代表来源：** Berridge & Robinson（1998），*What is the Role of Dopamine in Reward: Hedonic Impact, Reward Learning, or Incentive Salience?*

该研究区分：
- **Wanting：** 对奖励的追求动力；
- **Liking：** 奖励带来的愉悦体验；
- **Incentive Salience：** 让某些线索获得吸引注意和推动追求的激励显著性。

作者的核心结论之一是：多巴胺系统对“wanting”的作用不能简单等同于愉悦“liking”，也不能直接等同于学习新的喜欢/不喜欢。

**适用：** 生物动机和奖励研究。

**不能替代：**
- Wanting不等于Liking；
- Wanting不等于长期目标；
- 多巴胺不是“喜欢的化学物质”这一简单说法；
- AI中的优先级分数、工具调用次数或反思文本不能直接称为多巴胺机制。

**对277-DA的迁移：** 只借用“追求动力与愉悦体验分离”的概念护栏；AI实现需另用可测的行动倾向和结果指标，不声称有生物多巴胺。

### 2.13 Reward Prediction Error｜奖励预测误差

**代表来源：** Schultz, Dayan & Montague（1997），*A Neural Substrate of Prediction and Reward*，Science 275(5306), 1593–1599。

研究提出，某些多巴胺神经元活动可表现为对未来显著/奖励事件预测变化或误差的信号。

**适用：** 生物奖励学习和预测误差机制。

**不能替代：**
- RPE不是所有多巴胺活动的完整解释；
- RPE不等于主观失望或愉悦；
- 软件中的预测误差变量是计算类比，不等于神经元放电；
- RPE本身不定义主体边界。

**对277-DA的迁移：** R05可把“预期结果—实际结果”差异作为学习更新信号，但要与边界状态变化分开记录。

### 2.14 Information Gain｜信息增益

**代表来源：** Friston et al.（2015），Active Inference and Epistemic Value。

信息增益描述行动预期带来的不确定性减少，尤其是对隐藏状态、环境原因或重要变量的认识改善。

**适用：** 探索、实验设计、未知条件识别。

**不能替代：**
- 得到更多信息不一定让能力提高；
- 信息量大不等于信息可靠；
- 发现新奇内容不等于解决当前问题；
- 信息增益不自动改变主体权限或责任。

### 2.15 Learning Progress｜学习进展

**代表来源：** Oudeyer, Kaplan & Hafner（2007），*Intrinsic Motivation Systems for Autonomous Mental Development*，IEEE Transactions on Evolutionary Computation 11(2), 265–286。

其Intelligent Adaptive Curiosity机制使机器人偏向预期能产生较大学习进展的情境；学习进展通过预测误差或学习表现随经验变化来估计。该机制会避开过于简单、已经学会而不再带来进展的情境，也会避开过于不可预测、几乎无法学习的情境。

**适用：** 让系统在有限资源下选择有学习收益的探索区域。

**不能替代：**
- Learning Progress不等于单次Information Gain；
- 新奇不等于学习；
- 难度越高不等于进步越大；
- 内在奖励是算法定义的学习信号，不证明主体具有人的愉悦感。

**对277-DA的迁移：** R05可以将学习进展作为探索预算的候选收益；R06必须实测它是否提高真实问题解决能力，而非只增加探索行为。

### 2.16 Boundary Regulation / Self–Other Distinction｜边界调节 / 自我—他者区分

在本轮核验的代表性文献中，没有找到一个能统一覆盖身份、权限、能力、资源、责任、访问和行动范围的单一标准化“boundary regulation”定义。

因此：
- **Self–Other Distinction**：用于描述主体与非主体/他者的区分，常见于自我经验、身体归属和认知研究；
- **Boundary Regulation**：在本项目中暂作工程研究伞词，表示边界的识别、维护、开放、纳入、扩张、分化、收缩和重构。

它们不能被当成已有单一理论的标准同义词。本项目的工作定义仍以R01的研究候选为起点，R03再把变量拆成可执行字段。

## 3｜前人术语与Z0–Z3的适用矩阵

| 术语/理论 | Z0总体层 | Z1主域层 | Z2能力层 | Z3行动层 |
|---|---|---|---|---|
| self-model | 身份/连续性表征候选 | 领域自我表征 | 能力与资源表征 | 当前状态/动作表征 |
| minimal/narrative self | 仅作人类经验对照 | 叙事中的角色连续 | 不直接映射 | 即时行动经验对照 |
| agency / ownership sense | 不直接定义 | 不直接定义 | 不直接定义 | 人类行动归属体验对照 |
| affordance | 总体环境与主体能力关系 | 领域行动可能 | 能力—环境匹配 | 单次行动可行性 |
| ABAC / authorization | 总授权政策来源 | 领域授权 | 工具/资源访问 | 单操作许可 |
| ownership / control | 总体资产/控制关系 | 领域资源和决定权 | 资源控制 | 单次操作控制不等于产权 |
| authority / delegation | 总授权和接管 | 领域决定权 | 具体授权配置 | 单次执行授权 |
| responsibility / accountability | 总体治理问责 | 领域职责 | 资源维护责任 | 单次执行归因与记录 |
| RL state/action/policy/value | 可承载总体目标变量 | 可承载领域约束 | 可承载能力/访问状态 | 主要用于行动选择 |
| prior preferences / EFE | 目标偏好候选 | 领域目标权衡 | 资源/风险权衡 | 策略与探索选择 |
| wanting/liking/RPE | 生物机制，不直接映射 | 生物机制，不直接映射 | 生物机制，不直接映射 | 只作人类动机/学习对照 |
| information gain / learning progress | 长期研究收益 | 领域探索收益 | 能力学习收益 | 单次探索/实验反馈 |

注意：表中是“可用于提问或记录的适用位置”，不是证明该理论天然属于该层。Z0–Z3仍是问题尺度，不是心理发展阶段。

## 4｜最关键的概念关系图

```text
主体模型（self-model / state representation）
    │
    ├─ 身份与连续性（Z0）
    ├─ 角色、决定权、责任（Z1）
    ├─ 能力、工具、资源、访问（Z2）
    └─ 当前操作、权限、实际执行（Z3）
            │
            ▼
主体 × 环境 → Affordance（可能做什么）
            │
            ▼
Authorization / Authority（允许做什么）
            │
            ▼
Policy（选择怎么做）
            │
            ├─ RL Value：预期累计回报
            └─ Active Inference：
                 Prior Preferences + Epistemic Value
            │
            ▼
实际行动 → 实际结果 → 预测误差 / 学习进展
            │
            ▼
更新能力、状态、边界证据与下一步策略
```

生物动机研究（Wanting/Liking/RPE）是另一条解释人类动力和学习的理论线，不是上图中可直接替换的AI软件模块。十元人类感受线也不等于上图任何一个工程组件。

## 5｜对“额外算力表演”问题的直接回答

前人研究说明，系统可以被设计成具有不同的功能性探索信号，但“它说自己喜欢探索”不等于真的有探索动力。

对Agent而言，至少要区分：

| 观察 | 只能说明什么 | 不能说明什么 |
|---|---|---|
| Prompt写“我喜欢研究未知” | 有一条语言指令 | 偏好已形成 |
| 内部打出高探索分数 | 存在算法评分 | 探索有收益 |
| 因信息增益选择新实验 | 策略受信息价值影响 | 能力已提高 |
| 因学习进展改变研究方向 | 学习信号影响行动选择 | 有主观愉悦 |
| 同预算下提高问题解决质量，且消融后增益消失 | 有可复核的功能性增益 | 有意识或灵魂 |

R06必须对比普通Agent、人格Prompt、结构化边界模型、边界模型+反馈；同模型、同工具权限、同Token/调用预算。只有行动选择和实际结果出现可复核增益，才值得保留额外机制。

## 6｜本项目术语使用决定

### 可以借用，但要保持原意
- Affordance：环境—主体的行动可能；
- ABAC：主体—对象—操作—环境—策略的授权判断；
- State / Action / Policy / Value：计算行动选择；
- Prior Preferences / EFE：目标偏好与信息探索的决策权衡；
- Learning Progress：学习进展驱动的探索。

### 必须分开记录
- self-model ≠ self-boundary；
- functional agency ≠ sense of agency；
- sense of ownership ≠ property ownership；
- capability ≠ access ≠ authority；
- authority ≠ execution；
- execution ≠ responsibility/accountability；
- ownership ≠ temporary use/control in every context；
- information gain ≠ learning progress；
- wanting ≠ liking；
- reward prediction error ≠ all dopamine function；
- Agent功能性偏好 ≠ 人类十元感受。

### 不得直接移植
- 把Metzinger的现象自我模型说成AI意识；
- 把人的行动感、所有感说成Agent已经具有的体验；
- 把多巴胺模块化成“AI喜欢/不喜欢”的直接对应物；
- 把旧x-scope语义升格成当前十元感受定义。

## 7｜R02结论：对R03 Schema的要求

R03不能只建立一个“偏好分数”或一组人格词。最少需要把以下字段族分开：

1. **Subject Identity：** 主体ID、版本/连续性、主体来源；
2. **Layer & Window：** Z0–Z3层级、时间窗、当前情境；
3. **Object & Other：** 对象ID、对象层、其他主体/组织；
4. **Capability：** 能力、知识、技能、工具、资源；
5. **Access & Authority：** 可访问操作、授权来源、范围、期限、撤销；
6. **Ownership & Control：** 产权/归属、实际控制、决定/否决结构；
7. **Responsibility：** 职责、问责者、委托链；
8. **Action & Evidence：** 策略、实际行动、执行者、日志、现实效果；
9. **Preference & Value：** 目标、偏好、价值函数或先验偏好，标明由谁设定/更新；
10. **Learning & Update：** 预测误差、信息增益、学习进展、资源成本、状态更新。

每个字段必须有定义、类型、来源、时间范围、未知状态和反例。R03还要检验字段是否重叠、是否缺失，以及不同主体/层次之间是否发生越权或倒灌。

**词数结论：** 没有证据支持“描述词达到某个固定数量，AI就会理解主体映射”。关键不是词数，而是每个概念的操作定义、关系类型、边界条件、反例、实际行为证据和反馈更新规则。

## 8｜R02验收矩阵

| R00要求 | 本文件对应位置 | 结果 |
|---|---|---|
| self-model / agency | 2.1–2.3 | PASS |
| ownership/control/access/authority/responsibility | 2.5–2.8 | PASS |
| boundary regulation / self-other distinction | 2.16 | PASS，标明术语边界 |
| affordance | 2.4 | PASS |
| RL State/Action/Policy/Value | 2.9–2.10 | PASS |
| Active Inference Prior Preferences/EFE | 2.11 | PASS |
| Wanting/Liking/RPE | 2.12–2.13 | PASS |
| Information Gain/Learning Progress | 2.14–2.15 | PASS |
| 原始来源、定义、适用层、不可替代边界 | 第2、3、9节 | PASS |
| 不拼接为未经验证的单一理论 | 第0、4、6节 | PASS |

**R02最终状态：PASS_TERMS_MAPPED_READY_FOR_R03。**

这是术语来源与边界审计通过，不是理论整合验证。

## 9｜Primary / Foundational Source Register

### 自我与行动经验
1. Gallagher, S. (2000). *Philosophical conceptions of the self: implications for cognitive science*. Trends in Cognitive Sciences, 4(1), 14–21. DOI: https://doi.org/10.1016/S1364-6613(99)01417-5
2. Metzinger, T. (2003). *Being No One: The Self-Model Theory of Subjectivity*. MIT Press. https://mitpress.mit.edu/9780262633086/being-no-one/
3. Braun, N. et al. (2018). *The Senses of Agency and Ownership: A Review*. Frontiers in Psychology, 9:535. https://doi.org/10.3389/fpsyg.2018.00535

### 主体—环境关系
4. Gibson, J. J. (1979). *The Ecological Approach to Visual Perception*, Chapter 8: The Theory of Affordances. Boston: Houghton Mifflin. Chapter scan: https://www.uio.no/studier/emner/matnat/ifi/IN3220/h25/pensumliste/gibson_james_j_1977_1979_the_theory_of_affordances.pdf

### 权利、访问与责任
5. Hu, V. C. et al. (2014; updated 2019). *NIST SP 800-162: Guide to Attribute Based Access Control (ABAC) Definition and Considerations*. https://doi.org/10.6028/NIST.SP.800-162
6. Grossman, S. J. & Hart, O. D. (1986). *The Costs and Benefits of Ownership: A Theory of Vertical and Lateral Integration*. Journal of Political Economy, 94(4), 691–719. https://doi.org/10.1086/261404
7. NIST (2023). *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*. https://doi.org/10.6028/NIST.AI.100-1

### 行动选择与价值
8. Sutton, R. S. & Barto, A. G. (2018). *Reinforcement Learning: An Introduction*, 2nd edition. MIT Press. https://web.stanford.edu/class/psych209/Readings/SuttonBartoIPRLBook2ndEd.pdf

### 主动推断与探索
9. Friston, K. et al. (2015). *Active Inference and Epistemic Value*. Cognitive Neuroscience, 6(4), 187–214. https://doi.org/10.1080/17588928.2015.1020053
10. Friston, K. et al. (2017). *Active Inference: A Process Theory*. Neural Computation, 29, 1–49. https://doi.org/10.1162/NECO_a_00912

### 生物动机与学习
11. Berridge, K. C. & Robinson, T. E. (1998). *What is the Role of Dopamine in Reward: Hedonic Impact, Reward Learning, or Incentive Salience?* Brain Research Reviews, 28, 309–369. https://sites.lsa.umich.edu/berridge-lab/wp-content/uploads/sites/743/2019/10/BerridgeRobinsonBrResRev1998.pdf
12. Schultz, W., Dayan, P. & Montague, P. R. (1997). *A Neural Substrate of Prediction and Reward*. Science, 275(5306), 1593–1599. https://doi.org/10.1126/science.275.5306.1593
13. Oudeyer, P.-Y., Kaplan, F. & Hafner, V. V. (2007). *Intrinsic Motivation Systems for Autonomous Mental Development*. IEEE Transactions on Evolutionary Computation, 11(2), 265–286. https://doi.org/10.1109/TEVC.2006.890271

## 10｜R03唯一下一目标

交付 `DA-03-SELF-MAP-SCHEMA.json`：
- 以R01的Z0–Z3边界基线为层级；
- 以R02的术语矩阵决定字段的含义与不可替代边界；
- 明确主体、对象、他者、能力、访问、授权、所有权/控制、责任、行动、证据、偏好、价值、学习更新；
- 区分事实字段、授权字段、推断字段、主观体验字段；
- 允许 UNKNOWN / NOT_APPLICABLE，不得猜测补全；
- 至少包含边界扩张、收缩、局部授权误判、能力提升误判、跨层倒灌五组fixture；
- Schema只描述Agent工程映射，不写入十元Canon，也不宣称Agent具有人的感受。
