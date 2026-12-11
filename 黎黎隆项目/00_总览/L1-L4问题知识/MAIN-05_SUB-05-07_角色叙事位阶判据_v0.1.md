---
title: MAIN-05 / SUB-05-07｜角色叙事位阶判据 v0.2
status: evidence_note
parent: MAIN-05
subproblem: SUB-05-07
created: 2026-10-05
---

# MAIN-05 / SUB-05-07｜角色叙事位阶判据 v0.1

> 本文件是 MAIN-05 的证据附页，不创建新 Q，不建立平行问题树。状态仍由 `MAIN-05.md` 与唯一 canonical Canvas 导航。

## 本轮问题

如何区分“关键 NPC / 主要角色 / 功能角色”，避免只按戏份多少或视觉完成度判断？

## 已核 canonical 证据

### CASE A｜CH-001 澈

现有 Agent 压测把 `narrative_level` 判为 `KEY`：拥有独立世界接口与潜在主事件功能，但不是主角。角色卡同时表明，他拥有自主守护判断、城市系统冲突和可独立改变事件条件的能力。

**可观察变量：**
- 是否拥有独立于主角的目标/判断权：有。
- 是否能改变主事件条件，而非只提供一次工具：有。
- 是否承载独立世界接口：有。
- 是否必须是主角：否。

### CASE B｜CH-003 逃票魔法学徒

现有 Agent 压测把 `narrative_level` 判为 `RECURRING`：具备独立“失踪老师/魔法塔”线，可以反复进入主线，但当前证据不足以锁成全局 KEY。

**可观察变量：**
- 独立目标：有。
- 可重复进入事件：有。
- 是否已证明能改变全局主事件条件：未证明。
- 因此不能仅因有个人故事或多次登场就升级 KEY。

### CASE C｜CH-004 青色路域勘察员

角色卡明确为“A级关键 NPC / 世界探索型 NPC”；Agent 压测对应 `narrative_level=KEY`。其核心功能不是决定世界，而是“带人物穿过世界”，并通过路域判断改变人物进入世界的路径。

**可观察变量：**
- 世界接口强：有。
- 对主事件的作用：改变进入路径/信息条件。
- 角色身份仍可为 NPC；KEY 不等于主角。

## 判据 v0.1

叙事位阶不按“出场分钟数”单变量判断，先检查四个变量：

1. **Goal Autonomy｜目标自主度**：角色是否拥有不依附主角指令的持续目标/判断。
2. **Event Leverage｜事件杠杆**：角色的选择是否会改变主事件的条件、路径、资源、关系或结果，而非只完成一次局部功能。
3. **World Interface｜世界接口强度**：角色是否稳定承担一个主角无法等价替代的世界机制/生活/问题接口。
4. **Recurrence Necessity｜重复必要性**：再次登场是否来自未完成的目标/关系/世界职责，而不是“作者想让他再出现”。

### KEY｜关键 NPC / 关键角色

满足：`Event Leverage` 强，并且 `Goal Autonomy` 或 `World Interface` 至少一项强。是否是主角、是否战斗力高、视觉是否华丽均不构成必要条件。

### RECURRING｜反复角色

拥有独立目标或未完关系，因此存在重复进入主线的必要性；但尚未证明其选择能稳定改变全局主事件条件。CH-003 当前属于这一档。

### FUNCTIONAL｜功能角色

当前 canonical 样本中**尚未找到已明确标注 FUNCTIONAL 的真实角色案例**，因此只保留操作性假设，不宣称验证通过：若角色主要完成一次局部信息/服务/阻力/通行功能，移除后可由同类角色或机制低成本替代，且没有持续独立目标与事件杠杆，则倾向 FUNCTIONAL。

## 反例约束

- 出场多 ≠ KEY。
- 有个人背景 ≠ KEY。
- 世界观职业名很特殊 ≠ KEY。
- 视觉完成度高 ≠ KEY。
- 战斗力强 ≠ KEY。
- NPC 与 KEY 不冲突；“NPC”是角色位置描述，“KEY/RECURRING/FUNCTIONAL”是叙事杠杆层级。

## 本轮结论

`SUB-05-07` 从“只有 CH-004 单案例的 PARTIAL PASS”推进为：

**PARTIAL PASS / CRITERIA_v0.1 / FUNCTIONAL_SAMPLE_MISSING**

已有 CH-001、CH-003、CH-004 三例足以区分 `KEY ↔ RECURRING`，并证明“关键 NPC”不能等同“主角”；但 FUNCTIONAL 仍缺 canonical 正例，故本 SUB 不关闭。

## 下一最小动作

只做非生图 source recovery：从现有角色库/Agent 验证记录中寻找一个已存在、可低成本替代、没有持续独立目标的功能角色正例。找到后用同四变量做一次反向验证；若找不到，记录 `FUNCTIONAL_SAMPLE_MISSING` 并切换 MAIN-05 的其他 OPEN 子问题，不为了凑案例新造角色。


