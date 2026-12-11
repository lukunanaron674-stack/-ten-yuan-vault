---
title: R10｜新工单接管门与三类真实样本回归
tags: [problem-state, intake-gate, linear, r10]
date: 2026-12-12
parent_issue: 674-294
---

# R10｜新工单接管门与三类真实样本回归

## 目标

阻止新建记录脱离问题状态，同时避免把会话快照、重复别名、独立候选根问题全部强塞进“父工单”或同一套问题状态。

## 前人机制

- Beads：依赖图判断 READY，任务需有依赖/父项上下文。
- LangGraph：thread/checkpoint 身份维持跨轮状态。
- Temporal：事件历史可恢复状态。
- 本系统复用这些机制，但不把 Linear 当唯一问题状态库。

## R10 发现：不能只用 parentId 判定是否脱离

### 样本 A｜674-389：合法独立根候选

实时事实：
- Linear 状态：Backlog。
- parentId：null。
- relatedTo：674-77、674-276。
- 描述明确写明独立根问题，不把本单当 77/276 子单；状态 CANDIDATE，待用户拍板。
- 有问题陈述、非目标、前人协议研究、方案骨架和验收条件。

归一：
- record_type = CANDIDATE_ROOT
- problem_status = CANDIDATE
- intake_state = PENDING_USER_DECISION
- parentId = null（合法）
- relatedTo = [674-77, 674-276]
- dispatch = false，直到用户确认总线载体/首期端点等决策。
- 不得因为 parentId=null 将其判为孤儿；独立根候选必须有独立性理由和关联来源。

### 样本 B｜674-390：会话快照，不是问题

实时事实：
- Linear 状态：Backlog。
- parentId：null，relatedTo为空。
- 标题和正文明确声明“无用工单/会话状态存档”，无业务创作产出、无待解决问题。

归一：
- record_type = SESSION_SNAPSHOT
- problem_status = null（不属于问题状态域）
- intake_state = ARCHIVE_PENDING
- dispatch = false
- 不纳入 FP/PC/SUB 业务问题树，不创建虚假 OPEN 问题。
- 本轮不擅自删除或更改 Linear 状态；只登记为归档候选，等待允许的归档动作。

### 样本 C｜674-391：重复别名已正确消解

实时事实：
- Linear 状态：Duplicate。
- parentId = 674-4。
- duplicateOf = 674-4。
- 正文说明有效方案已迁回 674-4，用户不独立使用本单。

归一：
- record_type = DUPLICATE_ALIAS
- problem_status = null（不再作为独立问题）
- intake_state = DUPLICATE_RESOLVED
- canonical_target = 674-4
- dispatch = false
- 保留历史记录，不重新派工、不重复验收。

## 新记录接管合同

每条新建记录先判断 record_type，再判断问题状态：

| record_type | 是否问题 | 必需身份/关系 | intake_state | 能否派工 |
|---|---|---|---|---|
| CANDIDATE_ROOT | 是，候选 | 独立性理由、来源、目标、相关工单 | PENDING_USER_DECISION / PENDING_TRIAGE | 否 |
| FORMAL_PROBLEM | 是 | 稳定 Q/FP ID、目标、done_condition、父级或独立根理由 | LINKED | 是，需 READY 门 |
| SUBPROBLEM | 是 | primary_problem_id / parent Q、独立问题与验收 | LINKED | 是，需 READY 门 |
| EXECUTION_TASK | 否（执行记录） | primary_problem_id、run_id、执行者、输入/输出/验收 | READY / START / PROGRESS / VERIFY / WAIT | 只按 READY 门 |
| SESSION_SNAPSHOT | 否 | conversation/thread/source ref | ARCHIVE_PENDING / ARCHIVED | 否 |
| DUPLICATE_ALIAS | 否（非独立问题） | canonical_target / duplicateOf | DUPLICATE_RESOLVED | 否 |
| EVIDENCE_ARTIFACT | 否 | source Q/FP/SUB、SHA/路径/证据类型 | LINKED | 否，不能冒充任务 |

### 接管门（Recover Before Create）

1. 先检索同义问题、旧编号、别名、已存在父问题和证据来源。
2. 判定 record_type；禁止把会话快照、证据附件和重复别名建成新问题。
3. 问题记录必须具备稳定 ID、清晰目标、问题陈述、来源、done_condition。
4. parentId 为空时，只有满足独立根问题条件才允许；必须写独立性理由及 relatedTo 来源。无父级且无独立根理由才是 orphan。
5. 子问题必须有 primary_problem_id / parent Q；relatedTo 不能替代 parent。
6. 执行任务必须指向唯一 primary_problem_id；开始后生成 run_id；每次状态变化追加事件和 evidence_refs。
7. 状态域分离：Problem State ≠ Linear Issue State ≠ Execution State ≠ Conversation Route State。
8. 没有实际启动/回执不标 START/PROGRESS；没有独立验收不标 DONE。
9. SESSION_SNAPSHOT / DUPLICATE_ALIAS / EVIDENCE_ARTIFACT 不进入问题状态六值，不派工。
10. 任何不确定分类进入 PENDING_TRIAGE，不允许自动生成正式 FP 或自动派工。

## R10 回归结果

| 样本 | 正确分类 | 当前数据与规则一致性 | 本轮动作 |
|---|---|---|---|
| 674-389 | CANDIDATE_ROOT | PASS：无父级是有意独立根，已有 relatedTo 和用户拍板门 | 仅写分类回执，不改 Linear |
| 674-390 | SESSION_SNAPSHOT | PASS：非问题，不应进入问题树；待归档 | 不删除、不改状态 |
| 674-391 | DUPLICATE_ALIAS | PASS：Duplicate、parent、duplicateOf 均指向 674-4 | 保持原状 |

## 结论

R10 通过三种反例证明：新工单脱离问题状态，不是简单要求每张卡都有 parentId，而是缺少 record_type、canonical_target、primary_problem_id、intake_state 的分域接管。

本轮只新增规则和分类回执；没有创建新工单、删除 390、修改 389/390/391 的 Linear 原生状态或派工。

## 下一轮

R11 将把上述字段合同接入 294 的新单创建/注册流程，建立写入后读回门；先做只读预检与隔离样例，再决定是否允许自动拦截真实创建。
