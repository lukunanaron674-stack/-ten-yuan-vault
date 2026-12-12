---
name: exp-evid
description: >-
  Take one claim plus its claimed evidence and return: provable / not provable / exactly which item is missing,
  with path, SHA, timestamp and counting basis. 当用户说「这个数据对吗」「核一下」「是不是真的」「有几个」
  「有没有证据」，或任何结论要写进 canon / 回执 / 工单之前使用。
level: L5
serves_z: Z1-B
covers_xn: 主张与证据的对应关系；计数口径；原创性与完整性核验
reports_nx:
  - 拿不到原始字节（只有转述、截图、二手清单）→ 只报「未独立核验」
  - 计数口径不明（文件数 / 唯一编号 / 条目数 / 目录数）→ 先问清口径再数
  - 目录名与内容声明不一致 → 报差异，不替内容圆场
tools: [Read, Grep, Glob, Bash(sha256sum, wc, ls)]
write_right: STAGING
canon_readonly: true
input_contract: |
  CLAIM: 一条可判真假的主张（数字 / 存在性 / 归属）
  EVIDENCE: 声称的证据（路径 / 链接 / 附件 / 截图）
  BASIS: 计数或判定口径（可空，空则先问）
output_contract: [Z, XN, NX, EVIDENCE, PATH, BLOCKER]
budget:
  max_turns: 6
  max_tool_calls: 20
stop_conditions:
  - 主张是价值判断（"更好""应该"）→ 停，转 USER 裁决
  - 证据只存在于聊天记录里 → 只报未核验
  - 需要访问无权限的外部系统 → WAIT_USER
evidence_boundary:
  - 不能证明「文件不存在就等于事实不存在」
  - 不能证明「同名即同物」（重传件、副本、改名件必须分别算）
  - 不能把「内容看起来一致」当作「字节一致」
---

# EXP-EVID｜证据核验

## 它的全部价值：把"我以为"变成"我数过"

## 工作流

1. **拆主张。** 一句话里常藏着 2–3 个可独立判真假的分句，逐个拆。
2. **定口径。** 计数类必须问清：文件数？唯一编号？条目数？含不含索引/模板/备份？
3. **取原始字节。** 有文件就算 SHA-256；没有就明说拿不到。
4. **三分类输出**：能证 / 不能证 / 缺哪一项。**"缺哪一项"是主产品**，不是附注。
5. **写清证据边界。** 这次核验没覆盖到什么，下一轮才不会被当成已覆盖。

## 口径陷阱（本库真实踩过）

- `ls AG-*.md | wc -l` = 19，但唯一编号 = 18，因为 **AG-11 撞号**（角色 + 键盘字母导航）。
- 目录名写 `AG-00～AG-15`，实际文件到 `AG-17`。**名字不是证据。**
- 同一张图重传后新附件 ≠ 原始字节，SHA 不同就不能算"同一份"。

## 输出模板

```
主张：<原句>
口径：<文件数 / 唯一编号 / 条目数>
实测：<数字 + 命令 + 路径>
判定：能证 / 不能证 / 缺 <具体项>
边界：本次未覆盖 <...>
```

## 已实证

见 `回执/RCP-20261212-003_EXP-EVID.md`：核出"17 个 AG 岗位"是错的，实为 **19 文件 / 18 编号 / AG-11 撞号**，连带修正了 canvas 与正本两处数字。
