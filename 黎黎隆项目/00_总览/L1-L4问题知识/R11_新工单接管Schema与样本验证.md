---
title: R11｜新工单接管 Schema 与样本验证
tags: [problem-state, issue-intake, json-schema, r11]
date: 2026-12-12
parent_issue: 674-294
---

# R11｜新工单接管 Schema 与样本验证

## 目标

把 R10 的人工分类合同变成机器可读字段合同，明确区分 record_type、problem_status、Linear 原生状态、intake_state、execution_state 和体量。

## 交付

- [LINEAR_ISSUE_INTAKE_SCHEMA_v1.json](https://github.com/lukunanaron674-stack/-ten-yuan-vault/blob/main/00-中枢索引/LINEAR_ISSUE_INTAKE_SCHEMA_v1.json)
- Commit：`e851b338e5d18825e0791e06bf4660134505bd88`
- JSON Schema：Draft 2020-12
- 七种记录类型：CANDIDATE_ROOT / FORMAL_PROBLEM / SUBPROBLEM / EXECUTION_TASK / SESSION_SNAPSHOT / DUPLICATE_ALIAS / EVIDENCE_ARTIFACT

## 三个真实样本校验

| Linear | 类型 | 关键约束 | 结果 |
|---|---|---|---|
| 674-389 | CANDIDATE_ROOT | 独立根理由、relatedTo、CANDIDATE、未拍板不派工 | PASS |
| 674-390 | SESSION_SNAPSHOT | problem_status=null、ARCHIVE_PENDING、不派工 | PASS |
| 674-391 | DUPLICATE_ALIAS | canonical_target=674-4、DUPLICATE_RESOLVED、不派工 | PASS |

Schema 条件与三份 example 的字段逻辑检查 3/3 PASS。此为本地字段条件回归，不冒充 Linear API 自动创建拦截。

## 强制分域

- Problem State：CANDIDATE / OPEN / VERIFY / BLOCKED / DONE / REJECTED。
- Linear Issue State：Linear 自身状态，不映射覆盖 Problem State。
- Intake State：PENDING_TRIAGE / PENDING_USER_DECISION / LINKED / ARCHIVE_PENDING / DUPLICATE_RESOLVED 等。
- Execution State：READY / START / PROGRESS / VERIFY / WAIT；START 之后必须有真实 run_id。
- Volume：Z/W/D/M 独立量尺，带 scale_version、value_state、value、unit、rationale、evidence_refs。

## R11 结论

- **完成：** 机器可读 Schema 已入 GitHub；三类真实样本字段逻辑检查 3/3 通过。
- **未完成：** Schema 尚未接入本机/WorkBuddy/Linear 的真实创建前拦截器；目前是规范与校验合同，不宣称自动阻止创建。
- **未修改：** 674-389/390/391 的 Linear 原生状态、父子关系和重复关系。

## 下一轮

R12：检查 294 当前注册器/写回器是否存在可复用入口；复用现有脚本或 Skill，在创建前执行 Schema 验证，创建后读回 Linear 的 status/parent/relations，并把失败记录留在原注册表。若没有可安全复用的入口，只提交最小适配方案，不重写整套注册器。
