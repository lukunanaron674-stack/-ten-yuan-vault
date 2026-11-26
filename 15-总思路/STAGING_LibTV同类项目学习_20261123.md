---
title: LibTV 效率问题 · 同类项目学习（STAGING）
date: 2026-11-23
status: STAGING
tags: [STAGING, libtv, 工作台, 效率, 问题树]
problem_node: 总思路.canvas / libtv_learn_T
---

# LibTV 效率问题 · 同类项目学习

> STAGING：新增知识物，不改动任何正本设定。审过后再决定是否并入正本。
> 问题树位置：`15-总思路/总思路.canvas` → 生产工具 / 效率 × libtv 分支
> 上一轮原始卡：`ed29eb…`「我想要排版好之前跑的 libtv可视化 libtv别人怎么跑的哪里来的效率 我想提升效率」
> 本轮是同一张卡的第 2 轮。

## 0. 先回答"我今天跑了什么"

2026-11-23 00:30–02:00（本机 UTC+8），LibTV Studio 共 **80 个 job**：

| kind | 成功 | 失败 | 运行中 |
|---|---|---|---|
| image | 51 | 2 | 0 |
| text | 19 | 1 | 0 |
| video | 5 | 1 | **1（01:31 起，>16min 未回）** |

视频任务的实测耗时：**209s / 496s / 524s / 501s / 630s**（单镜 5–14 秒、2 张参考图）。
→ 平均 **~8 分钟/镜**，一晚上 5 个成功镜头。这就是"效率"的真实现状。

两个异常：
- 1 个视频 job 失败，错误是本地 H3 执行报错（`execution_start` 后中断），请求时长 14s。
- 1 个视频 job 从 01:31 起挂 `running` 状态未回收（961s 时仍在跑）。

**结论**：现在的瓶颈不是"能不能生成"，是**入队不校验 + 卡死无回收 + 失败靠人手重跑**。

## 1. 有没有人一样搞这种？有，而且是一整片生态

| 项目 | ★ | 定位 | 和我们重合度 |
|---|---|---|---|
| chatfire-AI/huobao-drama 火宝短剧 | 17.8k | 一句话→剧本→分镜→成片全自动 | 高（整链） |
| basketikun/infinite-canvas | 10.5k | 画布+生图/视频+插件节点+MCP agent | 高（壳） |
| zenstory-ai/oh-story-claudecode | 8.8k | 网文写作 skill 包（大纲/伏笔/去AI味） | 中（方法论） |
| yi1108/printfilm | 7.2k | 短视频营销 + 短剧双业务 | 中 |
| zenstory-ai/drama-skills | 4.7k | 小说→剧本→视觉设定→分镜→提示词→剪辑 | **高（skill 层）** |
| hero8152/Infinite-Canvas | 3.2k | 同壳 + ComfyUI/ModelScope 调用 | **高（本地算力）** |
| liangdabiao/Seedance2-Storyboard-Generator | 2.9k | 小说→多集视频 skill | 中 |
| glanderness/BeefTV | 2.6k | AI Native 视频工作台，local-first | **高（定位）** |
| tigerowo/infinite-canvas | 1.75k | 画布+Agent+导演台+全景图 | 中 |
| jtydhr88/ComfyArt | 610 | tldraw 画布做成 ComfyUI 节点，内置 H3 工作流 | **高（H3）** |
| zaylora/video-canvas 连镜 | 270 | 短剧工作室+营销工作室+3D 导演台+20+ provider 插件+计费 | **最高（功能面）** |
| 1314521gjy/ComfyUI-Local-Infinite-Canvas | 238 | infinite-canvas × ComfyUI 集成 | 高 |

链接：
- https://github.com/chatfire-AI/huobao-drama
- https://github.com/basketikun/infinite-canvas
- https://github.com/zenstory-ai/drama-skills
- https://github.com/hero8152/Infinite-Canvas
- https://github.com/glanderness/BeefTV
- https://github.com/zaylora/video-canvas
- https://github.com/jtydhr88/ComfyArt

