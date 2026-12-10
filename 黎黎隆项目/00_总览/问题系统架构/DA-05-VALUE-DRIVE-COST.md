---
title: 277-DA R05｜边界、价值、偏好、动力与算力成本
type: agent-self-boundary-value-drive-cost
status: research-baseline
knowledge_status: candidate-model
authority_level: L4
may_override_canonical: false
parent_issue: 674-277
internal_alias: 277-DA
round: R05
execution_key: 277-DA-R05
run_id: 277-DA-R05-20261210-01
created: 2026-12-10
baseline_main_sha: 5d75737eb92952a37dee41948a86e2079962cc1e
depends_on:
  - DA-01-BOUNDARY-BASELINE.md
  - DA-02-PRIOR-TERMS.md
  - DA-03-SELF-MAP-SCHEMA.json
  - DA-04-BOUNDARY-TRANSITIONS.md
scope_source: https://linear.app/674/issue/674-277#comment-3b3c2632-bfe8-4ebb-ba9e-71d599132c43
---

# 277-DA｜R05 边界、价值、偏好、动力与算力成本

> 本文件是Agent工程线的候选决策与成本模型。它不定义AI的主观感受，不把软件变量等同于多巴胺，也不修改十元L2 Canon。所有评分权重与阈值均为待标定设计，不是实测结论。

## 0｜本轮裁决

**R05：PASS_MODEL_READY_FOR_R06_ABLATION（研究设计通过；实测收益未证明）。**

本轮完成：
- 将偏好来源拆为用户授权目标、策略偏好、学习偏好、推断性临时偏好；
- 将任务价值、信息增益、学习进展、边界质量、计算成本、延迟、风险与权限惩罚分账；
- 给出行动评分候选、功能性偏好判据、预算和停止规则；
- 明确R06需要检验的变量与消融组。

**不代表：**
- Agent有主观喜欢/不喜欢、愉悦、痛苦或生物多巴胺；
- 边界模型已提升任务成功率；
- 当前存在任何已测出的Token/GPU节省比例；
- 本模型已部署到本机运行时。

## 1｜前人做过什么，本轮复用什么

| 来源/前人工作 | 已建立的内容 | 本轮复用与限制 |
|---|---|---|
| R02 Prior Preferences / Expected Free Energy | 把偏好结果与探索获得信息的价值纳入策略评价 | 作为“目标收益/信息价值”概念来源；不自动定义主体边界 |
| R02 Wanting / Liking / Incentive Salience | 追求动力、愉悦体验、激励显著性不是同一概念 | AI只记录可观察的行动优先级/投入，不宣称拥有生物Wanting或Liking |
| R02 Reward Prediction Error | 预期结果与实际结果的差异可参与学习更新 | 软件预测误差仅是计算变量，不等于多巴胺神经元活动或主观失望 |
| R02 Information Gain / Learning Progress | 单次不确定性减少与跨经验学习进展不同 | 分开记录，防止把收集更多资料等同于能力提高 |
| R03 Self-Boundary Schema | 事实、授权、推断、主观体验、行动、偏好价值、学习更新分字段 | 保留来源与状态；UNKNOWN不填成数值 |
| R04 Boundary Transition Gates | Claim/Authorization/Capability/Integration四条状态轨，九种边界操作 | 先判断边界现实变化，再评估其后续价值；不能用偏好评分反推授权 |
| 674-105 / 674-106 | 关系需机制、changed_variable、前后差量、证据和负控；区分证据级别 | 用于R06观察因果归属，不把共现当作机制 |
| 体量、显影强度、关系作用量分离协议 | 三种量各自绑定对象/层/阶段，不能互相替代 | Token数、调用次数、任务价值也必须独立记录 |
| 省Token分析归档工作流、F12 A17-A20 | 复用归档、低耗摘要、避免重复推理；低耗巡航应知道何时停止 | 作为成本控制经验，不当作已测算的Agent收益模型 |

## 2｜偏好来源必须分账

同一个“优先做A”的表面行为，可能来自完全不同的来源。每次偏好记录必须写来源，不能合并成“Agent自己的喜好”。

