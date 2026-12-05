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
> 状态：**BLIND_APPROVED**（作者「你看着来」代拍板，8 人全确认，零泄漏扫描通过）。**封存答案填写器 `R4-HOLDOUT-002_封存答案填写器.html` 已就绪并通过端到端验证**（JS 语法 / 导出 YAML 可被 `r4_audit.py` 解析 / 渲染无角色名泄漏）。
> 现在只缺你一个动作：**独立填 SEALED**。SEALED 只有你能填，AI 代填就回到自证循环。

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
| 1 | AI | 详细卡池 94 张，排除 HOLDOUT-001 旧 8 人 | **已完成**：选 8 人（覆盖 5 主元）+ 去标签化 200–400 字 | `R4-HOLDOUT-002_保留集_材料_BLIND.md`（候选草稿，dry run 通过） |
| 2 | 你 | BLIND 候选全文 | ✅ **已完成**：「你看着来」代拍板，8 人全确认，零泄漏扫描通过 | `BLIND_APPROVED` |
| 3 | 你 | 已拍板 BLIND | 打开 `R4-HOLDOUT-002_封存答案填写器.html` 独立填 8 条，点导出（**不翻原卡、不看选角理由**） | 下载的 SEALED md |
| 4 | 你 | 下载的 SEALED md | 覆盖到 `R4-HOLDOUT-002_独立盲测_答案SEALED空表.md`，跑 `python r4_seal.py lock <路径>` | SHA256（记入报告头） |
| 5 | AI | SHA | 写入跑批命令 `--seal-sha <SHA>` | 带封存校验的命令 |
| 6 | AI | BLIND + SEALED + SHA | `python r4_audit.py --blind ... --sealed ... --seal-sha ... --null-control NULL01 --prompt v4 --fresh --report ...` | 跑批报告 |
| 7 | AI | 报告 | 出 `R4-HOLDOUT-002_跑批报告.md`，写清门槛达标情况 + 统计边界 | 门禁结论（待你拍板） |
| 8 | 你 | 报告 | 拍板结论 → 登记 674-276 | 工单更新 |

## 关键命令（工作区 `C:/Users/19308/WorkBuddy/2026-12-05-18-58-12`）

```bash
# 第 3 步：双击 R4-HOLDOUT-002_封存答案填写器.html，填完点「导出 SEALED 文件」
# 把下载的文件覆盖到：
#   C:\work\ten-yuan-vault-github-main\07-Codex大脑库\Agent系统\03_知识库\角色材料论证\R4-HOLDOUT-002_独立盲测_答案SEALED空表.md

# 第 4 步：封存（覆盖后立刻跑，打印的 SHA 发我）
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

## 选角候选（AI 已提，待你拍板）

从 94 张详细卡里排除 HOLDOUT-001 旧 8 人后选 8，覆盖 5 个主元：

| 槽位 | 候选角色 | 主元（**仅选角多样性，不是答案线索**） | 为什么选 |
|---|---|---|---|
| H01 | 森岛帆高《天气之子》 | n | 离家/持枪/冲天三段行动链齐 |
| H02 | 古斯塔夫《布达佩斯大饭店》 | zn | 体面在暴力下是否保持，诊断力强 |
| H03 | 刘建明《无间道》 | xn | 规则作面具，与 HOLDOUT-001 无重叠 |
| H04 | 恩尼斯《断背山》 | n | 「能承载但不公开」双选择点 |
| H05 | 艾米丽《天使爱美丽》 | nz | 暗中给予 vs 交出自己，动机层清楚 |
| H06 | 李慕白《卧虎藏龙》 | zn | 收徒/开口两个中段选择点 |
| H07 | 麦克墨菲《飞越疯人院》 | z | 反抗后手术，前后行为断裂可测 |
| H08 | 王佳芝《色戒》 | z | 「快走」一句话的转折事件明确 |

**这些主元标注是给你排除"全选同类"用的，不是给你填 SEALED 用的。** 填答案时只看 BLIND 正文，把这张表遮住。

## 当前缺口（物理项 vs 判断项）

| 缺什么 | 类型 | 谁补 | 状态 | 补齐后怎么验收 |
|---|---|---|---|---|
| 8 个角色名+来源 | ~~物理项~~ | AI 代填 | ✅ **已完成**（候选草稿） | 你说「就这批」或换谁 |
| BLIND 去标签化 | 判断项 | AI | ✅ **已完成**，dry run 通过（8 条 221–254 字） | 你逐条查无泄漏 |
| BLIND 拍板 | 判断项 | 你 | ✅ 已完成（「你看着来」） | `BLIND_APPROVED` |
| SEALED 8 条答案 | **物理项，只有你有**（AI 填=自证） | 你 | ⏸ **唯一缺口** | `r4_seal.py lock` 出 SHA |
| 跑批+报告 | 执行项 | AI | 待触发 | 门槛表逐项打勾 |

**我现在能先做的已全部做完**：脚本改造（null control + SHA 校验）、封存工具、8 条 BLIND 已拍板、本地填写器（端到端验证通过）、SOP。**只剩你填 SEALED 一个动作**，填完发我 SHA，跑批到归档全自动。
