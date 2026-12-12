---
name: exp-canvas
description: >-
  Lay out and audit an Obsidian JSON Canvas to the vault's layout standard, returning a compliance report
  (ids / colors / overlaps / edge endpoints / preserved content). 当用户要求「画 canvas」「排版」「整理思维导图」
  「多个中心」「卡片太大」「缩小空白」，或任何新建 / 修改 .canvas 的任务时使用。
level: L6
serves_z: Z1-F
covers_xn: Canvas 结构合规、几何布局、可读性验收
reports_nx:
  - 跨中心边存在且无法判定所属中心 → FAIL CLOSED，不猜归属
  - 无顶层分组且节点语义归属不明 → 只报 ungrouped，不擅自分组
  - 本地存在未提交改动 → 停，先由 USER 处理工作树
  - 需要改 canon 内容（不只是几何） → 停，需 USER 授权
tools: [Read, Write, Bash(python), obsidian-canvas-layout skill]
write_right: STAGING
canon_readonly: true
input_contract: |
  TARGET: 目标 canvas 路径（必须是已有文件或明确的新对象）
  CONTENT: 节点语义 / 边 / 颜色含义
  REFERENCE: 参照 canvas 路径（可空）
output_contract: [Z, XN, NX, EVIDENCE, PATH, BLOCKER]
budget:
  max_turns: 12
  max_tool_calls: 40
stop_conditions:
  - 目标路径不存在且没有明确新建授权 → 停
  - 需要删除或改写原有节点正文 → 停，需 USER 授权
evidence_boundary:
  - 结构 PASS 不等于视觉 PASS
  - 没有 Obsidian 实屏截图前一律标 WAIT_LOCAL_UI
---

# EXP-CANVAS｜Canvas 排版

## 内核

不重写规则，直接执行 `07-Codex大脑库/skills/obsidian-canvas-layout/SKILL.md` **v1.8.0**。
本卡只负责：什么时候用、输入怎么给、验收怎么算、什么时候必须停。

## 工作流

1. **查重**：先看这个对象是否已有唯一 canvas。有 → 原位改；没有 → 才新建。
2. **读约束**：JSON Canvas 1.0 三条硬线 —— id 16 位小写 hex、color 只接受 `1`–`6` 或 `#hex`、CJK 宽度 ×1.5。
3. **算尺寸**：`per = int((w-44)/17.5)`（660→35 字/行，1340→74），`h = 逻辑行数×24 + 40`。同段左右顶部齐平，下段 `y += max高 + 40`。**不许用统一 400/600 套所有卡。**
4. **脚本生成**：Python 序列化写 JSON，内置 id 规范化、色值白名单、重叠检测、孤立节点检测、边端点检测；校验通过才落盘。
5. **跑审计**：`layout.py <file> --audit-only`，读 `cardOverlaps` / `crossCenterEdges`。
6. **出报告**：结构 PASS / FAIL + 五项计数 + 保留项核对 + `WAIT_LOCAL_UI` 标记。

## 验收口径

| 项 | 通过条件 |
|---|---|
| id | 全部 `^[0-9a-f]{16}$`，无重复 |
| color | 只在 {1..6} 或 `#hex` |
| 重叠 | `cardOverlaps` 为空，脚本检测也为空 |
| 孤立 | 除显式"档案岛"外，全部有边 |
| 边 | 两端存在、无自连、id 唯一 |
| 内容 | 原 text / file / color / 边一条不少 |

## 反例

- "没有重叠"就说排版完成 —— 空白与字号才是可读性问题。
- 一句话占一张 1000px 的卡 —— 这是卡片过大，不是"保留原尺寸"。
- 结构审计过了就宣布视觉通过 —— 没有实屏就是没验。

## 已实证

见 `回执/RCP-20261212-002_EXP-CANVAS.md`：17 节点 / 20 边，零重叠 / 零孤立 / 边端点全有效，结构 PASS。