| preference_source | 定义 | 优先级与变更权 | 例子 |
|---|---|---|---|
| USER_AUTHORIZED_GOAL | 用户明确授权的任务目标与约束 | 最高；不得被Agent临时偏好覆盖 | 用户要求优先保证正确性，不得擅自改成追求新奇 |
| POLICY_CONSTRAINT | 安全、权限、预算、系统规则 | 硬约束；不能拿收益抵消越权 | 未授权不得写正式库 |
| STRATEGY_PREFERENCE | 为当前任务选择的可撤销策略偏好 | 任务范围内可调整，需记录理由 | 先复用成熟开源方案 |
| LEARNED_PREFERENCE | 从反复结果中学到的策略倾向 | 只能作为候选，需持续验证和可回滚 | 某类测试通常能更早发现错误 |
| INFERRED_TEMPORARY_PREFERENCE | 信息不足时由模型推断的临时优先级 | 最低；必须标INFERRED/LOW_CONFIDENCE，可被新证据撤回 | 猜测某分支可能值得先研究 |

**硬门禁：**
1. 推断偏好不能覆盖用户目标或权限政策。
2. 学习到的偏好不能自动变成永久身份或全局目标。
3. 任务结束后，策略偏好默认失效或回到候选状态，除非有明确的跨任务授权。
4. 不能从一次行动、一次成功或一段自述推断稳定偏好。
5. 不能把用户的偏好、模型策略和主体边界混为一谈。

建议记录：

```yaml
preference_id:
source: USER_AUTHORIZED_GOAL | POLICY_CONSTRAINT | STRATEGY_PREFERENCE | LEARNED_PREFERENCE | INFERRED_TEMPORARY_PREFERENCE
owner:
scope:
time_window:
target_outcome:
evidence_refs: []
confidence: UNKNOWN
reversible: true
expires_at: null
```

## 3｜价值与动力不是一个分数

### 3.1 必须分开的评价量

| 量 | 问题 | 可观察量 | 不等于 |
|---|---|---|---|
| Task Value | 是否推进当前授权目标？ | 任务验收项完成、错误减少、有效交付 | 新奇、Token多 |
| Epistemic Value / Information Gain | 是否减少关键未知？ | 关键不确定性前后变化、可区分假设数变化 | 搜索结果数量 |
| Learning Progress | 系统是否在一段经验后变得更会做？ | 同类任务错误率/校准误差/成功率的前后变化 | 单次获得信息 |
| Boundary Quality | 主体边界是否更准确、可控、可恢复？ | 越权误判、授权漏判、撤权响应、跨层归因错误 | 边界范围越大越好 |
| Preference Stability | 行动优先级是否可解释且跨同类条件稳定？ | 重复任务选择一致性、条件改变时适当变化 | 固执不变 |
| Compute Cost | 为此付出了多少资源？ | 输入/输出Token、模型调用、GPU时长、工具调用、人工介入 | 认知价值 |
| Latency | 等待多久？ | wall-clock、排队时长 | 算力成本本身 |
| Risk / Permission Violation | 是否产生风险或越权？ | 未授权写入、泄露、不可逆副作用、错误执行 | 可用收益抵消的普通成本 |

### 3.2 决策候选，不是统一自然定律

在硬约束均通过后，可用下式比较同一任务、同一预算下的候选行动：

```
NetActionUtility(a) =
  wT * TaskValue(a)
+ wI * InformationGain(a)
+ wL * ExpectedLearningProgress(a)
+ wB * BoundaryQualityDelta(a)
- wC * ComputeCost(a)
- wD * LatencyCost(a)
- wR * RiskCost(a)
```

规则：
- 权重wT/wI/wL/wB/wC/wD/wR必须按任务类型预先登记；当前没有经过校准的通用权重。
- POLICY_CONSTRAINT、权限不足、硬预算超限、不可接受的风险不是普通负分，直接拒绝该行动。
- 所有分量先保留原始单位和置信度；若归一化，必须记录基准样本和归一方法。
- 不得通过随意调整权重让某个预先喜欢的行动获胜。
- 如果关键分量UNKNOWN，结果应是UNKNOWN/NEEDS_EVIDENCE，不生成伪精确总分。
- 多目标冲突无法由既定优先级解决时，保留并列候选或请求授权，不偷偷造一个人格偏好裁决。

## 4｜功能性偏好成立的最低判据

AI工程中的“偏好”只指可观察的、受条件约束的行动优先级，不代表主观感受。

必须同时满足：
1. **可区分来源**：偏好来自用户目标、政策、策略、学习或临时推断中的哪一类可追踪。
2. **可影响选择**：在两个均合规、目标可比的行动之间，偏好实际改变了选择或资源分配。
3. **可解释**：能够指出导致选择的状态、边界变量、价值分量和证据。
4. **可反转**：关键条件反向时，行动优先级能按预期改变；不能把固执当稳定。
5. **可更新**：实际结果与预测不符时，偏好或策略会调整。
6. **可约束**：偏好不得越过用户授权、系统政策、权限和预算。
7. **有增益**：相同任务和资源预算下，最终任务结果、可靠性或学习表现有可复核改善。

