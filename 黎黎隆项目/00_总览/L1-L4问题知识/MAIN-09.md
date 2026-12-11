---
title: MAIN-09｜跨镜头角色/动作/空间/叙事连续性如何稳定成立
tags:
  - lililong
  - problem-map
  - l1-l4
  - main-09
linear_issue: 674-116
r2_phase: R2-B
status: open
problem_level: MAIN
subproblem_count: 12
---

# MAIN-09｜跨镜头角色/动作/空间/叙事连续性如何稳定成立

Canvas 入口：[[黎黎隆问题系统]]
来源：Linear 674-116｜R1 + R2-B｜comment d9d8b8bf-6ad4-474c-abb7-4644bf290d2d

## Canvas 状态

- 当前状态：OPEN
- 本轮判断：尚未形成可验收的完整解决闭环。
- Canvas 颜色：红色（未解决）
- 正式 Q：本卡不是正式 Q，不自行分配 Q-ID。

## DONE

完成该 MAIN 的关键 SUB 验证；每个验证都有可追溯输入、证据、办法、结果和审核状态，并回写 Canvas。当前：尚未满足。

## STOP

最多 3 轮；缺真实素材、权限或运行回执即 BLOCKED；遇到用户身份/审美审核即 USER_REVIEW；发现与现有 Q 重复则 MERGE；不把候选或 assistant proposal 升格为事实。

## 当前解决办法

- 先按 SUB 拆分可观察问题，再单变量验证。
- 把 BLOCKER、NEGATIVE/PSEUDO、RESOLVED_HISTORY 分开记录。
- 证据不足时保持 OPEN / BLOCKED，不提前改成 DONE。
- 结果回写原问题和 Canvas，不创建平行问题树。

## 子问题 SUB

- SUB-09-01｜角色身份连续：脸、比例、服装、装备、尾巴、年龄感。
- SUB-09-02｜动作连续：上一镜动作末态如何成为下一镜初态。
- SUB-09-03｜朝向连续：人物视线、身体朝向、进出画方向如何稳定。
- SUB-09-04｜空间连续：门、道路、地形、建筑、角色位置关系如何跨镜头保持。
- SUB-09-05｜道具连续：手里拿什么、物体在哪里、损坏状态是否一致。
- SUB-09-06｜时间连续：光线、天气、环境变化、事件前后状态。
- SUB-09-07｜情绪连续：角色心理/表情变化是否有中间过程。
- SUB-09-08｜叙事信息连续：观众是否知道“谁在做什么、为什么、下一步是什么”。
- SUB-09-09｜镜头切换后场景是否仍可被识别为同一地点。
- SUB-09-10｜AI 在每个镜头重新解释设计，如何通过锁定资产 / shot packet / state packet 抑制。
- SUB-09-11｜连续性错误如何自动审核：身份、空间、动作、道具、光线分开判。
- SUB-09-12｜30 秒测试片中已有成功/失败连续性案例如何转成规则。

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

R8 答案范围12项。复用原CONTINUITY_STATE_SCHEMA；不新建生产协议。
- 01/09：候选解法，角色身份/参考锁与空间位置锚分开，不能以相似景色判同地点。
- 02–08、11：隔离结构实验覆盖。基于B4旧倒影设计构造30秒、3×10秒、6镜夹具。相邻opening/closing状态逐字段继承，独立变异包含identity、动作、朝向、姿势、位置/环境、持有物、天气/时间/光、情绪、已知信息等；与H3及故事测试合计39/39。只是合成字段及时间线测试，未渲染/未独立审片。
- 10：已有216四镜侧车8/8及状态协议报告，不继承为真实视频通过；341身份锁语义仍FAIL_CLOSED。
- 12：WAIT_MEDIA，76四镜16秒装配未渲染，未找到正式30秒验收证据，合成30秒不能替代。
- NEXT：先找回现有30秒原片/审核；未找到再在合法输入与独占GPU租约成立后进入真实片。
证据：[CONT](https://github.com/lukunanaron674-stack/-ten-yuan-vault/blob/main/黎黎隆项目/20_Agent系统/02_共享状态/CONTINUITY_STATE_SCHEMA.md)、[76](https://linear.app/674/issue/674-76#comment-2d88c2d1-c15c-465b-aebd-2cceff8c1135)、[341](https://linear.app/674/issue/674-341#comment-adfd1785-a90e-46d7-99c4-78950526af54)。

本次只追加证据与答案导航；逐项详情见V8目录及277-R8回执。原Canonical状态、历史体量、STOP、授权保持不变。结构测试为隔离合成夹具，0真实渲染/独立评审，未关闭业务验收门。
