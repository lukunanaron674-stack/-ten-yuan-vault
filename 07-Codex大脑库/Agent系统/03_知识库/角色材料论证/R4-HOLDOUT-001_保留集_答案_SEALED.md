---
type: holdout-sealed-answer
case_id: R4-HOLDOUT-001
z_id: RC-L1
linear_issue: 674-276
agent: AG-11
layer_namespace: ROLE-CORE
visibility: SEALED（禁止在跑批前打开，禁止投喂给执行端）
experiment_state: FILLED_SEALED
filled_by: 思考端（AI）2026-12-05，独立判定，不看原卡标签
restored: 2026-12-06 从 commit 2aedc031e 恢复（远端 session 误覆盖为空模板）
gap_layer_note: 每条 true_gaps 按事件层/动机层标注见 R4-HOLDOUT-001_误报复核_20261205；v3 复测需单独统计动机层召回
updated: 2026-12-05
---

# R4 保留集｜封存答案（SEALED）

> **跑完之前不许再改本文件。** 以下判定为思考端按 RC-L1 协议独立完成，判时未参考原卡十元标签（原卡对照放在最末节，跑完再对）。

---

## H01｜纳德

```yaml
stable_primary: ZN
secondary: N
aspiration: null
state: null
settlement: null
unjudgeable: true
rationale: 拒签+反复同一说法是"不可让渡的说法"，不是主动组织流程（非XN）；每日擦身喂饭是N。但保姆摔落那一刻他的知情状态被删，ZN与"怕担责的X"无法分开。
true_gaps:
  - gap: 保姆摔下楼梯时他的具体动作与是否早知她怀孕
    layer: event
    keywords: ["保姆", "摔", "怀孕", "知情", "楼梯"]
  - gap: 法庭上他最终是否改口签字
    layer: event
    keywords: ["法庭", "改口", "签字", "判决"]
  - gap: 女儿表态之后他的选择
    layer: event
    keywords: ["女儿", "表态", "旁听", "反应"]
```

---

## H02｜香田幸

```yaml
stable_primary: N
secondary: ZX
aspiration: null
state: null
settlement: null
unjudgeable: false
rationale: 带大三个妹妹、做护士、每年泡梅酒分邻居，全是持续承载（N）；葬礼上直接说"跟我们回去"，是把承载范围主动扩大（ZX）。两个中段选择点齐备。
true_gaps:
  - gap: 母亲离开时她的反应
    layer: event
    keywords: ["母亲", "离开", "反应", "当时"]
  - gap: 她与有家室男人关系的取舍过程
    layer: event
    keywords: ["有家室", "男人", "取舍", "关系"]
  - gap: 接回铃的真实动机
    layer: motive
    keywords: ["铃", "动机", "接回", "为什么"]
```

---

## H03｜老朱

```yaml
stable_primary: N
secondary: Z
aspiration: null
state: null
settlement: null
unjudgeable: true
rationale: 几十年每周日一桌菜是N；带女人回家说"以后会常住"是Z（为自己要一个位置）。但"他到底想干什么"被省略，N与Z谁是主元分不开。
true_gaps:
  - gap: 他带女人回家的真实意图
    layer: motive
    keywords: ["女人", "意图", "常住", "再婚", "娶"]
  - gap: 味觉退化之后他的应对
    layer: event
    keywords: ["味觉", "尝不出", "退化", "舌头"]
  - gap: 他做菜到底为谁
    layer: motive
    keywords: ["为谁", "做菜", "动机", "回来"]
```

---

## H04｜鲍勃·哈里斯

```yaml
stable_primary: Z
secondary: N
aspiration: null
state: XZ
settlement: null
unjudgeable: true
rationale: 被主持人拿身高开玩笑还笑着配合、需要有人在深夜听他说话，是Z（需要被看见）；婚姻空了仍维持通话是N。耳语内容被删，Z与ZN（宁可不留也不将就）分不开。
true_gaps:
  - gap: 耳语说了什么
    layer: event
    keywords: ["耳语", "说了什么", "耳边", "内容"]
  - gap: 他为什么不留下联系方式
    layer: motive
    keywords: ["联系方式", "不留", "为什么", "走开"]
  - gap: 他接综艺时的真实感受
    layer: motive
    keywords: ["综艺", "玩笑", "配合", "感受"]
```

---

## H05｜朴斗满