## 2. 他们已经解决的 6 个效率机制（可直接搬）

1. **模型能力 → 脚本自动拆段**
   video-canvas 的做法：生成脚本时按所选视频模型的 `refs.audio` 上限拆片段，超限判非法、**只重试该段**。
   → 等价把 H3 的「240 帧 / 参考图 ≤2 / length%17==5」写进代码，而不是靠人背铁闸。

2. **角色资产卡自动带入**
   短剧工作室里角色主图 + 音色自动挂进每个用到他的镜头。
   → 5 人 H3 角色池应做成资产卡（首帧锚图 + 十元标签 + 可用景别），生成时自动挂 ref。

3. **Provider 插件化**
   一个 JS 文件 = 一个供应商（Sora/Veo/可灵/Vidu/海螺/百炼…），换模型不动主干。
   → 我们的 comfyui provider 现在是硬编码。

4. **MCP 让 agent 直接操作画布**
   infinite-canvas / ComfyArt 都把画布暴露成 MCP：agent 建节点、连线、提交生成、回填结果。
   → 效率最大的一处：人不用点。

5. **一次成功、可复现**
   生成节点记住 prompt/模型/尺寸/参考图，一键原参数重跑。

6. **分镜与成片分开**
   批量 storyboard（一句话拆 6 镜 30s、锁角色风格）和剪辑时间线是两件事，别塞进一个画布。

## 3. 我们接什么

**结论：同类不稀缺，稀缺的是我们的组合 —— 本地 H3 + 24h 无人值守 + 铁闸写进代码。抄机制，不抄界面。**

| 优先级 | 动作 | 验收 |
|---|---|---|
| P0 | comfyui provider 加入队前校验：length%17==5、≤240 帧、refs≤2；不合规拒绝或自动拆段；失败只重试该镜 | 14s 请求不再发出；失败不污染其它镜 |
| P0 | 把画布暴露成 MCP server（建节点→连线→提交→回填） | 一次产 20 镜全程不手点 |
| P1 | 角色资产卡 v1（5 人池 + A 类渲染角色：锚图/十元标签/景别） | 生成时自动挂 ref，手不算 ≤2 |
| P2 | comfyui 抽成 `plugins/comfyui.js`，按 video-canvas 契约写 | 接可灵/Veo 只加文件不改主干 |

**明确不做**：3D 导演台、计费后台、多租户权限 —— 单人不值。
**明确不换壳**：80 job/天的数据 + 导演/分镜 skill 全压在这套 LibTV Studio 里，换壳成本 > 收益。

## 4. 待验证

- [ ] 那个 14s 请求到底是被 provider 截断还是被 H3 拒绝（看 `server/comfyui.ts` 的 length 推算）
- [ ] `running` 卡死 job 是 JobEngine 轮询超时未设上限，还是 ComfyUI `/history` 永远不返回
- [ ] 5 个视频的成片质量是否真的可用（当前只统计了"成功"，没有验收）

---

## 5. P0-2 画布 MCP —— 已落地（2026-11-23 02:5x）

