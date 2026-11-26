# 01-01f 童年 Lucas 侧面近景

> **EP3-01 祖孙问答** · 童年 Lucas · 琴键 · 信封 · 第 1 镜

## 一、实测规格

| 项 | 值 |
|---|---|
| 画幅 | `1280×704` |
| 帧率 | `24.0 fps` |
| 帧数 | `73` |
| 时长 | `3.042 s` |
| 编码 | `h264 / yuv420p` |
| 码率 | `1.05 Mbps`（视频） / `1.20 Mbps`（封装） |
| 体积 | `0.44 MB`（456,314 B） |
| SHA256 | `B1212EA870E893449C9A50B552FFF39EF380A38B3AA61EC8F515AF8D7941503E` |

## 二、生成参数

| 项 | 值 |
|---|---|
| seed | `20261031821` |
| prompt_id | `84d43955-fd61-49fa-aba3-01e6ee6193ee` |
| 版本号 | `v071-b1212ea8` |
| 卡 / 时间码 | B1-EP3-01 · 0.00–3.04 s |
| 生成耗时 | `160.3 s` |
| 提交时间 | `2026-10-31 16:34:33` |
| 模型栈 | UNET `minimax_h3_ref2va_pruned_int8_convrot.safetensors` + CLIP `qwen3vl_32b_minimax_h3_nvfp4_awq` + 视频VAE `minimax_h3_video_vae_int8_convrot` + 音频VAE `minimax_h3_audio_vae_fp32`；T8 Hybrid（AudioConditioningT8 → DualClockSamplerT8 → AVDecodeT8），`steps=8` / `native_flow` / `dual_clock_euler` / `shift_video=12.0` / `shift_audio=3.0` / **无 LoRA** / `task_type=Hybrid` / `audio_mode=native` / `strict_prompt_tags=true` / `audio_denoise_strength=0.35 |

## 三、质量指标（本轮统一自算）

> 口径：ffmpeg 均匀抽 20 帧 → 320×176 灰度 → 相邻帧平均绝对差。
> 与 10-31 旧记录不可直接比（采样口径不同），本墙 57 条同一口径。

| 项 | 值 |
|---|---|
| motion 均值 | `3.293` |
| motion 峰值 | `8.218` |
| 亮度 首帧 / 末帧 | `65.4` / `63.8` |
| motion 序列（19 段） | `2.38 3.28 2.86 3.04 2.05 2.92 4.52 7.91 8.22 6.18 2.25 3.46 2.63 1.48 2.51 2.88 1.49 1.55 0.95` |

## 四、输入参考图 · 双参考接线

| 槽位 | <Picture> | 文件 | SHA256(16) | 作用 |
|---|---|---|---|---|
| `ref_images.ref_image_0` | 1（first_frame） | `01_01_frame.png` | `7D61F508EB3E67D5` | 锁场景 —  |
| `ref_images.ref_image_1` | 2 | `boy_upper.png` | `3C60638E7CD8319E` | 锁场景 —  |
| `ref_images.ref_image_2` | 3 | `boy_face.png` | `3D7616517A38BDB5` | 锁场景 —  |
| `ref_images.ref_image_3` | 4 | `grandma_upper.png` | `1D9F832C4FAF903B` | 锁场景 —  |

> `ref_image_0` = 角色定妆图 `P3.png`（锁身份），`ref_image_1` = 场景正本 `AST-xxxx`（锁建筑/尺度/画风）。非同源、必须 dotted path。

## 五、Prompt 全文

```
Use <Picture 1> as the exact opening framing of the shot and keep that same close framing for the whole shot: the boy in profile at the left of the frame, seen from his left side at keyboard height, his head, shoulder, arm and hand at the keys all inside the frame; the grandmother sits just behind him on the right, her face and both hands fully in frame. <Picture 2> is the boy's upper body and costume reference, <Picture 3> is the boy's face reference, <Picture 4> is the grandmother's costume reference. Copy their faces and costumes EXACTLY from the references - the boy wears the navy blue crew-neck sweater over a white shirt, no waistcoat; the grandmother wears the dark brown tweed blazer with the ochre floral scarf. Identity reference only; do not copy the reference layout or poses. SIDE CLOSE SHOT, locked-off: Lucas as a small boy of about eight: thick wavy black hair, warm light-brown skin, large dark brown eyes, a white shirt with the collar showing at the neck under a navy blue crew-neck knitted sweater, dark olive-brown trousers, dark brown leather shoes. He is practising and suddenly hits a wrong note - he flinches, his shoulders jerk up, and he pulls both hands off the keys and back up toward his chest, his fingers curling into loose fists, his chin tucking down, his eyes flicking sideways, afraid of having played it wrong. His face stays in profile toward the keyboard; he does not turn to the camera. Grandmother: woman in her late sixties, short silver-grey bob with soft waves, thin round metal-rimmed glasses, calm lined face, dark brown tweed blazer, dark brown turtleneck, a long ochre-and-brown floral silk scarf with fringed ends hanging down the front. Her hands lift off the keys at the same moment and she stays still, watching him, letting him decide. One single action only: the boy's hands withdraw from the keys. The framing never changes, nobody else enters, no cut, no camera move. Hand-drawn 2D animation, soft flat colour with clean delicate line art, warm nostalgic amber palette, sunlight and dust in the air, paper texture. Old music room, upright piano of dark varnished wood, tall window with thin curtains, potted plants. Warm amber daylight only, no blue or cyan light. All paper and sheet music are plain, without any readable notation or lettering (the music is added in post). One continuous shot, locked-off fixed camera, one single main action, no cuts, no camera shake, no zoom, no extra people, no duplicated objects, no deformed or extra fingers, keep faces sharp and on-model, no subtitles, no logo, no UI.
```

## 六、备注

- 记录来源：`C:/work/logs/ep3_01_fix6_receipts/01_01f.json`
- 视频 sha256（全文）：`B1212EA870E893449C9A50B552FFF39EF380A38B3AA61EC8F515AF8D7941503E`

---
原始登记：`00_登记/EP3-01_01_01f_v071-b1212ea8.md`
媒体：`10-创作/二手书店的时间信封/H3输出/卡墙_20261121/01-01f_童年_Lucas_侧面近景.mp4`