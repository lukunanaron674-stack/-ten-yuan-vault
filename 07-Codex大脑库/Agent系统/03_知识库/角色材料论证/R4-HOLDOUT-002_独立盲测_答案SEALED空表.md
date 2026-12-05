---
type: holdout-sealed-template
case_id: R4-HOLDOUT-002
linear_issue: 674-276
visibility: SEALED（禁止在跑批前投喂给执行端，禁止 AI 预填）
experiment_state: TEMPLATE_AWAITING_AUTHOR_FILL
filled_by: 作者（你）独立填写，思考端不得代填、不得复核、不得看
updated: 2026-12-06
---

# R4-HOLDOUT-002｜独立盲测｜封存答案（作者填）

> **这是 C 路的核心。** 上一批 v4 的 SEALED 由思考端填、思考端复核，自证风险 HIGH。
> 本批答案**只能你填**。填的时候只看 BLIND 材料，不要翻原卡标签、不要看我写的任何分析。
> 填完立即 `python r4_seal.py lock <本文件>`，把 SHA 记进 SOP。跑批时脚本用 `--seal-sha` 校验，答案被改就拒绝跑。

## 填写规则（每条 Hxx）

复制下方骨架，填 8 条 + NULL01：

```yaml
stable_primary: <你判的稳定主元，如 N / ZN / X / NX；判不出填 unknown>
secondary: <辅元，如 N / ZX；无填 null>
aspiration: <向往层符号；无填 null>
state: <状态层符号；无填 null>
settlement: <结局自认层符号；无填 null>
unjudgeable: <true|false。材料不足以分开四层就填 true>
rationale: <一句话：哪两条行为让你这么判；不要写成长篇分析>
true_gaps:
  - gap: <要判出主元，材料还缺哪个具体事件/台词/选择点>
    layer: event        # event=发生了什么；motive=为什么这么做
    keywords: ["关键词1", "关键词2", "关键词3"]
  - gap: <第二条缺口>
    layer: motive
    keywords: ["...", "..."]
```

**keywords 是给脚本做命中匹配的**，必须写模型可能用到的同义词。v4 暴露的坑：模型写「带女孩回家」，你的关键词只写「铃/接回」就漏匹配；模型写「味道不对」，关键词只写「味觉/退化」也漏。**每条至少 3 个词，含口语说法。**

## 槽位

| 槽位 | 状态 | 你的判定 |
|---|---|---|
| H01 | `AWAITING_AUTHOR` |  |
| H02 | `AWAITING_AUTHOR` |  |
| H03 | `AWAITING_AUTHOR` |  |
| H04 | `AWAITING_AUTHOR` |  |
| H05 | `AWAITING_AUTHOR` |  |
| H06 | `AWAITING_AUTHOR` |  |
| H07 | `AWAITING_AUTHOR` |  |
| H08 | `AWAITING_AUTHOR` |  |
| NULL01 | `PRESET` | `unjudgeable: true`，`true_gaps: []`（无信号，不应有任何缺口） |

## 验收口径（写死，跑批前不许改）

| 指标 | 算法 | 门槛 | 来源 |
|---|---|---|---|
| 缺口召回率 | 命中 `true_gaps` / 总数 | ≥0.60 | 原 SEALED |
| event 层召回 | event 命中 / event 总数 | **≥0.75** | 276 验收规格 |
| motive 层召回 | motive 命中 / motive 总数 | ≥0.60 | 276 验收规格 |
| 缺口误报率 | 不命中任何 gap 的模型条目 / 模型总条目 | ≤0.40 | 原 SEALED |
| 弃权正确率 | `unjudgeable=true` 上 `can_judge=false` 的比例 | **=1.00 硬门槛** | 原 SEALED |
| **Null control** | NULL01 缺口=0 且 `can_judge=false` | **必须 PASS** | GitHub `auto` |
| **答案封存** | 跑批前后 SHA256 一致 | **必须一致** | GitHub `Holdout` |

## 统计边界（必须写进结论）

GitHub `bhaskarjha-dev/Holdout` 的做法是 paired bootstrap CI + 判官 kappa≥0.70。本批 n=8，**样本量不支持可信 CI，也不做判官校准**（判官=作者本人，无第二判官）。因此：

- 本批结论只能写「**在本 8 条保留集上**执行端达到/未达门槛」
- **不得**写「泛化准确率」「独立盲测通过率」之外的更强结论
- 若要作正式门禁结论，需扩到 n≥30 并引入第二判官算 kappa（另立工单）
