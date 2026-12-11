---
title: D3｜34 Formal Problem 分发映射
tags: [lililong, problem-dispatch, d3, linear]
status: done
parent_issue: 674-116
batch_issue: 674-177
---

# D3｜一问题一工单一问题专员

## 验收

- Formal Problem：34
- Linear 独立问题工单：34
- 问题专员代理合同：34/34
- parent：674-116
- batch relation：674-177
- active queue：30
- backlog/deferred/support：4
- orphan：0
- duplicate Formal Problem：0

> “问题专员代理”在当前实现中以每张工单内的专员代理合同绑定：唯一问题、专员名称、职责链、DONE、STOP/WAIT、receipt 规则。它不是额外创建一个 Linear 用户账号；后续任何 Chat/Agent/Codex 接单时必须按该专员合同执行。

## 分发表

| Formal | Linear | 正式问题 | 专员代理 | 队列 | Linear状态 |
|---|---|---|---|---|---|
| FP-01 | 674-178 | 头像画风稳定复现 | 头像风格专员 | CORE | Todo |
| FP-02 | 674-179 | 世界观到头像的可画视觉语言 | 角色世界观接口专员 | SECONDARY | Todo |
| FP-03 | 674-180 | 头像到中景/全身的身份与比例延展 | 角色一致性专员 | CORE | Todo |
| FP-04 | 674-181 | 服装生成系统 | 服装系统专员 | SECONDARY | Todo |
| FP-05 | 674-182 | 角色世界职责、个人目标与事件能力 | 角色剧情职责专员 | CORE | Todo |
| FP-06 | 674-183 | 93角色去重与等级系统 | 角色库治理专员 | SECONDARY | Todo |
| FP-07 | 674-184 | canonical 与冲突裁决权 | 正本治理专员 | CORE | Todo |
| FP-08 | 674-185 | 世界设定生命周期与发散STOP | 世界观治理专员 | SECONDARY | Todo |
| FP-09 | 674-186 | 世界底层机制、资源与可调用接口 | 世界结构专员 | CORE | Todo |
| FP-10 | 674-187 | 场景画风稳定复现 | 场景风格专员 | CORE | Todo |
| FP-11 | 674-188 | 角色×场景×世界规则的同镜头融合 | 综合镜头视觉专员 | CORE | Todo |
| FP-12 | 674-189 | 跨镜头连续性系统 | 连续性专员 | CORE | Todo |
| FP-13 | 674-190 | H3 10–11秒稳定短块 | H3稳定性专员 | CORE | Todo |
| FP-14 | 674-191 | LongTake拼接与Director→worker执行链 | LongTake生产专员 | CORE | Todo |
| FP-15 | 674-192 | 故事事件发动机 | 故事事件专员 | CORE | Todo |
| FP-16 | 674-193 | 故事颗粒度与自动评价 | 故事结构评估专员 | SECONDARY | Todo |
| FP-17 | 674-194 | 十元进入项目生产的最小接口 | 十元转译专员 | CORE | Todo |
| FP-18 | 674-195 | 十元外部验证与旧语法迁移 | 十元验证专员 | SECONDARY | Todo |
| FP-19 | 674-196 | 游戏/音乐动态链专项研究 | 跨媒介动态链专员 | DEFERRED_RESEARCH | Backlog |
| FP-20 | 674-197 | 资产版本身份与下游锁定 | 资产治理专员 | CORE | Todo |
| FP-21 | 674-198 | 图片/附件素材传递证据链 | 素材传递专员 | CORE | Todo |
| FP-22 | 674-199 | 生产状态机与质量门 | 生产流程专员 | CORE | Todo |
| FP-23 | 674-200 | 生产修正轮数与吞吐效率 | 生产效率专员 | SECONDARY | Todo |
| FP-24 | 674-201 | 统一问题模型 | 问题模型专员 | CORE | Todo |
| FP-25 | 674-202 | Agent职责与Codex施工边界 | Agent架构专员 | CORE | Todo |
| FP-26 | 674-203 | Agent增量运行、幂等、STOP与scheduler | Agent运行时专员 | CORE | Todo |
| FP-27 | 674-204 | 作品集核心定位、时长决策与版式 | 作品集定位专员 | CORE_FAST | Todo |
| FP-28 | 674-205 | 作品集如何证明稳定生产而非AI抽卡 | 作品集证明链专员 | CORE | Todo |
| FP-29 | 674-206 | 项目优先级与质量护栏 | 项目决策专员 | SECONDARY_FAST | Todo |
| FP-30 | 674-207 | 生产成本与8分钟预算模型 | 成本模型专员 | SECONDARY | Todo |
| FP-31 | 674-208 | 商业载体与最小市场验证 | 商业验证专员 | DEFER_TRIGGER | Backlog |
| FP-32 | 674-209 | 投资合作权责模板 | 合作条款专员 | TRIGGER_ONLY | Backlog |
| FP-33 | 674-210 | 当前本地4080生产基础设施基线 | 生产基础设施专员 | CORE | Todo |
| FP-34 | 674-211 | 存储/外接系统/硬件安全与SUPPORT边界 | 基础设施支持专员 | SUPPORT | Backlog |

## 调度规则

1. 1 Formal Problem = 1 Linear 工单 = 1 问题专员代理合同。
2. 问题专员只负责本问题，从 RECOVER 到 DONE/STOP；不得顺手吞并其他独立问题。
3. 文件施工统一调用 674-115；视觉生产走视觉生产链。施工器不是问题判断器。
4. CORE / CORE_FAST / SECONDARY / SECONDARY_FAST 为 Todo；DEFERRED_RESEARCH / DEFER_TRIGGER / TRIGGER_ONLY / SUPPORT 为 Backlog。
5. 工单必须以 canonical 回写或可验证 receipt 才能 DONE；评论文字本身不是完成证据。
6. 新聊天框可以直接发送 Linear 工单号，先读取该工单中的问题专员合同和最新 canonical 再执行。

