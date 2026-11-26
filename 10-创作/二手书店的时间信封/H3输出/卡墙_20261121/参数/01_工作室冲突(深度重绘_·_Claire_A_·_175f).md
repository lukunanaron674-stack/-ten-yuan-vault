# 01 工作室冲突（深度重绘 · Claire A · 175f）

> **EP1-01 卡1** · 工作室冲突 · Claire 深度重绘 · 第 1 镜

## 一、实测规格

| 项 | 值 |
|---|---|
| 画幅 | `1024×576` |
| 帧率 | `24.0 fps` |
| 帧数 | `175` |
| 时长 | `7.292 s` |
| 编码 | `h264 / yuv420p` |
| 码率 | `1.31 Mbps`（视频） / `1.46 Mbps`（封装） |
| 体积 | `1.27 MB`（1,329,755 B） |
| SHA256 | `432533B82E21B4D88B19A80C32313597E2E2E694B2EB57A3129476FABEECE8F1` |

## 二、生成参数

| 项 | 值 |
|---|---|
| 版本号 | `v082-432533b8` |
| 卡 / 时间码 | B1-EP1-01 卡1 · 0.00–7.29 s |
| 景别 / 机位 | 源片逐帧 DA3 深度（min_max）→ 深度序列当 `ref_video`；Claire 正本头像+三视图当 `ref_image`；`audio_mode=lock_source` 锁原片音轨 |
| 模型栈 | UNET `minimax_h3_ref2va_pruned_int8_convrot.safetensors` + CLIP `qwen3vl_32b_minimax_h3_nvfp4_awq` + 视频VAE `minimax_h3_video_vae_int8_convrot` + 音频VAE `minimax_h3_audio_vae_fp32`；T8 Hybrid（AudioConditioningT8 → DualClockSamplerT8 → AVDecodeT8），`steps=8` / `native_flow` / `dual_clock_euler` / `shift_video=12.0` / `shift_audio=3.0` / **无 LoRA** / `task_type=Hybrid` / `audio_mode=native` / `strict_prompt_tags=true` / `audio_denoise_strength=0.35 |

## 三、质量指标（本轮统一自算）

> 口径：ffmpeg 均匀抽 20 帧 → 320×176 灰度 → 相邻帧平均绝对差。
> 与 10-31 旧记录不可直接比（采样口径不同），本墙 57 条同一口径。

| 项 | 值 |
|---|---|
| motion 均值 | `14.232` |
| motion 峰值 | `26.163` |
| 亮度 首帧 / 末帧 | `80.1` / `92.5` |
| motion 序列（19 段） | `14.99 14.52 16.39 15.47 16.67 26.16 16.50 19.74 11.37 12.93 10.79 15.30 7.10 4.93 8.03 9.62 14.93 20.51 14.47` |

## 五、Prompt 全文

⚠️ 原始登记 md 未收录 Prompt 全文，仅存规格与模型栈。

## 六、备注

- 深度提取 20 s，重绘 165 s；H3 不会把画面画成灰图，结构/机位跟深度走、身份跟 ref 走。
- 视频 sha256（全文）：`432533B82E21B4D88B19A80C32313597E2E2E694B2EB57A3129476FABEECE8F1`

---
原始登记：`00_登记/EP1-01_C1A深度重绘_v082-432533b8.md`
媒体：`10-创作/二手书店的时间信封/H3输出/卡墙_20261121/01_工作室冲突(深度重绘_·_Claire_A_·_175f).mp4`