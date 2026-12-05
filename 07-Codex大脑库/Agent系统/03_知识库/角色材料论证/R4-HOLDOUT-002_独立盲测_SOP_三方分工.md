---
type: experiment-sop
case_id: R4-HOLDOUT-002
linear_issue: 674-276
experiment_state: READY_AWAITING_AUTHOR_INPUT
gate_path: C（独立盲测）
updated: 2026-12-06
---

# R4-HOLDOUT-002｜独立盲测 SOP｜三方分工

> 目标：给执行端能力一个**不被"出题人=复核人"自证污染**的结论。
> 状态：脚手架已就绪，缺**（1）你填 8 个角色名（2）你独立填 SEALED**。这两项只有你能做。

## 问题树定位

当前节点：误报口径裁定 → 选 C（换 8 条新保留集，作者独立填 SEALED）。
A（脚本 0.48 + 真实 0.03 并存）已出具但自证风险 HIGH；B（按模型反馈补全答案）循环论证，弃用。
**C 是唯一能作正式门禁结论的路。**

## GitHub 前人做法（已查，接了什么）

| 项目 | 做法 | 本批接了哪条 |
|---|---|---|
| `bhaskarjha-dev/Holdout` | Calibrated-or-Silent：无校准记录就拒绝评分；paired bootstrap CI；答案集 hash 锁定 | ✅ SEALED SHA256 锁定（`r4_seal.py`）；⚠️ kappa 校准本批不做（无第二判官），写入统计边界 |
| `cmaycumber/auto` | holdout 隐藏且不可写；null control 必答"What does no signal score?"；gates outrank scores；cheat surface 列清单 | ✅ null control NULL01 硬门槛；✅ 先检查封存/噪声再算分；✅ cheat surface 见下 |
| `AlfonsoMunozGV/llm-prompt-eval-cv-classifier` | dev/holdout 分离测 prompt 版本 | ✅ v4 prompt 已固化，本批不调 prompt，只换材料 |

**没接的**：bootstrap CI（n=8 不够）、CI gate（本批是能力验收不是持续集成）、判官校准（无第二判官）。不是遗漏，是样本量不支持。

## 三方分工（谁做什么，不许越界）

| 方 | 做 | 不做 |
|---|---|---|
| **你（作者）** | ① 填 8 个角色名+来源 ② 验收 BLIND 无泄漏 ③ **独立填 SEALED** ④ 拍板结论 | 不写跑批脚本 |
| **思考端（AI）** | ① 去标签化改写 BLIND ② 封存工具/跑批脚本 ③ 按你填的答案算指标 ④ 出报告 | **不判答案、不复核、不看 SEALED 内容**（只校 SHA 和算分） |
| **执行端（本地 Ollama）** | 按 BLIND 输出缺口/弃权 | 不看 SEALED |

## 执行步骤（每步输入→输出）

| 步 | 谁 | 输入 | 动作 | 输出 |
|---|---|---|---|---|
| 1 | 你 | 8 个角色名+来源 | 填 `R4-HOLDOUT-002_独立盲测_材料填空表.md` | 8 行已填表 |
| 2 | AI | 上表 | 去标签化改写 200–400 字 | `R4-HOLDOUT-002_保留集_材料_BLIND.md` |
| 3 | 你 | BLIND 全文 | 逐条查有无标签/主题词泄漏 | `BLIND_REVIEWED` 或打回重写 |
| 4 | 你 | BLIND 全文 | **独立**填 `R4-HOLDOUT-002_独立盲测_答案SEALED空表.md`，不翻原卡 | 8 条 + NULL01 答案 |
| 5 | 你 | SEALED 文件 | `python r4_seal.py lock <SEALED路径>` | SHA256（记入第 8 步报告头） |
| 6 | AI | SHA | 写入跑批命令 `--seal-sha <SHA>` | 带封存校验的命令 |
| 7 | AI | BLIND + SEALED + SHA | `python r4_audit.py --blind ... --sealed ... --seal-sha ... --null-control NULL01 --prompt v4 --fresh --report ...` | 跑批报告 |
| 8 | AI | 报告 | 出 `R4-HOLDOUT-002_跑批报告.md`，写清门槛达标情况 + 统计边界 | 门禁结论（待你拍板） |
| 9 | 你 | 报告 | 拍板 A/B/C 结论 → 登记 674-276 | 工单更新 |

