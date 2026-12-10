---
title: dotsstudio 管线 × LibTV/H3 映射表
tags: [动画管线, 方法论映射, dotsstudio]
created: 2026-12-10
---

# 结论

**方法论全可搬，工具链不可搬。** dotsstudio 8 阶段与 LibTV L0-L4 一一对应；缺的不是环节，是三样东西：**冻结 prompt 配方（prompt DNA + camera block）**、**cast 六轴剪影律/硬特征规则**、**contact sheet 整批评**。

仓库已 clone 至 `C:/work/ai-animation-workflow`（0 star，2026-09-12，MIT 文本）。

# 阶段映射

| dotsstudio 阶段 | LibTV/H3 现状 | 缺口 | 判定 |
|---|---|---|---|
| 0 STORY（三题测试/fact-pack 分级） | text 节点/创作描述 | 缺选题门禁 | 借思想 |
| 1 VOICE（录音实测时长） | H3 线无旁白 | 不适用 | 只借「实测不估算」 |
| 2 TIMING（cue-sheet：均切 3-3.5s、上限 5s、只硬切） | L3 分镜 | 缺切法铁律 | 可搬 |
| 3 STYLE LOCK（3 pins + 冻结配方 + 6 帧风格测试） | h3ImageRoles style/reference 锚 | 缺 style-bible + prompt DNA 冻结流程 | **可搬，最值钱** |
| 4 CAST（剪影六轴律/硬特征/value key 亮度带/element 注册） | 34 角色卡 + 立绘锚 A/B | 缺六轴互异校验、硬特征点名、亮度带 | 可搬 |
| 5 STILLS（prompt DNA 块构/contact sheet/luma 测量） | 首帧硬约束（铁律已有） | 缺块构：A参考条款/B场景/C光/C2相机/C3世界/D媒介/E负面 | 可搬 |
| 6 CLIPS（motion 三层/hazards 表/首尾帧 QC） | H3 视频 | 缺三层动作结构、hazards 条款 | 可搬 |
| 7 ASSEMBLE（grain plate/调色/字幕切voice） | L4 成片合成 | — | 部分 |
| 8 QC（导出文件上四门：一致性帧表/色彩弧/节奏/峰值最亮） | 验片判据（突变/动作/多手多脚） | 缺四门 | 可搬 |

# 最值钱的 10 条规则（直接命中既有痛点）

1. **Camera block C2（冻结）**：off-centre / 视线出框 / 前景虚化 / 光从框外入 / 真白+真黑 / thought not action → 直接治 AutoDirector「slop 感」。两帧同画风，一帧被爱一帧被嫌，差别全在相机。
2. **negative 永不点名风格**：写「no airbrush/no comic」→ 回来一张照片。风格靠加/调参考图修，负面只写内容（no shutters, no second person, no hands）。
3. **景别律**：脸 ≥ 1/5 画幅高（1/3 更好），否则用 hero object 顶替；大远景是平涂风死地。
4. **每个 prompt 写国家+城市名**：不写地点，模型替你选地点（实例：只写 "A quayside, 1978" 回了地中海白人；写两遍 BANGKOK, THAILAND 一次就对）。
5. **身份锚公式**：3 张风格 pin + 1 张头肩素底裁剪 identity anchor，**绝不单独喂已批准帧**；element 挂上后绝不做角色半描述（半描述=指令模型改你省下的部分）。
6. **contact sheet 整批评**，不逐帧评；相邻镜头分离优先级：景别 > 光质 > 主体坐哪侧 > 前景遮挡物，**永远不用颜色分离**。
7. **luma 实测**：cozy 夜戏脸部区域 85-95；室内帧均 65-75（无描线）；全片情绪峰值应是最亮帧（在调色里实现，不在重跑里）。
8. **一次只改一个变量**（同时改背景+脸，坏了不知道是谁的锅）。
9. **门禁哲学**：gate 不过回上一阶段，绝不用后段补丁掩盖前段错；错脸在 sheet/首帧修，不在调色修。
10. **motion 三层**：相机位移 + 有始有终的主动作 + 永不停的环境动（摆动实用灯最值：一次性带动全帧阴影）；呼吸眨眼是生命体征不是表演；<3s 位移 ~10%，3-5s 15-20%。

# 与既有铁律互证

- dotsstudio「每张 clip 从已批准静帧出发」≈ 铁律「首帧是硬约束，prompt 是软修饰」
- 「references carry the style, words fight them」≈ SDXL/H3 经验「画风靠参考图」
- 「3 pins + 1 anchor，one reference one job」≈ 坑位 #3「h3ImageRoles 角色图=character、服装锚=style/reference，全标 character 会抢脸跑形」
- 「cast 先于静帧」≈ 疍家风云树 NX-1「首镜定稿冻结为锚」——两树同向：**一致性靠事先决策+锚，不靠抽卡**

# 决策点（待 74 拍板）

- **A. 移植**：7 个 SKILL.md 是纯 Markdown，WorkBuddy 直接可读格式 → 拷进 `~/.workbuddy/skills/`，AutoDirector/动画线随取随用（可逆，删目录即回滚）
- **B. 只留参考**：仓库已在 `C:/work/ai-animation-workflow`，映射表已落盘，不动 skills 目录

# 出处

- 公众号 7.GAME 转 Higgsfield《Passport Rush》（9人4周/戛纳向/Blender预演+AI）
- GitHub [edotheDev/ai-animation-workflow-by-dotsstudio](https://github.com/edotheDev/ai-animation-workflow-by-dotsstudio)
- 关联问题树：[[dotsstudio开源动画管线_问题树_20261210.canvas]]、[[疍家风云AI长片方法论_问题状态树_20261210.canvas]]