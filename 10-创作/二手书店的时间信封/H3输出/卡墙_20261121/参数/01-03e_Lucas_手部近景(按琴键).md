# 01-03e Lucas 手部近景（按琴键）

> **EP3-01 祖孙问答** · 童年 Lucas · 琴键 · 信封 · 第 3 镜

## 一、实测规格

| 项 | 值 |
|---|---|
| 画幅 | `1280×704` |
| 帧率 | `24.0 fps` |
| 帧数 | `90` |
| 时长 | `3.750 s` |
| 编码 | `h264 / yuv420p` |
| 码率 | `0.65 Mbps`（视频） / `0.80 Mbps`（封装） |
| 体积 | `0.36 MB`（375,075 B） |
| SHA256 | `4013F0F2C304AF0128F7994BE07FB9A09AEF23F1351B74DCCEA7C636EDC25720` |

## 二、生成参数

| 项 | 值 |
|---|---|
| seed | `20261031811` |
| prompt_id | `cc4e6ede-9518-4af0-bc73-5657abf2d27b` |
| 版本号 | `v073-4013f0f2` |
| 卡 / 时间码 | B1-EP3-01 · 6.08–9.83 s |
| 生成耗时 | `190.3 s` |
| 提交时间 | `2026-10-31 16:25:33` |
| 模型栈 | UNET `minimax_h3_ref2va_pruned_int8_convrot.safetensors` + CLIP `qwen3vl_32b_minimax_h3_nvfp4_awq` + 视频VAE `minimax_h3_video_vae_int8_convrot` + 音频VAE `minimax_h3_audio_vae_fp32`；T8 Hybrid（AudioConditioningT8 → DualClockSamplerT8 → AVDecodeT8），`steps=8` / `native_flow` / `dual_clock_euler` / `shift_video=12.0` / `shift_audio=3.0` / **无 LoRA** / `task_type=Hybrid` / `audio_mode=native` / `strict_prompt_tags=true` / `audio_denoise_strength=0.35 |

## 三、质量指标（本轮统一自算）

> 口径：ffmpeg 均匀抽 20 帧 → 320×176 灰度 → 相邻帧平均绝对差。
> 与 10-31 旧记录不可直接比（采样口径不同），本墙 57 条同一口径。

| 项 | 值 |
|---|---|
| motion 均值 | `2.592` |
| motion 峰值 | `9.717` |
| 亮度 首帧 / 末帧 | `97.5` / `96.0` |
| motion 序列（19 段） | `9.72 4.44 2.89 2.72 1.64 2.17 4.28 4.24 2.10 2.83 2.77 2.73 1.60 1.53 1.08 0.87 0.59 0.55 0.50` |

## 四、输入参考图 · 双参考接线

| 槽位 | <Picture> | 文件 | SHA256(16) | 作用 |
|---|---|---|---|---|
| `ref_images.ref_image_0` | 1（first_frame） | `01_03_frame.png` | `55127F21451339EB` | 锁场景 —  |
| `ref_images.ref_image_1` | 2 | `boy_upper.png` | `3C60638E7CD8319E` | 锁场景 —  |
| `ref_images.ref_image_2` | 3 | `boy_face.png` | `3D7616517A38BDB5` | 锁场景 —  |

> `ref_image_0` = 角色定妆图 `P3.png`（锁身份），`ref_image_1` = 场景正本 `AST-xxxx`（锁建筑/尺度/画风）。非同源、必须 dotted path。

## 五、Prompt 全文

```
Use <Picture 1> as the set and light of the scene: the old music room, the dark varnished upright piano, warm amber window light from the left. <Picture 2> is the boy's upper body and costume reference, <Picture 3> is the boy's face reference. Copy his costume exactly - white shirt with the collar showing under a navy blue crew-neck knitted sweater, sleeve pushed up; identity reference only. CLOSE-UP FROM ALMOST DIRECTLY ABOVE THE KEYS, tilted slightly toward his left, locked-off: the keyboard runs horizontally across the lower third of the frame and only about one octave of keys is visible, each white key a normal slim rectangle, his hand about one third of the frame width. Only his small right hand is in frame - a child's hand, short fingers, soft knuckles, warm light-brown skin, an off-white shirt cuff and the navy sleeve pushed up at his wrist. His hand hovers above the keyboard with ALL THE OTHER FINGERS CURLED UP AND TUCKED AWAY, only the index finger extended down; the tip of that single index finger touches one white key and presses it down slowly. That one key sinks visibly below its neighbours while every other key stays level and untouched, and he holds it down. No second hand, no left hand, no chord, no several fingers on several keys, no face, no second person, no extra fingers, no distorted or oversized keys. One single action only: one finger presses one key and holds it. No camera move, no cut. The light is warm amber daylight only - absolutely no blue, cyan or teal light, no coloured rim light, no glow, no magic effect. Hand-drawn 2D animation, soft flat colour with clean delicate line art, warm nostalgic amber palette, sunlight and dust in the air, paper texture. Old music room: an upright piano of dark varnished wood, a music stand, tall windows with thin curtains, wooden floor, potted plants. All paper and sheet music are plain, without any readable notation or lettering (the music and handwriting are added in post). One continuous shot, locked-off fixed camera, one single main action, no cuts, no camera shake, no zoom, no extra people, no duplicated objects, no deformed or extra fingers, keep faces sharp and on-model, no subtitles, no logo, no UI.
```

## 六、备注

- 记录来源：`C:/work/logs/ep3_01_fix5_receipts_sel/01_03e.json`
- 视频 sha256（全文）：`4013F0F2C304AF0128F7994BE07FB9A09AEF23F1351B74DCCEA7C636EDC25720`

---
原始登记：`00_登记/EP3-01_01_03e_v073-4013f0f2.md`
媒体：`10-创作/二手书店的时间信封/H3输出/卡墙_20261121/01-03e_Lucas_手部近景(按琴键).mp4`