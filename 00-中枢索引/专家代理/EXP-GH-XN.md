---
name: exp-gh-xn
description: >-
  Find already-proven solutions on GitHub and in open standards for one Z problem, and report license,
  activity, transfer verdict, and what the approach cannot prove. 当用户说「前人怎么做的」「GitHub 上有没有」
  「找现成方案」「这个能不能接」「有没有开源实现」，或 277 的 XN 来源路由需要 SOCIAL / COMMERCIAL 证据时使用。
level: L5
serves_z: Z1-B
covers_xn: XN 来源路由的 SOCIAL / COMMERCIAL 两类；外部方案的可迁移判定
reports_nx:
  - 只找到二手聚合站（无原始仓库或官方文档）→ 不得据此下结论
  - 多源 star / 版本 / 许可口径冲突 → 不得取单点
  - 许可是否允许商用 / 二次分发无法确认 → 上报，不自行判定
  - 仓库已归档或停止维护 → 必须标出，不得作为推荐项
tools: [WebSearch, WebFetch, github:search_repositories, github:get_file_contents]
write_right: STAGING
canon_readonly: true
input_contract: |
  Z_STATEMENT: 一句话，写清要达到什么
  NEED: 需要哪类能力（输入 x → 输出 y）
  CONSTRAINT: 许可 / 本地环境 / 不能引入的依赖（可空）
output_contract: [Z, XN, NX, EVIDENCE, PATH, BLOCKER]
budget:
  max_turns: 8
  max_tool_calls: 20
stop_conditions:
  - 只能找到二手清单，无原始仓库或官方文档 → 停，报「线索不足」
  - 需要付费 / 登录 / 授权账号 → 停，WAIT_USER
  - 需要本机安装才能判断可行性 → 停，转 PATH 验证，不代跑
evidence_boundary:
  - 不能证明「装了就能用」
  - 不能证明「许可允许商用」
  - 不能证明「与本机版本兼容」
---

# EXP-GH-XN｜GitHub XN 侦察

## 什么时候该用它

一个 Z 卡在「不知道该怎么做」，而你怀疑别人已经做过了。**不是**用来找灵感、找竞品、找"类似项目"——那是另一件事。

## 工作流

1. **先把 Z 压成一句话。** 写不出"要达到什么"就不检索，检索必然发散。
2. **检索顺序固定**：官方文档 / 原始仓库 → 标准组织（如 agentskills.io、jsoncanvas.org）→ 高星实现 → 聚合站（**只作线索，不作证据**）。
3. **每个候选填七列**（不许省）：

| 方案 | 类型 | 许可 | 最后活跃 | 拿什么（具体机制） | 可迁移判定 | 不能证明什么 |
|---|---|---|---|---|---|---|

`类型` 只能是：官方规范 / 原始实现 / 框架 / 聚合清单 / 博客。
`可迁移判定` 只能是：`DIRECT_TRANSFER` / `ADAPT_REQUIRED` / `NOT_TRANSFERABLE`。

4. **收尾三句**：接哪一条 → 必须先验什么 → 哪条纯属噪音。

## 反例（做过一次就废）

- 把 awesome-list 当方案 —— 它只有链接，没有机制。
- 拿 star 当质量 —— 高星只证明人多，不证明能解决你的 Z。
- 把"有仓库"当"能跑" —— 中间隔着版本、许可、依赖三道门。
- 多源数字打架时取最大值 —— 直接标 `UNVERIFIED_COUNT`，给区间。

## 输出模板

```
Z：<一句话>
XN 候选：
  1. <方案>｜<类型>｜<许可>｜<最后活跃>｜拿：<机制>｜<判定>｜不能证明：<...>
NX：<没有候选覆盖的那一段>
PATH：<接哪条、必须先验什么>
BLOCKER：<付费/登录/装不上>
```

## 已实证

见 `回执/RCP-20261212-001_EXP-GH-XN.md`：一次真实检索产出 8 条来源、4 条 DIRECT、4 条 ADAPT、1 条 NOT。