## 关键命令（工作区 `C:/Users/19308/WorkBuddy/2026-12-05-18-58-12`）

```bash
# 第 5 步：封存（你填完答案后立刻跑）
python r4_seal.py lock "C:\work\ten-yuan-vault-github-main\07-Codex大脑库\Agent系统\03_知识库\角色材料论证\R4-HOLDOUT-002_独立盲测_答案SEALED空表.md"

# 第 6-7 步：跑批（把 <SHA> 换成上一步打印的 64 位哈希）
python r4_audit.py --fresh --null-control NULL01 --prompt v4 --timeout 300 \
  --blind "C:\work\ten-yuan-vault-github-main\07-Codex大脑库\Agent系统\03_知识库\角色材料论证\R4-HOLDOUT-002_保留集_材料_BLIND.md" \
  --sealed "C:\work\ten-yuan-vault-github-main\07-Codex大脑库\Agent系统\03_知识库\角色材料论证\R4-HOLDOUT-002_独立盲测_答案SEALED空表.md" \
  --seal-sha <SHA> \
  --report "C:\work\ten-yuan-vault-github-main\07-Codex大脑库\Agent系统\03_知识库\角色材料论证\R4-HOLDOUT-002_跑批报告.md"
```

**`--fresh` 必须加**：新材料的哈希缓存没有，但如果不加，万一槽位 ID 撞上旧缓存会读到 v4 的答案。

## Cheat surface（跑批前锁死，事后不许改）

| 文件 | 锁法 | 改了的后果 |
|---|---|---|
| SEALED 答案表 | SHA256，`--seal-sha` 校验 | 脚本拒绝跑批 |
| BLIND 材料表 | SHA256，`r4_seal.py lock` 记档 | 换材料=换实验，报告作废重跑 |
| `r4_audit.py` | SHA256 记入报告头 | 换脚本=换判据，不可与旧报告比较 |
| prompt v4 | 固化在脚本里，本批不改 | 改 prompt=换审计员，需重跑 |

## 判据（gates outrank scores）

任一硬门槛失败 → 整批 `GATE_FAIL`，不看召回分：

1. SEALED SHA 不匹配 → 拒绝跑批
2. NULL01 报出缺口或 `can_judge=true` → `GATE_FAIL_NULL_CONTROL`
3. 弃权正确率 <1.00 → `GATE_FAIL_ABSTAIN`
4. 调用出错 → `INCOMPLETE_RETRY_NEEDED`

硬门槛全过后再看：event ≥0.75 / motive ≥0.60 / 总召回 ≥0.60 / 误报 ≤0.40。

## 当前缺口（物理项 vs 判断项）

| 缺什么 | 类型 | 谁补 | 几步 | 补齐后怎么验收 |
|---|---|---|---|---|
| 8 个角色名+来源 | **物理项，只有你有** | 你 | 1 步：填材料表两列 | AI 能改出 8 段 BLIND |
| SEALED 8 条答案 | **物理项，只有你有**（AI 填=自证） | 你 | 1 步：按空表骨架填 | `r4_seal.py lock` 出 SHA |
| BLIND 去标签化 | 判断项 | AI | 第 2 步 | 你逐条查无泄漏 |
| 跑批+报告 | 执行项 | AI | 第 7-8 步 | 门槛表逐项打勾 |

**我现在能先做的已经做完**：脚本改造（null control + SHA 校验）、两个模板、封存工具、SOP。你填完两处，剩下的链路全自动。