**做完了。** 代码在 `C:\work\libtv-studio\mcp\`：

| 文件 | 作用 |
|---|---|
| `server.mjs` | 零依赖 stdio MCP server，12 个工具，复用现有 REST |
| `selftest.mjs` | 自检：建临时项目→建节点→连线→铁闸→删节点→清项目 |
| `README.md` | 注册方式、工具表、铁闸、已知限制 |

工具：`libtv_status` · `libtv_list_projects` · `libtv_get_canvas` · `libtv_create_node` · `libtv_update_node` · `libtv_connect` · `libtv_delete_nodes` · `libtv_generate` · `libtv_job` · `libtv_list_jobs` · `libtv_import_asset` · `libtv_extract_frame`

**已验证**（真实服务，非 mock）：
- initialize / tools/list 12 工具 ✅
- 建 text 节点 → 改 prompt → 建 video 节点并 `connectFrom` → 读回连线 ✅
- 重复连线幂等 ✅
- 铁闸：`duration=14` 被 MCP 拦下（>10s/240 帧）✅
- 铁闸：无参考图被服务端 `selectH3Inputs` 拒（"请连接至少一张图片"）✅
- 磁盘 PNG → `libtv_import_asset`（2.3MB）→ 带 assetId 的 image 节点，url 自动回填 ✅
- 删节点 / 删项目清理 ✅

**设计取舍**
- 走 REST 不走数据库：复用鉴权、素材校验、版本号乐观锁，不碰 `studio.sqlite`。
- `PUT /canvas` 是全量替换 + 版本锁，MCP 遇 409 自动重载重试 3 次；代价是**同一项目不能既手拖又让 agent 批量写**。
- 故意不给 `create_project` / `delete_project`：防 agent 误删。
- 铁闸放在工具层而非 provider 层：现在就能拦住错误请求，但**绕开 MCP 直接打 REST 仍不受保护** → P0-1（comfyui.ts 内校验）仍然要做。

**待用户动作**：WorkBuddy 自定义连接器里对 `libtv` 点「信任」，新会话生效。

**下一步**：用 MCP 跑一次真实批量（10 镜：文本分镜 → 图 → H3 视频），量一下"不手点"到底省多少。

---

## 6. P0-2 验证：10 镜全链路真实批量（2026-11-23 04:45–05:03）

一条指令（`node mcp/batch10.mjs`），**人工操作 0 次**，275 次工具调用，全链路跑完。

| 环节 | 成功率 | 均耗时 | 范围 |
|---|---|---|---|
| 首帧图（H3 Image 2720×1536，6 step） | 10/10 | 9s | 8–12s |
| H3 视频（standard 1152×640，5s / 124 帧） | 10/10 | 94s | 81–102s |
| 全链路 | — | **17.7 分钟** | 单镜端到端 106s |
| 失败 / 卡死 | **0 / 0** | — | 无重试 |

对照今天手点的基线：5 镜 / 90 分钟（472s 一镜，10 秒镜）。
按帧折算 0.85 s/帧 vs 4.5 s/帧，**差 5 倍**；差距几乎全在人工的等待、切窗、重试、忘参数上。

项目留在 LibTV：`69d77ce1-e957-4d7d-a535-51b0a898769f`；报告 `bench/batch10-2026-11-22T21-02-59-671Z.json`。

### 但质量不过关（这才是真问题）

10 镜里 s05 乱入卡通人物并串成日间实景，s10 跑成粉褐色调。链路通了，**画风一致性没通**。

#### 坑 1：版式/元信息词会被直接烤成图上文字

用 `…，16:9 横屏构图，画面干净无人物` 出的图，画面底部出现一条乱码文字：
`空港全乜 横屏 composition 16:9 画画 干净无人物`，并且**被 H3 继承进视频**。

- 触发词：`16:9` `横屏` `竖屏` `构图` `composition` `分辨率` `比例`
- 安全词：`没有人物` `空旷无人`（内容约束不烤字，已 A/B 验证）
- 比例只能由节点 `aspectRatio` 控制，**绝不能进 prompt**

#### 坑 2：画风锚放末尾 = 被无视

原模板把 `冷白异体奇幻，灰蓝主调…` 放在最后，模型完全不理（s10 粉褐色）。
把同样的词**挪到最前面**、场景描述压短，同一镜立刻回到灰蓝青（3 张 A/B 已验证）。

定式：
```
冷白异体奇幻风格，灰蓝主调，青色点缀，平涂质感，硬边阴影，空旷无人。
<主体>，<环境>，<光线>
```

#### 坑 3：没有画风参考图，质感锁不住（端C 缺口）

画风锚前置后色调对了，但**质感仍是 3D 渲染**而非平涂。图模型 cfg=1 / 6 step，
纯提示词锁不住笔触，必须挂一张 style 角色的参考图。端C 的「灰蓝平涂」参考图仍欠。

### 结构约定（踩过才知道）

文本节点 → 图片节点连线时，`jobs.ts` 会把文本节点内容以 `参考内容：` 追加到 prompt。
所以**描述只写一处**：写在文本节点里，图片节点 `prompt` 留空，否则同一段描述出现两次、稀释画风词权重。

### 待办

- [ ] P0-1 `server/comfyui.ts` 入队校验（时长/帧对齐/参考图数），现在只在 MCP 层拦
- [ ] P0-3 服务端 prompt 净化：剥离版式词 + 画风锚自动前置
- [ ] P0-4 端C 补「灰蓝平涂」style 参考图，之后重跑这 10 镜做前后对比

---

## 7. GitHub 官方写实范式 · 已验证（2026-11-23 11:0x）

**问题根因终于定位到权威出处**：这两天所有「文字被烤进画面」不是 H3 的 bug，而是 prompt 写法违反了官方文档。

### 来源（都可直接查）

| 仓库 | ★ | 关键内容 |
|---|---|---|
| `MiniMax-AI/MiniMax-H3` | 12.1k | H3 官方仓库，含 `skills/h3-prompt-writing` |
| `AtlasCloudAI/awesome-minimax-h3-prompts` | — | 官方提示词指南中文全文（docs/prompting-guide.zh-CN.md） |
| `forgewebO1/awesome-minimax-h3-prompts` | — | 20 条官方案例 + 输入素材 + 成片 |
| `ht426/minimax-h3-video-factory` | — | 参考素材 CLI：--reference-images / --reference-videos |

### 三条可以直接抄的铁律

1. **官方 skill 原文**：`Prefer concrete visual and audio details over abstract words like "cinematic" or "beautiful".`
   —— 少写形容词，多写看得见的细节。
2. **官方写实范例**：「写实自然纪录片风格，电影级真实光影。清晨的薄雾中…柔和的逆光，雾气在光束里飘动。」
   —— 全部是物象 + 光学，无一个抽象属性词。
3. **官方素材规则**：每个参考图必须写用途（风格参考 / 构图参考 / 场景参考…），并加限制句
   「**只参考指定维度，不直接复制参考图，不出现真实品牌、原参考图 logo/标题/可识别文字**」。
   —— 这解释了 R01 猫头鹰乱入、R06 HUD 大字：素材表被当成了画风参考，且没写限制句。

### 实测：6 组写实向（`mcp/style_realistic.mjs`）

项目 `736e4b6b-cf64-4497-8ccd-ac8f91410cf0`，一次跑完，6/6 成功，**零烤字**。

| 编号 | 方向 | 结果 |
|---|---|---|
| W1 | 清晨薄雾·逆光 | 金逆光、桅杆剪影、雾气在光束里 ✅ |
| W2 | 黄昏长影·金光 | 长影拖在木栈桥、暖橙碎光 ✅ |
| W3 | 雨夜青光·倒影 | 青灯笼、雨点打散倒影 ✅ |
| W4 | 阴天冷调·镜面 | 灰蓝完整倒影、低饱和 ✅ |
| W5 | 高空俯瞰·大全景 | 河道弯曲、船队、层叠山峦 ✅ |
| W6 | 长焦压缩·层叠桅杆 | 前中后景压缩、背景虚化 ✅ |

对比图 `bench/preview/realistic_sheet.jpg`。**全部为真实摄影质感，非平涂非 CG**。

### 由此确认的写法（写实向定式）

```
写实摄影，<时间/天气>的漕运码头，<主体物象>，<光从哪来>，<反光/雾/影的形状>，<远景状态>。
```

- 不写：电影感 / 高级感 / 大片留白 / 冷暖对比 / 构图 / 16:9 → 这些会被翻译成画面文字
- 要写：逆光、雾气在光束里飘动、水面细碎反光、长影拖在木板上、雨点打散倒影
- 描述直接写 image 节点，**不连 text 节点**（避开 jobs.ts「参考内容：」前缀）
- 写实向**不需要画风参考图**：H3 原生写实，挂平涂锚图反而带偏

### 结论

之前 P0-4「端C 补灰蓝平涂参考图」只对**动画向**成立；写实向无需等端C，现在就能批量。