## R6｜判据修正 v0.2｜叙事位阶与剧情功能分轴

### 前人方法与可复用部分

1. **arbyun/Loom 的 ProppSequencer**（`loom/propp.py`）：把 Propp narrative functions 表达为剧情状态串的重写规则，带前置条件、世界状态标记和 cast-role 要求。它建模的是“剧情发生了什么功能变化”，不是给角色排高低等级。复用：功能应绑定具体剧情作用与状态变化。
   - 源码：https://github.com/arbyun/Loom/blob/23c55ca777535197926cbb6e828efbd732d74951/loom/propp.py
   - 本轮读取 blob：`8ec28df9a9a47e45d1b3733cdcafe80a7d317038`
2. **本仓库韩漫对象行为库 v1.1**：把主体、关系、资源、秘密、场域分开；“阻碍对象”不是对象类型，而是任一对象在当前目标中的功能角色。对象状态机记录目标前后发生的可见变化。复用：功能是相对当前目标/场景的关系，不是角色永久身份。
   - `013_AI用素材库/06_韩漫题材对象行为库/00_总控索引.md`
   - `013_AI用素材库/06_韩漫题材对象行为库/13_对象状态机与ID命名规范.md`
3. **本仓库 AG-11** 已明确“主/副/功能/视觉/结算分开记录”，并要求角色的稳定本体、剧情功能和主题位置不得互相代替。此原则已存在，不另造 Agent。
4. **CHARACTER_RESULT_SCHEMA v1.1** 仍将 `NPC|RECURRING|KEY|PROTAGONIST` 放在同一个 `narrative_level` 枚举中，与“NPC 与 KEY 不冲突”及 AG-11 的分轴原则不一致。这是当前协议缺口，不应靠角色卡继续打补丁。
   - 当前 blob：`b76ed02c63de244038437f21ebd92b53d12dfacb`

### v0.2｜四个独立维度

| 维度 | 回答的问题 | 当前建议值 |
|---|---|---|
| protagonist_status | 是否为主角 | PROTAGONIST / NON_PROTAGONIST / UNKNOWN |
| narrative_leverage | 对主事件的影响杠杆 | KEY / SUPPORTING / LOW / UNKNOWN |
| recurrence | 是否有再次登场的必要 | RECURRING / EPISODIC / ONE_SHOT / UNKNOWN |
| story_function | 在某个目标/场景里做什么 | 按事件登记，可多项、可变化 |

另保留独立的 `world_bearing`：MECHANISM / LIFE / PROBLEM。它说明角色承担哪类世界接口，不等于剧情功能。

**关键规则：**
- NPC 是相对主角的角色位置；KEY 是对事件条件的杠杆；二者可以同时成立。
- RECURRING 是复现必要性，不等于 KEY。反复出现不自动获得改变主事件的能力。
- FUNCTIONAL 是场景/目标范围内的剧情功能，不是与 PROTAGONIST、KEY、RECURRING 并列的角色等级。
- 功能必须绑定 `scope/event_id + goal + action + state_change + substitution_cost + evidence`。离开当前目标，功能标签可改变。
- “功能角色”可以是主角、关键 NPC 或一次性角色；是否关键仍看其选择能否改变主事件条件。

### R6｜现有角色交叉验证

| 样本 | 主角位置 | 事件杠杆 | 再次登场 | 具体功能 | 裁决 |
|---|---|---|---|---|---|
| CH-001 澈 | 非主角 | KEY：自主守护判断可改变城市冲突条件 | UNKNOWN | 守护者 / 独立判断者 | KEY NPC 可成立 |
| CH-003 逃票魔法学徒 | 非主角 | 尚未证明全局 KEY | RECURRING：失踪老师/魔法塔目标线 | 寻路者 / 规则外路径发现者 | RECURRING，不因个人故事升级 KEY |
| CH-004 青色路域勘察员 | 非主角 | KEY：改变主角进入世界的路径与信息条件 | UNKNOWN | 引路者 / 路域失配验证者 | KEY NPC 可成立 |
| H04 旧门看守人 | 非主角候选 | UNKNOWN：目前是文字设计，缺实际事件验证 | UNKNOWN | 归返门守门 / 身份连续性检查 | 只能保留候选，不判 KEY |
| Luca（《戦奏教室》本仓库分析稿） | 主角 | 分析稿认为其为执行链的信号节点 | 连载中的角色 | 号手 / 信号传递者 | 仅作“主角也可承担功能角色”的说明例；分析稿为 draft、置信度76%，不作黎黎隆正本证据 |

### 反例与负控

- 出场次数增加，但角色选择不改变目标、资源、路径、关系或结果：只能增加 recurrence 证据，不升级 KEY。
- 角色有特殊职业、世界观名词或视觉完成度：不构成 KEY 证据。
- 移除角色后，若同类角色或规则可低成本替代其当前场景功能，则该场景功能可标 FUNCTIONAL；但这不代表该角色在其他场景也只是功能角色。
- H04 虽承担“世界边界”概念，但没有实际事件回执，故不得从世界职责直接推导 KEY。

