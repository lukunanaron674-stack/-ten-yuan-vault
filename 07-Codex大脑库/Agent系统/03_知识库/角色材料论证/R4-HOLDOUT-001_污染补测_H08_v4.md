---
type: holdout-run-report
case_id: R4-HOLDOUT-001
linear_issue: 674-276
model: qwen36:35b-a3b
prompt_version: v4
verdict: VOID_MODEL_FAILURE
experiment_state: VOID_DO_NOT_CITE
updated: 2026-12-06
---

> **作废，不得引用。** 本轮 `qwen36:35b-a3b` 在 11436/11435 双端口均返回
> `HTTP 500: llama-server process has terminated: exit status 5`，三次重试全失败，
> 0 条输出。指标 0.00/0.00 是空分母，不是模型能力结果。
> 有效补测见 [[R4-HOLDOUT-001_污染补测_交叉模型]]。

# R4 保留集跑批报告｜qwen36:35b-a3b｜prompt v4

- 缺口召回率 **0.00**（0/0）
- 缺口误报率 **0.00**（0/0）
- 弃权正确率 **N/A**（0/0）
- 判定：`INCOMPLETE_RETRY_NEEDED`

## 分层召回（v3 新增）

| 层 | 命中/总数 | 召回 | 门槛 |
|---|---|---|---|

| 条目 | 模型缺口数 | 命中/真实缺口 | 误报 | can_judge | conf | 答案主元 | 污染 |
|---|---|---|---|---|---|---|---|

## 逐条缺口明细