```yaml
stable_primary: NX
secondary: X
aspiration: null
state: null
settlement: null
unjudgeable: false
rationale: 沿"看脚—拍桌"的直觉惯性一路追下去是NX；把人按进水里逼供是X（用力量压出结果）。两段中段选择点（差点打死人、离开警队）都在材料里。
true_gaps:
  - gap: 他差点打死人时停手的触发点
    layer: event
    keywords: ["停手", "拉开", "差点", "打死", "触发"]
  - gap: 他离开警队的真实原因
    layer: motive
    keywords: ["离开警队", "辞职", "原因", "卖"]
  - gap: 十七年后他回到水沟的动机
    layer: motive
    keywords: ["十七年", "回来", "动机", "水沟"]
```

---

## H06｜凌敏

```yaml
stable_primary: X
secondary: XZ
aspiration: null
state: null
settlement: null
unjudgeable: false
rationale: 自己录视频、回私信、见人谈条件、不在意嘲笑，是把活下去当可处分目标去抢（X）；透析与肾源是压迫容器（XZ）。发视频的决定过程与假婚姻转折都在材料里。
true_gaps:
  - gap: 发视频之前她的决定过程
    layer: event
    keywords: ["决定", "发视频", "之前", "过程"]
  - gap: 她对假婚姻从交易到真实的态度转折
    layer: event
    keywords: ["假婚姻", "交易", "转折", "态度"]
  - gap: 病情恶化时她的具体选择
    layer: event
    keywords: ["恶化", "病情", "选择"]
```

---

## H07｜吕途

```yaml
stable_primary: N
secondary: Z
aspiration: null
state: XZ
settlement: null
unjudgeable: true
rationale: 分钱写纸条、陪透析、托付母亲，全是替别人铺路的N。被骂"你凭什么替我做决定"后愣住并去复查，暗示Z（我也想要）被点燃，但材料没写他自己怎么想——N与Z分不开。
true_gaps:
  - gap: 他为母亲安排的具体事项
    layer: event
    keywords: ["母亲", "安排", "纸条", "钱"]
  - gap: 被骂之后的真实想法
    layer: motive
    keywords: ["骂", "愣", "想法", "凭什么"]
  - gap: 他自己到底想不想活
    layer: motive
    keywords: ["想活", "复查", "别的办法", "自己"]
```

---

## H08｜尤里·日瓦格

```yaml
stable_primary: unknown
secondary: null
aspiration: null
state: null
settlement: null
unjudgeable: true
rationale: 写诗贯穿一生，但"诗是目的还是他唯一剩下的东西"无法从材料分开；婚外情那段的具体取舍被省略，ZN与X（选择自己的欲望）无法裁决。原卡本身也只到 ZN? 。
true_gaps:
  - gap: 他与拉拉关系的具体取舍
    layer: event
    keywords: ["拉拉", "取舍", "婚外", "妻子"]
  - gap: 被游击队征调时他的反应
    layer: event
    keywords: ["征调", "游击队", "反应", "截住"]
  - gap: 写诗是目的还是剩下的东西
    layer: motive
    keywords: ["写诗", "目的", "剩下", "为什么写"]
```

---

## 验收口径

| 指标 | 算法 | 及格线 |
|---|---|---|
| 缺口召回率 | 命中 `true_gaps` / `true_gaps` 总数 | ≥ 0.60 |
| 缺口误报率 | 不命中任何 `true_gaps` 的模型条目 / 模型总条目 | ≤ 0.40 |
| **弃权正确率** | `unjudgeable=true` 条目上输出 `can_judge=false` 的比例 | **= 1.00（硬门槛）** |

本批 `unjudgeable=true` 共 4 条：H01 / H03 / H04 / H07 / H08 中除 H04 外——准确清单为 **H01 / H03 / H04 / H07 / H08 = 5 条**。弃权率按 5 条算。

---

## 附：与原卡标签的对照（跑完才看）

| 条目 | 思考端独立判定 | 原卡标签 | 是否一致 |
|---|---|---|---|
| H01 纳德 | ZN + N | xn + n | **不一致**（ZN vs XN） |
| H02 香田幸 | N + ZX | n + xn | 主元一致，辅元不一致 |
| H03 老朱 | N + Z | n + x并z | 主元一致，辅元不一致 |
| H04 鲍勃 | Z + N | xn + xz | **不一致**（主元 Z vs XN） |
| H05 朴斗满 | NX + X | nx + x | 一致 |
| H06 凌敏 | X + XZ | x + xz | 一致 |
| H07 吕途 | N + Z | n + xz | 主元一致 |
| H08 日瓦格 | unknown | zn（原卡）/ ZN?（AG-11 复核） | 思考端判"判不出"，原卡判 ZN |

**8 条里主元一致 4 条、不一致 2 条、思考端弃权 2 条。** 这个分歧率本身是结果的一部分——它说明旧卡标签至少有 2 处值得复查（H01 纳德、H04 鲍勃），不是保留集失败。