### 当前结论与剩余门

- 原 v0.1 的“FUNCTIONAL_SAMPLE_MISSING”不再被视为必须补一个低级角色才能成立的分类条件；它暴露的是维度混用。
- 角色案例已支持 KEY NPC 与 RECURRING 的区分，也支持剧情功能独立于角色位阶。
- **SUB-05-07 保持 PARTIAL PASS，不关闭。**
- 硬缺口：`CHARACTER_RESULT_SCHEMA v1.1` 仍需与 AG-11 分轴规则对齐；当前角色库也尚未找到一个有完整事件回执的低杠杆/一次性角色正例。
- 不修改角色 Canon、视觉资产、十元判定或生产状态；不新建角色来凑样本。

### 下一最小动作

先提出并审核 CHARACTER_RESULT_SCHEMA v1.2 的兼容迁移：旧 `narrative_level` 历史值保留为 `legacy_narrative_level`，新字段分开记录主角位置、事件杠杆、复现必要性和事件级功能；只有 schema 迁移通过旧样本回放，才更新 AG-11 的输出协议。与此同时只读寻找已有低杠杆/一次性角色的真实事件，不造角色补空。


### R6 补充｜协议迁移与回归验证

已完成并读回以下正本更新：
- `CHARACTER_RESULT_SCHEMA.md` 升至 v1.2，blob `d2601eff4902484b4f03025d34f0db978ff456b5`；保留 v1.1 `narrative_level` 历史字段，新结果使用 `character_position / narrative_leverage / recurrence_status / story_function_events / world_bearing`。
- `AG-11_角色Agent.md` 已同步相同字段和最小结果模板，blob `8ac95c40ef66fdf10f328a0a277e9daa87561cfd`。
- 兼容迁移不做猜测：旧 NPC 只映射角色位置；旧 PROTAGONIST 只映射主角位置；旧 KEY 只映射事件杠杆；旧 RECURRING 只映射复现必要性；其余维度一律 UNKNOWN。
- 机器回归 11/11 PASS：schema字段、AG-11对齐、事件功能字段、旧字段保留、四种旧值迁移、NPC+KEY+RECURRING并存、FUNCTIONAL不进入位阶枚举。
- 此测试只证明协议与兼容映射，不证明任何角色的业务等级已全部验证。

因此 SUB-05-07 继续保持 PARTIAL PASS；剩余证据缺口收窄为：从现有角色库/故事材料中找到一个低杠杆或一次性角色的真实事件正例，并由实际调用方回放 v1.2 结果。没有样本时保持 UNKNOWN，不造角色。


### R6 补充｜找回既有 FUNCTIONAL 候选 CH-009

只读检索现有角色库后，发现原结论“功能角色正例缺失”说得过头。已有候选：
- **CH-009 旧轨引路员**：角色卡明确写作“功能明确的通道工作人员”，定位为普通、可靠、不抢主角识别中心的功能型配角。
- 角色卡候选事件：旧轨错位时，角色用身体与导向杆建立临时边界；但是否与黎黎隆相遇、谁改变了谁什么，原卡明确待剧情卡验证。
- 故事前提池 A8：导向板二十年指向正确路线，今天指向地图上不存在的路；它仍从不出错。此为一句话钩子，不是完整事件回执。

因此当前映射为：
- `character_position=NPC`（角色卡已明确为配角）
- `narrative_leverage=UNKNOWN`（未见其选择实际改变事件条件的场景证据）
- `recurrence_status=UNKNOWN`（无反复登场必要性证据）
- `story_function_events`：候选“公共通道引导/路线边界建立”，状态 CANDIDATE；缺真实 scene/event_id、前后状态和替代成本证据。
- `world_bearing`：候选公共通行接口；不由职业名自动升级为已验证 MECHANISM。

**修正状态**：`FUNCTIONAL_CANDIDATE_FOUND / EVENT_VALIDATION_MISSING`。不是“没有功能角色”，而是“已有功能型配角设计，但还没有实际剧情事件证明它的杠杆和可替代性”。

最小反证门：
1. 若移除 CH-009，其他工作人员/静态导向板可低成本完成同一通行指引，且事件的目标、路径、资源、关系和结果不变，则该场景中的功能是可替代的；这只能证明该场景功能低杠杆，不能把角色永久定为低级。
2. 若 CH-009 自主决定开放/封闭未登记路线，改变主角进入条件、风险或事件结果，则该场景可出现 KEY 杠杆；不能因其职位是配角而排除。
3. 负控：只增加一条说明信息，未改变任何选择或状态，不算 KEY 证据。

以上1–3为待执行的单变量场景检验，不是已发生剧情、不写入 Canon。CH-009保持STAGING，未改角色卡或故事正本。
