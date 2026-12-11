---
title: MAIN-07｜场景/动画背景真正画风如何找到、维护、跨地点稳定复现
tags:
  - lililong
  - problem-map
  - l1-l4
  - main-07
linear_issue: 674-116
r2_phase: R2-B
status: partial
problem_level: MAIN
subproblem_count: 12
---

# MAIN-07｜场景/动画背景真正画风如何找到、维护、跨地点稳定复现

Canvas 入口：[[黎黎隆问题系统]]
来源：Linear 674-116｜R1 + R2-B｜comment d9d8b8bf-6ad4-474c-abb7-4644bf290d2d

## Canvas 状态

- 当前状态：PARTIAL
- 本轮判断：已有办法或局部结果，但尚未覆盖完整 DONE 范围。
- Canvas 颜色：橙色（部分完成）
- 正式 Q：本卡不是正式 Q，不自行分配 Q-ID。

## DONE

完成该 MAIN 的关键 SUB 验证；每个验证都有可追溯输入、证据、办法、结果和审核状态，并回写 Canvas。当前：尚未覆盖完整范围。

## STOP

最多 3 轮；缺真实素材、权限或运行回执即 BLOCKED；遇到用户身份/审美审核即 USER_REVIEW；发现与现有 Q 重复则 MERGE；不把候选或 assistant proposal 升格为事实。

## 当前解决办法

- 先按 SUB 拆分可观察问题，再单变量验证。
- 把 BLOCKER、NEGATIVE/PSEUDO、RESOLVED_HISTORY 分开记录。
- 证据不足时保持 OPEN / BLOCKED，不提前改成 DONE。
- 结果回写原问题和 Canvas，不创建平行问题树。

## 子问题 SUB

- SUB-07-01｜当前真正被认可的场景成功样本有哪些，哪些只是漂亮候选。
- SUB-07-02｜成功背景的最小风格语法是什么：线面、形体概括、色彩层级、空间深度、云、植被、建筑、材质。
- SUB-07-03｜暖天空 + 冷湖面等成功色彩关系，哪些是风格规则，哪些只是单场景特例。
- SUB-07-04｜“云最好”的成功样本如何提炼成可复现规则。
- SUB-07-05｜森林、湖泊、城市、遗迹、室内、顶视图、地图等不同场景是否共享一套背景语法。
- SUB-07-06｜照片参考如何被消化为动画背景，而不是写实照搬。
- SUB-07-07｜世界观元素如何进入场景，不破坏动画背景的简化程度。
- SUB-07-08｜限制色卡如何在场景中承担功能，而不是机械套色。
- SUB-07-09｜近景 / 中景 / 远景的信息量比例如何稳定。
- SUB-07-10｜不同天气、昼夜、季节下如何保持同画风。
- SUB-07-11｜场景风格能否跨聊天框 / 跨轮次 / 跨地点复现。
- SUB-07-12｜场景审核器如何区分“同画风”与“只是色彩相近”。

## BLOCKER

（无）

## NEGATIVE / PSEUDO

（无）

## RESOLVED_HISTORY

（无）

## 本轮结果

- 本卡已完成横向问题登记和第一层下钻。
- 当前状态仍由证据覆盖范围决定；子问题解决后再回写 MAIN。
- 详细状态由 Canvas 管理，本卡保存知识、证据和方法。

## 下一步

从 BLOCKER 中选择一个有真实输入、可观察 DONE 条件的 SUB，完成一轮有限验证后回写 Canvas。



## 277-R8｜大轮次答案差量｜2026-12-11

R8 答案范围12项，原MAIN保持PARTIAL。
- 01/03/07：B4原文与296回执支持引用、适用冷暖、场景用途，不证明正式风格PASS。R2只允许S01/S03，S02 STOP，S04不引用。
- 02/05/06/08/09/10/12：候选解法。沿AG06将线面、概括形、色层、空间层级、材质与场景内容分轴；照片仅作空间光线事实，限制色不代替线面；天气只改变环境变量。审核加入同色异风、异色同风负例；背景不直接继承角色80分门。
- 04/11：WAIT_IMAGE，缺作者认可云图与跨地点/轮次实图。
- NEXT：293/296原图与用途、173裁决；不重新生成已候选资产，不因目录更新解开S02。
证据：[AG-06](https://github.com/lukunanaron674-stack/-ten-yuan-vault/blob/main/07-Codex大脑库/Agent系统/01_Agent库/AG-06_风格审核Agent.md)；[B4原质量记录](https://github.com/lukunanaron674-stack/-ten-yuan-vault/blob/main/黎黎隆项目/角色魅力实验/B端/results/quality_reviews/B4_20260924_0735_MOUSE-EAR-MUTANT-001_SCENE-02.md)；[296](https://linear.app/674/issue/674-296#comment-027be0ee-79ef-421a-abe3-8858f788eb9c)。

本次只追加证据与答案导航；逐项详情见V8目录及277-R8回执。原Canonical状态、历史体量、STOP、授权保持不变。结构测试为隔离合成夹具，0真实渲染/独立评审，未关闭业务验收门。
