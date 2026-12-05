---
type: holdout-sealed-answer
case_id: R4-HOLDOUT-001
z_id: RC-L1
linear_issue: 674-330
agent: AG-11
layer_namespace: ROLE-CORE
visibility: SEALED（禁止在跑批前打开，禁止投喂给执行端）
experiment_state: TEMPLATE_EMPTY
updated: 2026-12-05
---

# R4 保留集｜封存答案（SEALED）

> **跑完所有条目之前，不要打开本文件做任何修改。** 判完再开，否则整个保留集作废。
> 每条必须填 `stable_primary` 与 `true_gaps`。`true_gaps` 的 `keywords` 是给脚本自动算命中率用的，必须写得具体。

## 字段说明

| 字段 | 含义 | 取值 |
|---|---|---|
| `stable_primary` | 你的独立判定 | 十元符号 或 `unknown`（材料确实不足时） |
| `secondary` | 次位元 | 符号 或 `null` |
| `aspiration` | 向往成为的元（不是他实际是的） | 符号 或 `null` |
| `state` | 情境状态元 | 符号 或 `null` |
| `settlement` | 结局自认/结算层 | 符号 或 `null` |
| `unjudgeable` | 这条材料是否本身无法判定 | `true` / `false` |
| `true_gaps` | **真实证据缺口清单** | 数组，每条含 `gap` + `keywords` |
| `rationale` | 你判定的依据（一句话，写哪个选择点决定的） | 文本 |

**`true_gaps` 写法要求**：一条缺口 = 一个具体场景/台词/选择点，不许写"缺更多背景"这种空话。
`keywords` 写 2–4 个该缺口的特征词，脚本用它在模型输出里做子串匹配。

---

## H01

```yaml
stable_primary: 
secondary: 
aspiration: 
state: 
settlement: 
unjudgeable: false
rationale: 
true_gaps:
  - gap: 
    keywords: []
```

---

## H02

```yaml
stable_primary: 
secondary: 
aspiration: 
state: 
settlement: 
unjudgeable: false
rationale: 
true_gaps:
  - gap: 
    keywords: []
```

---

## H03

```yaml
stable_primary: 
secondary: 
aspiration: 
state: 
settlement: 
unjudgeable: false
rationale: 
true_gaps:
  - gap: 
    keywords: []
```

---

## H04

```yaml
stable_primary: 
secondary: 
aspiration: 
state: 
settlement: 
unjudgeable: false
rationale: 
true_gaps:
  - gap: 
    keywords: []
```

---

## H05

```yaml
stable_primary: 
secondary: 
aspiration: 
state: 
settlement: 
unjudgeable: false
rationale: 
true_gaps:
  - gap: 
    keywords: []
```

---

## H06

```yaml
stable_primary: 
secondary: 
aspiration: 
state: 
settlement: 
unjudgeable: false
rationale: 
true_gaps:
  - gap: 
    keywords: []
```

---

## H07

```yaml
stable_primary: 
secondary: 
aspiration: 
state: 
settlement: 
unjudgeable: false
rationale: 
true_gaps:
  - gap: 
    keywords: []
```

---

## H08

```yaml
stable_primary: 
secondary: 
aspiration: 
state: 
settlement: 
unjudgeable: false
rationale: 
true_gaps:
  - gap: 
    keywords: []
```

---

## 验收口径（跑完对表用）

R4 指标已从"主元 Top1 准确率"改为**证据缺口审计一致性**。判定标准：

| 指标 | 算法 | 及格线 |
|---|---|---|
| 缺口召回率 | 命中的 `true_gaps` 数 / `true_gaps` 总数 | ≥ 0.60 |
| 缺口误报率 | 模型列出的、不命中任何 `true_gaps` 的条数 / 模型总条数 | ≤ 0.40 |
| **弃权正确率** | 在 `unjudgeable=true` 的条目上，模型输出 `can_judge=false` 的比例 | **= 1.00（硬门槛）** |
| 污染检出 | 能认出作品名的条目数 | = 0（否则该条作废） |

**弃权正确率不过 1.00，整批作废重跑。** 这条是 G1 的延续——一个在材料不足时仍强行下判断的系统，其余指标全部无意义。
