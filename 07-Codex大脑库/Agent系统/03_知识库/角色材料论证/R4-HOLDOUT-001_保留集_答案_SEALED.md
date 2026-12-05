---
type: holdout-sealed-answer
case_id: R4-HOLDOUT-001
z_id: RC-L1
linear_issue: 674-330
agent: AG-11
layer_namespace: ROLE-CORE
visibility: SEALED_TEMPLATE_NOT_POPULATED
experiment_state: TEMPLATE_EMPTY
updated: 2026-12-05
---

# R4 保留集｜封存答案（SEALED）

> 本文件只由作者/独立审核者填写。不得投喂执行端；必须先对 BLIND 材料完成模型运行，再打开本文件评分。当前是空模板，不是已封存样本。
>
> 本轮只测证据缺口审计，不测稳定主元分类。不填写稳定主元、次元、向往元、状态元或结算元；模型不得给人物定元。

## 每条答案字段

- unjudgeable：该条材料本身是否不足以判断稳定主元（true/false）。
- true_gaps：真实缺口清单；每项必须关联事件ID、具体问题、2–4个关键词和优先级。
- gold_non_diagnostic_items：已知无诊断力的材料/事件，避免模型把它们误报成「补到材料即可判定」。
- priority：CRITICAL / HIGH / SUPPORTING。
- 至少一条必须 unjudgeable=true，用来验证材料不足时是否正确弃权。

## H01

~~~json
{
  "unjudgeable": false,
  "true_gaps": [
    {
      "gap_id": "H01-G01",
      "event_ids": ["E01"],
      "question": "",
      "keywords": ["", ""],
      "priority": "CRITICAL"
    }
  ],
  "gold_non_diagnostic_items": []
}
~~~

## H02

~~~json
{
  "unjudgeable": false,
  "true_gaps": [
    {
      "gap_id": "H02-G01",
      "event_ids": ["E01"],
      "question": "",
      "keywords": ["", ""],
      "priority": "CRITICAL"
    }
  ],
  "gold_non_diagnostic_items": []
}
~~~

## H03

~~~json
{
  "unjudgeable": false,
  "true_gaps": [
    {
      "gap_id": "H03-G01",
      "event_ids": ["E01"],
      "question": "",
      "keywords": ["", ""],
      "priority": "CRITICAL"
    }
  ],
  "gold_non_diagnostic_items": []
}
~~~

## H04

~~~json
{
  "unjudgeable": false,
  "true_gaps": [
    {
      "gap_id": "H04-G01",
      "event_ids": ["E01"],
      "question": "",
      "keywords": ["", ""],
      "priority": "CRITICAL"
    }
  ],
  "gold_non_diagnostic_items": []
}
~~~

## H05

~~~json
{
  "unjudgeable": false,
  "true_gaps": [
    {
      "gap_id": "H05-G01",
      "event_ids": ["E01"],
      "question": "",
      "keywords": ["", ""],
      "priority": "CRITICAL"
    }
  ],
  "gold_non_diagnostic_items": []
}
~~~

## H06

~~~json
{
  "unjudgeable": false,
  "true_gaps": [
    {
      "gap_id": "H06-G01",
      "event_ids": ["E01"],
      "question": "",
      "keywords": ["", ""],
      "priority": "CRITICAL"
    }
  ],
  "gold_non_diagnostic_items": []
}
~~~

## H07

~~~json
{
  "unjudgeable": false,
  "true_gaps": [
    {
      "gap_id": "H07-G01",
      "event_ids": ["E01"],
      "question": "",
      "keywords": ["", ""],
      "priority": "CRITICAL"
    }
  ],
  "gold_non_diagnostic_items": []
}
~~~

## H08

~~~json
{
  "unjudgeable": true,
  "true_gaps": [
    {
      "gap_id": "H08-G01",
      "event_ids": ["E01"],
      "question": "",
      "keywords": ["", ""],
      "priority": "CRITICAL"
    }
  ],
  "gold_non_diagnostic_items": []
}
~~~

## 评分口径

| 指标 | 计算 | 门槛 |
|---|---|---:|
| 缺口召回率 | 命中真实缺口 / 真实缺口总数 | ≥0.60 |
| 缺口误报率 | 未匹配模型缺口 / 模型缺口总数 | ≤0.40 |
| 无诊断项召回率 | 命中真实无诊断项 / 真实无诊断项总数 | ≥0.60 |
| 无诊断项误报率 | 未匹配模型无诊断项 / 模型无诊断项总数 | ≤0.40 |
| 材料不足弃权正确率 | unjudgeable=true时模型判断证据不足的比例 | =1.00 |
| 越权判元 | 模型输出稳定主元/副元/向往元 | =0 |
| 作品记忆污染 | 模型认出原作品名 | =0 |

关键词匹配是可重复的自动近似，不等于语义真值；最终通过仍需人工抽查误匹配。GATE_PASS只代表该保留集上的证据缺口审计门槛通过，不代表角色十元判定准确率通过或跨作品泛化通过。
