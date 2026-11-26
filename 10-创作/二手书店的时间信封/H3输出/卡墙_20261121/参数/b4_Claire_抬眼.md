# b4 Claire 抬眼

> **EP2-01 四拍** · 乐谱整理与工作稿（基准卡） · 第 4 镜

## 一、实测规格

| 项 | 值 |
|---|---|
| 画幅 | `1280×704` |
| 帧率 | `24.0 fps` |
| 帧数 | `73` |
| 时长 | `3.042 s` |
| 编码 | `h264 / yuv420p` |
| 码率 | `0.94 Mbps`（视频） / `1.09 Mbps`（封装） |
| 体积 | `0.39 MB`（413,795 B） |
| SHA256 | `195CF0841523083F4D0B8A01732854CA89BB0293808E31E25D6647074DF6A7F7` |

## 二、生成参数

| 项 | 值 |
|---|---|
| seed | `20261031204` |
| prompt_id | `1ff918d1-8eb4-47bc-b488-a4a25cdf25ca` |
| 版本号 | `v054-1ff918d1` |
| 卡 / 时间码 | B1-EP2-01 卡2-1 · 12–15 秒（Claire 听到琴声中断，抬头看向他） |
| 景别 / 机位 | 中近景 · 固定机位 |
| 工单 | 674-313 |
| 生成耗时 | `160.2 s` |
| 提交时间 | `2026-10-31 12:48:09` |
| 模型栈 | UNET `minimax_h3_ref2va_pruned_int8_convrot.safetensors` + CLIP `qwen3vl_32b_minimax_h3_nvfp4_awq` + 视频VAE `minimax_h3_video_vae_int8_convrot` + 音频VAE `minimax_h3_audio_vae_fp32`；T8 Hybrid（AudioConditioningT8 → DualClockSamplerT8 → AVDecodeT8），`steps=8` / `native_flow` / `dual_clock_euler` / `shift_video=12.0` / `shift_audio=3.0` / **无 LoRA** / `task_type=Hybrid` / `audio_mode=native` / `strict_prompt_tags=true` / `audio_denoise_strength=0.35 |

## 三、质量指标（本轮统一自算）

> 口径：ffmpeg 均匀抽 20 帧 → 320×176 灰度 → 相邻帧平均绝对差。
> 与 10-31 旧记录不可直接比（采样口径不同），本墙 57 条同一口径。

| 项 | 值 |
|---|---|
| motion 均值 | `1.445` |
| motion 峰值 | `2.312` |
| 亮度 首帧 / 末帧 | `68.5` / `68.9` |
| motion 序列（19 段） | `1.46 1.42 1.05 1.98 2.31 2.10 2.25 1.87 1.46 1.33 1.23 1.16 1.11 1.24 1.59 1.27 0.78 1.01 0.84` |

## 四、输入参考图 · 双参考接线

| 槽位 | <Picture> | 文件 | SHA256(16) | 作用 |
|---|---|---|---|---|
| `ref_images.ref_image_0` | 1（first_frame） | `b4_frame.png` | `504ADADB5A0FAF2D` | 锁场景 — 首帧：九宫格 r1c2 窗边木桌 |
| `ref_images.ref_image_1` | 2 | `claire_body.png` | `27B75F765064644E` | 锁场景 — Claire 全身/服装 |
| `ref_images.ref_image_2` | 3 | `claire_face.png` | `30DB3CCB7653A4C3` | 锁场景 — Claire 脸部 |
| `ref_images.ref_image_3` | 4 | `lucas_body.png` | `C30AA222D5F29D96` | 锁场景 — Lucas 全身/服装 |
| `ref_images.ref_image_4` | 5 | `lucas_face.png` | `F503B45BB18F67AD` | 锁场景 — Lucas 脸部 |

> `ref_image_0` = 角色定妆图 `P3.png`（锁身份），`ref_image_1` = 场景正本 `AST-xxxx`（锁建筑/尺度/画风）。非同源、必须 dotted path。

## 五、Prompt 全文

```
Use <Picture 1> as the exact opening scene and composition: the wooden table by the tall window, stacks of old sheet music, a wooden chair. <Picture 2> is Claire's body/costume reference, <Picture 3> is Claire's face reference, <Picture 4> is Lucas's body/costume reference, <Picture 5> is Lucas's face reference. Identity reference only - do not copy their standing pose or the reference layout. MEDIUM CLOSE-UP, locked-off: Claire (young woman, long wavy dark hair, small hair clips, big black headphones around her neck, grey knit sweater with two dark horizontal stripes) sits at that table, hears the piano suddenly stop, lifts her head and looks off-screen toward Lucas; she does not tidy the scores, does not explain, does not stand up. Only the head lift and the look. Hand-drawn 2D animation, flat-color with delicate line art, warm muted Paris interior, soft lamplight, paper texture. One continuous shot, locked-off fixed camera, one single main action, no cuts, no camera shake, no zoom whip, no extra people, no duplicated objects, scores are plain old manuscript paper without readable notation (notation added in post), no subtitles, no logo, no UI.
```

## 六、备注

- 谱面为模型即兴生成，b2 俯拍出现密集五线谱；成片按卡面要求将替换为已审核静态原图。
- 四拍合计 16.4 s，卡面目标 15 s，剪辑时每拍各收 0.3–0.4 s。
- 视频 sha256（全文）：`195CF0841523083F4D0B8A01732854CA89BB0293808E31E25D6647074DF6A7F7`

---
原始登记：`00_登记/EP2-01_b4_Claire抬眼_720_v054-1ff918d1.md`
媒体：`10-创作/二手书店的时间信封/H3输出/卡墙_20261121/b4_Claire_抬眼.mp4`