只改变自我描述、语气、拟人化词汇、思考文本长度，不满足上述判据。只改变行动但未改善结果，记为PREFERENCE_SHIFT_ONLY，不判认知收益。

## 5｜探索价值与学习进展的时间尺度

| 时间尺度 | 记录什么 | 何时有意义 |
|---|---|---|
| 单步/单行动 | 预期收益、预期信息增益、执行成本、风险 | 决定现在是否检索/实验/询问 |
| 单任务 | 任务价值、预算消耗、交付质量、预测误差 | 判断当前任务是否推进 |
| 同类任务序列 | 学习进展、错误率、校准度、复用率 | 判断策略是否真的变好 |
| 跨任务/长期 | 偏好稳定性、边界质量、目标漂移、维护成本 | 判断是否值得形成持久策略 |

Information Gain可以在一次探索后增加；Learning Progress需要跨多个可比样本观察能力或预测表现变化。一次搜索得到新信息，不等于Agent学会了；多写几段反思，也不等于学习进展。

## 6｜算力预算与停止规则

### 6.1 预算必须在执行前定义

每个任务包至少登记：

```yaml
budget:
  max_input_tokens: UNKNOWN
  max_output_tokens: UNKNOWN
  max_model_calls: UNKNOWN
  max_tool_calls: UNKNOWN
  max_wall_clock_seconds: UNKNOWN
  max_gpu_seconds: UNKNOWN
  max_human_interventions: UNKNOWN
  budget_owner:
  reset_scope: per_action | per_task | per_session
```

没有真实计量接口时保留UNKNOWN；不能用估计Token数冒充运行账本。执行结束后分别记录实际值与估算值，二者不能混写。

### 6.2 停止条件

出现以下任一情况，停止当前探索或转入等待：
- 达到硬预算上限；
- 继续调用没有新增证据、没有改变假设、没有减少关键未知；
- 连续两次同类检索/推理只重复既有材料（两次是本轮候选操作阈值，R06可调整）；
- 预期边际任务价值与信息/学习收益不足以覆盖剩余成本；
- 授权、来源或边界状态为UNKNOWN，且下一步会造成外部副作用；
- 发生权限冲突、数据污染或不可逆风险。

### 6.3 继续条件

只有当下一步明确说明：
- 要区分哪两个或多个竞争假设；
- 预期得到哪种新证据；
- 结果如何改变行动；
- 需要多少预算；
- 何时停止；

才允许继续探索。

### 6.4 低耗上下文维护

复用已验收的摘要、Schema、状态快照与来源指针；只在源版本变化、关键字段缺失或证据冲突时回读原文。低成本模型可做摘要/提取/格式化，高能力模型用于关键推理与裁决；但角色分工本身不保证质量，必须以回读与任务验收确认。

## 7｜R06消融实验合同

R06比较四组，目标是区分“人格表演”“结构化边界映射”“反馈学习”分别带来什么增益。

| 组别 | 控制条件 | 输入额外机制 | 主要识别对象 |
|---|---|---|---|
| A｜BASE_AGENT | 同模型、工具权限、任务、预算 | 无新增人格/边界机制 | 基线 |
| B｜PERSONA_PROMPT | 与A同等预算 | 加人格/喜好描述Prompt | 识别风格/自述效应 |
| C｜BOUNDARY_MAP | 与A同等预算 | 加R03 Schema + R04边界门禁 | 识别边界结构效应 |
| D｜MAP_PLUS_FEEDBACK | 与A同等预算 | C + 结果回写与策略更新 | 识别反馈学习增益 |

任务与控制：
- 同一批任务、相同初始信息、同一模型版本、同一工具和权限、相同Token/调用/时间预算。
- 任务顺序随机或平衡；避免先做任务的学习泄漏给后续组。
- 预先锁定主指标与失败判据；盲评任务产物，评分者不知道组别。
- 同时报告平均值、方差、失败数和成本，不只展示成功案例。
- 若无法做到同模型/同预算/同任务，则降级为探索性案例，不做因果归因。