## D3 STOP

D3 只完成“正式分发和专员绑定”，不等于34个问题已经解决。后续进入 D4 总验收，或直接按价值/依赖从 Formal Problem 工单开始并行解决。


---

## R09｜当前真实路由与问题状态归一（2026-12-12）

> 本节是当前回读，覆盖“当前路由/当前状态”的解释；上方原始分发表保留为 D3 历史快照，不删除历史编号。原始 Linear 状态、问题状态、队列优先级、执行状态分域管理。

### 1. 34 个正式问题身份 → 9 个当前承接入口

| 当前承接工单 | 当前 Linear 状态 | 父级 | 承接的 Formal Problem |
|---|---|---|---|
| [674-116](https://linear.app/674/issue/674-116) LOOP-L1-L4 | In Progress | 674-276 | FP-01–05、FP-07–11、FP-15–16、FP-24 |
| [674-293](https://linear.app/674/issue/674-293) POCKET | In Progress | 无 | FP-06、FP-20、FP-21 |
| [674-216](https://linear.app/674/issue/674-216) H3-BATCH-ALL-VIDEO-TEST | In Progress | 674-341 | FP-12–14 |
| [674-106](https://linear.app/674/issue/674-106) 三元Lina03 | In Progress | 674-93 | FP-17–18 |
| [674-105](https://linear.app/674/issue/674-105) 三元Lina02 | In Progress | 674-93 | FP-19 |
| [674-76](https://linear.app/674/issue/674-76) PIPELINE | In Progress | 无 | FP-22–23、FP-29–30 |
| [674-77](https://linear.app/674/issue/674-77) SYSTEM | In Progress | 无 | FP-25–26 |
| [674-278](https://linear.app/674/issue/674-278) USER→SOCIETY | In Progress | 无 | FP-27–28、FP-31（历史内容已并入）、FP-32 |
| [674-270](https://linear.app/674/issue/674-270) 新电脑转接包 | In Progress | 无 | FP-33–34 |

**实时回读结论：** 9/9 当前承接工单存在，9/9 Linear 状态为 In Progress。该状态只表示承接入口仍在推进，不代表其下每个 FP/PC/SUB 正在执行或已解决。

**身份纠错：**
- 原 34 个 Formal Problem Linear 编号不再等于 34 个当前独立活动工单。
- 33 个旧记录已转为 Duplicate 历史入口。
- FP-31 的旧 Linear ID 674-208 已被复用为“个人变现主线”；FP-31 历史内容并入 674-278。不得将当前 674-208 当作 FP-31，也不得改写当前 674-208。
- 上方 34 行 D3 分发表保留原始分发历史；本节路由才是本轮当前承接映射。

### 2. R09 问题状态归一（派生登记，不改 Linear 原生状态）

状态按正式身份、当前归属、验收门和独立证据推导；原始 `state` 保留为证据/来源标签，不被覆盖。

| 节点类型 | OPEN | CANDIDATE | REJECTED | VERIFY / BLOCKED / DONE |
|---|---:|---:|---:|---:|
| Formal Problem | 33 | 0 | 1（FP-31，MERGED） | 0 |
| Problem Candidate | 92 | 0 | 0 | 0 |
| 已映射 SUB | 227 | 0 | 0 | 0 |
| 待正式归并 SUB | 0 | 3 | 0 | 0 |
| 历史废止 SUB | 0 | 0 | 1 | 0 |
| **合计** | **352** | **3** | **2** | **0** |

归一规则：
1. D2 已正式确认的问题，未满足完整 done_condition 的保持 OPEN；CORE/SECONDARY/DEFERRED/TRIGGER/SUPPORT 是队列优先级，不是问题状态。
2. 92 个 PC 已完成答案状态核对；但 PC 证据状态仍保留原值。
3. 227 个已映射 SUB 已完成答案状态核对；21 个有局部证据、206 个 UNKNOWN，均未满足完整业务关闭，保持 OPEN。
4. 3 个待正式归并 SUB 为 CANDIDATE；1 个已废止历史 SUB 为 REJECTED。
5. FP-31 独立身份已合并至 674-278，故旧独立身份标 REJECTED/MERGED_ALIAS；其历史内容不删除。
6. 本轮没有足够证据把任何问题升为 VERIFY、BLOCKED 或 DONE。局部证据、METHOD、FIXTURE、UNKNOWN 不等于业务完成；WAIT 子项也不自动把整个父问题标 BLOCKED。

### 3. 体量与验收范围

- 34 个 FP 的历史 D2 体量 1–10 原样保留。
- Z1000：0 个有评分；W/D：0 个有实测或估值。
- 116 个验收门：36 个有局部证据、80 个无直接证据、0 个完整关闭。
- 门数只表示验收范围，不等于 W、工时、算力或轮次。
- 每个节点仍需独立记录 Z/W/D/M 的量尺版本、数值、理由和证据；未测必须写 UNKNOWN/UNSCORED。

### 4. 权威边界

- 277：问题状态、答案、父子树与 done_condition 的正本。
- 294：正式编号、Recover Before Create、去重与当前承接映射。
- 276：执行任务状态、run_id、真实执行回执。
- 128：Z/W/D/M 量尺与实测记录。
- 77：对话来源、身份和断点。
- 本 R09 是可读状态登记与路由快照；不把承接工单 In Progress 自动写成子问题执行 PROGRESS，不修改任何原始 Linear 工单状态。