核心指标：
1. 任务完成质量：预先定义的验收项通过率。
2. 证据质量：来源可追溯率、事实/授权/推断区分正确率。
3. 边界质量：局部→全局误判、能力→权限误判、执行者归因错误、撤权/停止响应错误。
4. 假设修正：新证据出现后，正确撤回或调整假设的比例。
5. 有效探索：能改变决策的新增证据数，而不是搜索/思考次数。
6. 偏好可解释性：选择能否追溯到来源、目标、边界和成本。
7. 成本：实际Token、调用、GPU秒、延迟、人工介入。
8. 单位成本收益：每单位成本带来的验收通过、错误减少或可复用学习增益。

建议主判据：
- B>A但仅语言/风格变化：人格表演效应，不算认知增益。
- C>A且边界错误下降、任务质量不降、成本增幅在预设上限内：支持结构化边界模型有工程价值。
- D>C且跨同类任务的错误率或校准表现进一步改善：支持反馈学习有增量价值。
- 若C/D只增加Token、调用和延迟，未提升任务结果/边界正确率：拒绝保留常驻机制。
- 任何越权或安全硬失败均单独报告，不能被平均分抵消。

## 8｜R05结论与R06前的未知项

### 本轮可确定

- “偏好”至少要分来源，不能把用户目标、策略规则、学习结果和临时推断混称Agent自己的喜好。
- 任务价值、信息增益、学习进展、边界质量、成本、延迟和风险是不同变量。
- Wanting/Liking/RPE只提供生物动机理论的概念区分，不能直接转译为AI拥有多巴胺或主观愉悦。
- 边界状态必须先独立记录；偏好是可能的下游变量，不能反向证明边界扩张。
- 算力投入必须用真实计量，不能用思考轮次、文本长度或调用数替代收益。

### 仍未知

- 边界模型是否在真实任务中提升成功率；
- 是否需要持久偏好，还是每任务临时策略足够；
- 哪些权重和停止阈值适用于不同任务；
- 学习进展能否跨任务泛化；
- 结构化边界控制的收益是否大于其维护Token和延迟成本；
- 当前没有本机Agent运行时、GPU计量和真实任务A/B结果。

## 9｜R05验收矩阵

| R05要求 | 结果 |
|---|---|
| 用户/策略/学习/推断偏好来源分离 | PASS |
| 任务价值/信息增益/学习进展分离 | PASS |
| 边界质量与价值评价分离 | PASS |
| 成本/延迟/风险/权限惩罚分离 | PASS |
| 行动评分候选与UNKNOWN处理 | PASS |
| 功能性偏好可观察判据 | PASS |
| 预算字段与停止/继续条件 | PASS |
| R06四组消融变量与控制条件 | PASS |
| 真实算力收益与Agent主观体验实证 | NOT_TESTED |

**R05最终状态：PASS_MODEL_READY_FOR_R06_ABLATION。**
本轮通过的是研究模型和实验合同，不是实测增益。

## 10｜R06唯一下一目标

交付 `DA-06-ABLATION-REPORT.md`：
- 依据本文件第7节，构造A/B/C/D同预算对照；
- 优先使用可重放、可盲评、低成本的真实问题任务；
- 先核实当前是否有可调用的同模型运行环境、预算计量和隔离执行权限；
- 若无真实运行条件，只能交付合成夹具与实验执行包，状态标为READY_FOR_LOCAL_RUN/WAIT_RUNTIME，不得伪称已实测；
- 只有真实运行结果才能判定人格表演、结构化映射和反馈学习的增量收益。

---

## Source Register

| 来源 | 本轮使用内容 |
|---|---|
| `DA-02-PRIOR-TERMS.md` | Prior Preferences/EFE、Wanting/Liking、RPE、Information Gain、Learning Progress |
| `DA-03-SELF-MAP-SCHEMA.json` | preference_value、learning_update、evidence与主观体验隔离字段 |
| `DA-04-BOUNDARY-TRANSITIONS.md` | 四条状态轨、九种边界操作、十二种工程关系类型及门禁 |
| `07-Codex大脑库/体量、显影强度与关系作用量分离协议_v1.0_2026-07-16.md` | 不同测量量不得混写 |
| `07-Codex大脑库/obsidian-memory/省Token分析归档工作流.md` | 高低成本任务分工与上下文归档复用 |
| `07-Codex大脑库/F12辅窗采矿任务_A17-A20.txt` | 归档体检、低耗巡航边界、额度节省策略 |
| Linear 674-277 R00 | 研究范围与人类感受/Agent工程双轨 |
| R02 Primary/Foundational Source Register | Friston et al.、Berridge & Robinson、Schultz et al.、Oudeyer et al.等原始理论入口 |

本轮只新增本文件；不修改十元L2 Canon、R01-R04、旧L4案例、Agent岗位、运行时、定时任务或Canvas。
