---
project: 黎黎隆
type: 173-06｜review_manifest 审核正本登记
status: STAGING_CANDIDATE
created: 2026-11-30
source_issue: "674-173"
source_file: "03_角色/角色库/10_角色仓库/03_审核数据/E_MIRROR_20261130/review_store/review_manifest.json"
---

# 173-06｜review_manifest 审核正本登记

> **这是什么**：674-173 审核网页（`REVIEW_WEB_01`）的本地正本。你在网页里点的每一个红心、写的每一条灵感，都落在 `review_store/review_manifest.json` 里。这份是从 `E:\黎黎隆头像审核仓库_v1` 镜像到本地的副本，源文件 `last_synced_at = 2026-10-07T18:03:40Z`。
> **与另外两册的分工**：173-05 登记「人」（180 张未定 → UNK-001–180）；293 v1 登记「资产」（345 条 asset_id）；**本册登记「你当时的判断」**（288 条 review_state + 48 条灵感原话）。

## 统计

| 项 | 值 |
|---|---|
| 记录总数 | **288** |
| L1 头像 | 228 |
| L2 四宫格 | 60 |
| FEATURED（红心） | **18** |
| NORMAL_USABLE | 270 |
| 有灵感原话 | **48** |
| 有效记录 | **285** |
| VOID_EMPTY_SOURCE（3 字段空源行） | 3（已剔除，正本未改） |
| 能对到 293 资产索引 | 285 |
| 能对到 173-05 未定批 | 167 |

### 红心 18 条（FEATURED ≠ PASS，只代表收藏）

`H02.png`、`H05.png`、`H06.png`、`H24.png`、`HEADRERUN_A_r3c3.png`、`HEADRERUN_B_r3c3.png`、`L1_RUN-B_r3c2.png`、`L1_RUN-C_r1c3.png`、`N14.png`、`S03b_new.png`、`S09.png`、`S17_new.png`、`大头联想角色_十五款候选02_r1c3.png`、`大头联想角色_十五款候选02_r2c1.png`、`头像精修_第三组_3x5_CANDIDATE_r1c3.png`、`头像精修_第三组_3x5_CANDIDATE_r2c3.png`、`第三批_跳染_r2c4.png`、`第二批_十五头像_3x5_候选01_r1c4.png`

### VOID_EMPTY_SOURCE 3 条（293 工单里的「3 条空源行」）

- `大头联想角色_十五款候选02_r3c5.png` —— **VOID**：仅有 review_state / source_issue / stage，无 file_name、无时间戳、无灵感；已从有效统计剔除，正本 json 原字节保留
- `头像精修_3x5_CANDIDATE_r3c3.png` —— **VOID**：仅有 review_state / source_issue / stage，无 file_name、无时间戳、无灵感；已从有效统计剔除，正本 json 原字节保留
- `头像精修_第二组_3x5_CANDIDATE_r1c2.png` —— **VOID**：仅有 review_state / source_issue / stage，无 file_name、无时间戳、无灵感；已从有效统计剔除，正本 json 原字节保留

## 登记表

| # | 文件 | stage | review_state | 红心 | 灵感原话 | SHA(前16) | 在293索引 | 在173-05 |
|---:|---|---|---|---|---|---|---|---|
| 1 | `H02.png` | L1 | FEATURED | ❤️ |  | `c16181f7c31318db` | ✅ | — |
| 2 | `H03.png` | L1 | NORMAL_USABLE |  | 澈的服装 | `a8a68fb2893f65b4` | ✅ | — |
| 3 | `H05.png` | L1 | FEATURED | ❤️ |  | `faabd1127458c98e` | ✅ | — |
| 4 | `H06.png` | L1 | FEATURED | ❤️ |  | `9037de05f93aa98e` | ✅ | — |
| 5 | `H08.png` | L1 | NORMAL_USABLE |  |  | `7b92470b94d4d498` | ✅ | — |
| 6 | `H10.png` | L1 | NORMAL_USABLE |  |  | `18168aa1f3f749fa` | ✅ | — |
| 7 | `H11.png` | L1 | NORMAL_USABLE |  |  | `2945c005e03873fe` | ✅ | — |
| 8 | `H12.png` | L1 | NORMAL_USABLE |  |  | `48261bcaa4479e44` | ✅ | — |
| 9 | `H13.png` | L1 | NORMAL_USABLE |  |  | `ccd59c2698f5baaa` | ✅ | — |
| 10 | `H14.png` | L1 | NORMAL_USABLE |  | 这逼玩意反复出现 | `7ebec980540cb40f` | ✅ | — |
| 11 | `H15.png` | L1 | NORMAL_USABLE |  |  | `77f7253c10fd6c1a` | ✅ | — |
| 12 | `H16.png` | L1 | NORMAL_USABLE |  |  | `7828f241e06b3d75` | ✅ | — |
| 13 | `H17.png` | L1 | NORMAL_USABLE |  |  | `d696dfe855d4ada3` | ✅ | — |
| 14 | `H18.png` | L1 | NORMAL_USABLE |  |  | `9710b753b6de222c` | ✅ | — |
| 15 | `H19.png` | L1 | NORMAL_USABLE |  | 出现好多次了。。。。。。 | `a2f504f2adba4b57` | ✅ | — |
| 16 | `H20.png` | L1 | NORMAL_USABLE |  |  | `cc546563331c957a` | ✅ | — |
| 17 | `H21.png` | L1 | NORMAL_USABLE |  |  | `ba5ded9f9cf87392` | ✅ | — |
| 18 | `H22.png` | L1 | NORMAL_USABLE |  |  | `b14e71722cdbfbdc` | ✅ | — |
| 19 | `H23.png` | L1 | NORMAL_USABLE |  |  | `359c46813fa91b6d` | ✅ | — |
| 20 | `H24.png` | L1 | FEATURED | ❤️ |  | `e128b66d1e0c46f1` | ✅ | — |
| 21 | `H25.png` | L1 | NORMAL_USABLE |  |  | `d8922fa461da057d` | ✅ | — |
| 22 | `H26.png` | L1 | NORMAL_USABLE |  |  | `4d6603989b6ebbf2` | ✅ | — |
| 23 | `H27.png` | L1 | NORMAL_USABLE |  |  | `065ec0b73670034a` | ✅ | — |
| 24 | `HEADRERUN_A_r1c1.png` | L1 | NORMAL_USABLE |  |  | `d440a4edc3fee158` | ✅ | ✅ |
| 25 | `HEADRERUN_A_r1c2.png` | L1 | NORMAL_USABLE |  |  | `de70a9f2af55df2f` | ✅ | ✅ |
| 26 | `HEADRERUN_A_r1c3.png` | L1 | NORMAL_USABLE |  |  | `792135054bc820fd` | ✅ | ✅ |
| 27 | `HEADRERUN_A_r2c2.png` | L1 | NORMAL_USABLE |  |  | `a6b90b6631daae22` | ✅ | ✅ |
| 28 | `HEADRERUN_A_r2c3.png` | L1 | NORMAL_USABLE |  |  | `bd05983d30335195` | ✅ | ✅ |
| 29 | `HEADRERUN_A_r3c1.png` | L1 | NORMAL_USABLE |  |  | `9e8a115ae8cd3b60` | ✅ | ✅ |
| 30 | `HEADRERUN_A_r3c2.png` | L1 | NORMAL_USABLE |  | 红船帽子不准再出现 | `eaea1f36b6d99aac` | ✅ | ✅ |
| 31 | `HEADRERUN_A_r3c3.png` | L1 | FEATURED | ❤️ | 身体要够大够厚重 白色的  | `6083a2c8b288e4f4` | ✅ | ✅ |
| 32 | `HEADRERUN_A_r4c1.png` | L1 | NORMAL_USABLE |  |  | `607404dbd693b18f` | ✅ | ✅ |
| 33 | `HEADRERUN_A_r4c2.png` | L1 | NORMAL_USABLE |  |  | `44e07284afcea3ba` | ✅ | ✅ |
| 34 | `HEADRERUN_A_r4c3.png` | L1 | NORMAL_USABLE |  | 粉色学院的精灵 | `34f37e50b346ad35` | ✅ | ✅ |
| 35 | `HEADRERUN_A_r5c1.png` | L1 | NORMAL_USABLE |  |  | `df633464a95b5317` | ✅ | ✅ |
| 36 | `HEADRERUN_A_r5c2.png` | L1 | NORMAL_USABLE |  |  | `0f2c1f6c218e7f5e` | ✅ | ✅ |
| 37 | `HEADRERUN_A_r5c3.png` | L1 | NORMAL_USABLE |  |  | `7060c3aaff1f3b72` | ✅ | ✅ |
| 38 | `HEADRERUN_B_r1c1.png` | L1 | NORMAL_USABLE |  |  | `6ea27076ef5517b9` | ✅ | ✅ |
| 39 | `HEADRERUN_B_r1c2.png` | L1 | NORMAL_USABLE |  |  | `c6d196c908746551` | ✅ | ✅ |
| 40 | `HEADRERUN_B_r1c3.png` | L1 | NORMAL_USABLE |  |  | `4c5d0f18aec0e1c0` | ✅ | ✅ |
| 41 | `HEADRERUN_B_r2c1.png` | L1 | NORMAL_USABLE |  |  | `bb79aae58737aa48` | ✅ | ✅ |
| 42 | `HEADRERUN_B_r2c2.png` | L1 | NORMAL_USABLE |  |  | `b03cfcb256568edb` | ✅ | ✅ |
| 43 | `HEADRERUN_B_r2c3.png` | L1 | NORMAL_USABLE |  |  | `653ef356426f8031` | ✅ | ✅ |
| 44 | `HEADRERUN_B_r3c1.png` | L1 | NORMAL_USABLE |  |  | `029fe7e6047ead98` | ✅ | ✅ |
| 45 | `HEADRERUN_B_r3c2.png` | L1 | NORMAL_USABLE |  | 青色学院的 | `48ce3ddf4b6861c9` | ✅ | ✅ |
| 46 | `HEADRERUN_B_r3c3.png` | L1 | FEATURED | ❤️ | 很好的反派 魔物们   粉色传统自由魔物   不是红色 红色还是很组织的 这家伙不来 魔物们的派别 白色的在粉色那边   | `d61638fa4f9ad868` | ✅ | ✅ |
| 47 | `HEADRERUN_B_r4c1.png` | L1 | NORMAL_USABLE |  | 3米多高重装  但是颜色不对不是青色的铁 青色教派更好 要修 | `5664861b856ac7db` | ✅ | ✅ |
| 48 | `HEADRERUN_B_r4c2.png` | L1 | NORMAL_USABLE |  | 粉色学院的 | `1315984ac8fc4222` | ✅ | ✅ |
| 49 | `HEADRERUN_B_r4c3.png` | L1 | NORMAL_USABLE |  |  | `cc44f8444e09c065` | ✅ | ✅ |
| 50 | `HEADRERUN_B_r5c1.png` | L1 | NORMAL_USABLE |  |  | `c8f0b9bb63b113b7` | ✅ | ✅ |
| 51 | `HEADRERUN_B_r5c2.png` | L1 | NORMAL_USABLE |  |  | `6c19f1c3378b8238` | ✅ | ✅ |
| 52 | `HEADRERUN_B_r5c3.png` | L1 | NORMAL_USABLE |  |  | `5be000b12860e00c` | ✅ | ✅ |
| 53 | `L1_RUN-A_r1c1.png` | L1 | NORMAL_USABLE |  | 挺帅的 | `76eda4aa7f3a6599` | ✅ | ✅ |
| 54 | `L1_RUN-A_r1c2.png` | L1 | NORMAL_USABLE |  | 颜色不对 脖子元素不错 | `9fab02fc3afd0c73` | ✅ | ✅ |
| 55 | `L1_RUN-A_r1c3.png` | L1 | NORMAL_USABLE |  |  | `7965ff44556def1f` | ✅ | ✅ |
| 56 | `L1_RUN-A_r2c1.png` | L1 | NORMAL_USABLE |  |  | `4b967496c70757bc` | ✅ | ✅ |
| 57 | `L1_RUN-A_r2c2.png` | L1 | NORMAL_USABLE |  |  | `6bf129604d195b5e` | ✅ | ✅ |
| 58 | `L1_RUN-A_r2c3.png` | L1 | NORMAL_USABLE |  |  | `d0cddc8475863106` | ✅ | ✅ |
| 59 | `L1_RUN-A_r3c2.png` | L1 | NORMAL_USABLE |  | 帽子设计改改就好了 | `56848cbde37b433c` | ✅ | ✅ |
| 60 | `L1_RUN-A_r3c3.png` | L1 | NORMAL_USABLE |  | 比例不错 风格没课我那味道 | `6a82d473a1db5445` | ✅ | ✅ |
| 61 | `L1_RUN-A_r4c1.png` | L1 | NORMAL_USABLE |  | 比例很不错 | `d6c2d3e8407cc6a4` | ✅ | ✅ |
| 62 | `L1_RUN-A_r4c2.png` | L1 | NORMAL_USABLE |  |  | `cda095a7e82b6a46` | ✅ | ✅ |
| 63 | `L1_RUN-A_r4c3.png` | L1 | NORMAL_USABLE |  | 不错 | `24b1a71d745e6239` | ✅ | ✅ |
| 64 | `L1_RUN-A_r5c1.png` | L1 | NORMAL_USABLE |  |  | `a1924badb101738b` | ✅ | ✅ |
| 65 | `L1_RUN-A_r5c2.png` | L1 | NORMAL_USABLE |  |  | `4b93d94dd3a88fde` | ✅ | ✅ |
| 66 | `L1_RUN-A_r5c3.png` | L1 | NORMAL_USABLE |  | 没切好 像是粉色的  | `726aeb43b857faae` | ✅ | ✅ |
| 67 | `L1_RUN-B_r2c1.png` | L1 | NORMAL_USABLE |  |  | `26488d0c1ee087b9` | ✅ | ✅ |
| 68 | `L1_RUN-B_r2c2.png` | L1 | NORMAL_USABLE |  |  | `5c011078e3009a01` | ✅ | ✅ |
| 69 | `L1_RUN-B_r2c3.png` | L1 | NORMAL_USABLE |  |  | `691bfaf7581a8010` | ✅ | ✅ |
| 70 | `L1_RUN-B_r3c1.png` | L1 | NORMAL_USABLE |  |  | `d0d78e35ead97ac0` | ✅ | ✅ |
| 71 | `L1_RUN-B_r3c2.png` | L1 | FEATURED | ❤️ | 可以 | `9077d7ad70048200` | ✅ | ✅ |
| 72 | `L1_RUN-B_r4c3.png` | L1 | NORMAL_USABLE |  |  | `c6d72c1ac8e622ad` | ✅ | ✅ |
| 73 | `L1_RUN-B_r5c1.png` | L1 | NORMAL_USABLE |  |  | `3805dade5471deea` | ✅ | ✅ |
| 74 | `L1_RUN-B_r5c3.png` | L1 | NORMAL_USABLE |  |  | `35c006ee92c41ea2` | ✅ | ✅ |
| 75 | `L1_RUN-C_r1c1.png` | L1 | NORMAL_USABLE |  |  | `fc37a93745cd55eb` | ✅ | ✅ |
| 76 | `L1_RUN-C_r1c2.png` | L1 | NORMAL_USABLE |  |  | `ce41f5b56e874363` | ✅ | ✅ |
| 77 | `L1_RUN-C_r1c3.png` | L1 | FEATURED | ❤️ | 红色传统 | `6ab3db867c8d7fc2` | ✅ | ✅ |
| 78 | `L1_RUN-C_r2c1.png` | L1 | NORMAL_USABLE |  |  | `94a3ff714c6d52e3` | ✅ | ✅ |
| 79 | `L1_RUN-C_r2c2.png` | L1 | NORMAL_USABLE |  | 粉色学院的 | `0ce6688fec4ac501` | ✅ | ✅ |
| 80 | `L1_RUN-C_r2c3.png` | L1 | NORMAL_USABLE |  |  | `06c439b5e9cb7eb9` | ✅ | ✅ |
| 81 | `L1_RUN-C_r3c1.png` | L1 | NORMAL_USABLE |  | 粉色的 | `f8211136a653fb23` | ✅ | ✅ |
| 82 | `L1_RUN-C_r3c2.png` | L1 | NORMAL_USABLE |  |  | `70df12f4af4d0c42` | ✅ | ✅ |
| 83 | `L1_RUN-C_r3c3.png` | L1 | NORMAL_USABLE |  |  | `761726545c21d66c` | ✅ | ✅ |
| 84 | `L1_RUN-C_r4c1.png` | L1 | NORMAL_USABLE |  |  | `d648f78b02009168` | ✅ | ✅ |
| 85 | `L1_RUN-C_r4c2.png` | L1 | NORMAL_USABLE |  |  | `122adec0e39adfb2` | ✅ | ✅ |
| 86 | `L1_RUN-C_r4c3.png` | L1 | NORMAL_USABLE |  |  | `d8324bb0f1fa12bb` | ✅ | ✅ |
| 87 | `L1_RUN-C_r5c1.png` | L1 | NORMAL_USABLE |  | 面具挺帅的 但是帽子太傻了  | `93baf11189005bd6` | ✅ | ✅ |
| 88 | `L1_RUN-C_r5c2.png` | L1 | NORMAL_USABLE |  | 不错 | `84441fa0095560dc` | ✅ | ✅ |
| 89 | `L1_RUN-C_r5c3.png` | L1 | NORMAL_USABLE |  |  | `b4084297aa28e051` | ✅ | ✅ |
| 90 | `L2_H02_四宫格_青桶0929.png` | L2 | NORMAL_USABLE |  |  | `44a105d6bf7fe2f2` | ✅ | — |
| 91 | `L2_H03_四宫格_青桶0929.png` | L2 | NORMAL_USABLE |  |  | `5d96f150a4d0bb88` | ✅ | — |
| 92 | `L2_H04_四宫格_其它.png` | L2 | NORMAL_USABLE |  |  | `c8db71cb1526abcd` | ✅ | — |
| 93 | `L2_H04_四宫格_青桶0929.png` | L2 | NORMAL_USABLE |  |  | `13b1b40120fa0ef6` | ✅ | — |
| 94 | `L2_H05_四宫格_红桶0928.png` | L2 | NORMAL_USABLE |  |  | `886fdfe486c1daad` | ✅ | — |
| 95 | `L2_H06_四宫格_其它.png` | L2 | NORMAL_USABLE |  |  | `e2b251054c727ca0` | ✅ | — |
| 96 | `L2_H06_四宫格_青桶0929.png` | L2 | NORMAL_USABLE |  |  | `941daa3f513998db` | ✅ | — |
| 97 | `L2_H07_四宫格_青桶0929.png` | L2 | NORMAL_USABLE |  |  | `b78dd594a3250c59` | ✅ | — |
| 98 | `L2_H09_四宫格_青桶0929.png` | L2 | NORMAL_USABLE |  |  | `f570e50cf083a7e6` | ✅ | — |
| 99 | `L2_H11_四宫格_青桶0929.png` | L2 | NORMAL_USABLE |  |  | `19cbc99b601a1038` | ✅ | — |
| 100 | `L2_H13_四宫格_青桶0929.png` | L2 | NORMAL_USABLE |  |  | `138405a1447cf5a8` | ✅ | — |
| 101 | `L2_H15_四宫格_青桶0929.png` | L2 | NORMAL_USABLE |  |  | `f14854998e509472` | ✅ | — |
| 102 | `L2_H24_四宫格_L2_1006.png` | L2 | NORMAL_USABLE |  |  | `d951c5393553872a` | ✅ | — |
| 103 | `L2_H25_四宫格_红桶0928.png` | L2 | NORMAL_USABLE |  |  | `fdb6b0cdc7d9c0c2` | ✅ | — |
| 104 | `L2_H26_四宫格_红桶0928.png` | L2 | NORMAL_USABLE |  |  | `63066720761f6cc5` | ✅ | — |
| 105 | `L2_H29_四宫格_红桶0928.png` | L2 | NORMAL_USABLE |  |  | `f1935eaf0adadcb1` | ✅ | — |
| 106 | `L2_L1_RUN-B_r3c2_四宫格_173-01-006.png` | L2 | NORMAL_USABLE |  |  | `4c1e2668f47b1224` | ✅ | — |
| 107 | `L2_L1_RUN-C_r1c3_四宫格_173-01-007.png` | L2 | NORMAL_USABLE |  |  | `e2aa03ef271a6a8d` | ✅ | — |
| 108 | `L2_N01_四宫格_红桶0928.png` | L2 | NORMAL_USABLE |  |  | `bbe56caff6b87842` | ✅ | — |
| 109 | `L2_N02_四宫格_青桶0929.png` | L2 | NORMAL_USABLE |  |  | `155e085b54a092f8` | ✅ | — |
| 110 | `L2_N03_四宫格_青桶0929.png` | L2 | NORMAL_USABLE |  |  | `3ced500bdb736de5` | ✅ | — |
| 111 | `L2_N04_四宫格_青桶0929.png` | L2 | NORMAL_USABLE |  |  | `430b76dfd4934908` | ✅ | — |
| 112 | `L2_N05_四宫格_青桶0929.png` | L2 | NORMAL_USABLE |  |  | `61807279c646a607` | ✅ | — |
| 113 | `L2_N07_四宫格_青桶0929.png` | L2 | NORMAL_USABLE |  |  | `6230980410c814cb` | ✅ | — |
| 114 | `L2_N09_四宫格_青桶0929.png` | L2 | NORMAL_USABLE |  |  | `9f664e92d0213e07` | ✅ | — |
| 115 | `L2_N10_四宫格_青桶0929.png` | L2 | NORMAL_USABLE |  |  | `9abd50935730ae1b` | ✅ | — |
| 116 | `L2_N11_四宫格_青桶0929.png` | L2 | NORMAL_USABLE |  |  | `eab0149f51f90abd` | ✅ | — |
| 117 | `L2_N13_四宫格_青桶0929.png` | L2 | NORMAL_USABLE |  |  | `82de9cbab8e72f6c` | ✅ | — |
| 118 | `L2_N14_四宫格_红桶0928.png` | L2 | NORMAL_USABLE |  |  | `e983ef6b3ded9871` | ✅ | — |
| 119 | `L2_N16_四宫格_青桶0929.png` | L2 | NORMAL_USABLE |  |  | `e371e6e8d146dabe` | ✅ | — |
| 120 | `L2_N17_四宫格_红桶0928.png` | L2 | NORMAL_USABLE |  |  | `995a2b2f947d25e5` | ✅ | — |
| 121 | `L2_N21_四宫格_青桶0929.png` | L2 | NORMAL_USABLE |  |  | `8de430c0af887eb9` | ✅ | — |
| 122 | `L2_N24_四宫格_青桶0929.png` | L2 | NORMAL_USABLE |  |  | `f4138573a82a6a25` | ✅ | — |
| 123 | `L2_N26_四宫格_红桶0928.png` | L2 | NORMAL_USABLE |  |  | `bdb937ac929b0fbe` | ✅ | — |
| 124 | `L2_N29_四宫格_青桶0929.png` | L2 | NORMAL_USABLE |  |  | `867671c60a320418` | ✅ | — |
| 125 | `L2_N30_四宫格_红桶0928.png` | L2 | NORMAL_USABLE |  |  | `41b9f721b343b074` | ✅ | — |
| 126 | `L2_NA_四宫格_资产库.png` | L2 | NORMAL_USABLE |  |  | `120545b1b8813076` | ✅ | — |
| 127 | `L2_NEW02_四宫格_新角色0920.png` | L2 | NORMAL_USABLE |  |  | `cbed937860131ea7` | ✅ | — |
| 128 | `L2_NEW03_四宫格_新角色0920.png` | L2 | NORMAL_USABLE |  |  | `2c3b02d45b221210` | ✅ | — |
| 129 | `L2_NEW04_四宫格_新角色0920.png` | L2 | NORMAL_USABLE |  |  | `c27df2eeb0e2b39c` | ✅ | — |
| 130 | `L2_NEW05_四宫格_新角色0920.png` | L2 | NORMAL_USABLE |  |  | `ac13f74ae6f6bbfb` | ✅ | — |
| 131 | `L2_NEW06_四宫格_新角色0920.png` | L2 | NORMAL_USABLE |  |  | `e079110a553992c2` | ✅ | — |
| 132 | `L2_NEW07_四宫格_新角色0920.png` | L2 | NORMAL_USABLE |  |  | `fecfb51e6cf6a4aa` | ✅ | — |
| 133 | `L2_NEW08_四宫格_新角色0920.png` | L2 | NORMAL_USABLE |  |  | `517c0071497b85a7` | ✅ | — |
| 134 | `L2_NEW09_四宫格_新角色0920.png` | L2 | NORMAL_USABLE |  |  | `a248d75db7909ce1` | ✅ | — |
| 135 | `L2_NEW10_四宫格_新角色0920.png` | L2 | NORMAL_USABLE |  |  | `8d5c74f0dac6a04b` | ✅ | — |
| 136 | `L2_NEW11_四宫格_新角色0920.png` | L2 | NORMAL_USABLE |  |  | `ce9d6d84039c50f1` | ✅ | — |
| 137 | `L2_NEW12_四宫格_新角色0920.png` | L2 | NORMAL_USABLE |  |  | `aeaede3d8abf5502` | ✅ | — |
| 138 | `L2_NEW13_四宫格_新角色0920.png` | L2 | NORMAL_USABLE |  |  | `36c19b0e4fb163f5` | ✅ | — |
| 139 | `L2_S03_四宫格_L2_1006.png` | L2 | NORMAL_USABLE |  |  | `791d35f1b205e2b8` | ✅ | — |
| 140 | `L2_S06_四宫格_红桶0928.png` | L2 | NORMAL_USABLE |  |  | `dd4f96a31b63ee62` | ✅ | — |
| 141 | `L2_S09_四宫格_红桶0928.png` | L2 | NORMAL_USABLE |  |  | `59d091096580dde1` | ✅ | — |
| 142 | `L2_S10_四宫格_资产库.png` | L2 | NORMAL_USABLE |  |  | `393ec6ac8f17a54c` | ✅ | — |
| 143 | `L2_S11_四宫格_红桶0928.png` | L2 | NORMAL_USABLE |  |  | `30d7662ee4155ffc` | ✅ | — |
| 144 | `L2_S12_四宫格_红桶0928.png` | L2 | NORMAL_USABLE |  |  | `aaeb24b5c5cc1e70` | ✅ | — |
| 145 | `L2_大头联想角色_十五款候选02_r1c3_四宫格_173-01-013.png` | L2 | NORMAL_USABLE |  |  | `2244d455c9ff9acc` | ✅ | — |
| 146 | `L2_大头联想角色_十五款候选02_r2c1_四宫格_173-01-014.png` | L2 | NORMAL_USABLE |  |  | `dde65bf0cc51b432` | ✅ | — |
| 147 | `L2_头像精修_第三组_3x5_CANDIDATE_r1c3_四宫格_173-01-015.png` | L2 | NORMAL_USABLE |  |  | `ee3ed5629ab623ed` | ✅ | — |
| 148 | `L2_头像精修_第三组_3x5_CANDIDATE_r2c3_四宫格_173-01-016.png` | L2 | NORMAL_USABLE |  |  | `6b679784906db0f8` | ✅ | — |
| 149 | `L2_第二批_十五头像_3x5_候选01_r1c4_四宫格_173-01-018.png` | L2 | NORMAL_USABLE |  |  | `c9ed08b988328fa4` | ✅ | — |
| 150 | `N01.png` | L1 | NORMAL_USABLE |  |  | `33bb0483ad16263b` | ✅ | — |
| 151 | `N02.png` | L1 | NORMAL_USABLE |  |  | `ca1e8804dfcf7490` | ✅ | — |
| 152 | `N04.png` | L1 | NORMAL_USABLE |  |  | `06891a29139923eb` | ✅ | — |
| 153 | `N05.png` | L1 | NORMAL_USABLE |  |  | `68e5bdb5874f1faf` | ✅ | — |
| 154 | `N06.png` | L1 | NORMAL_USABLE |  | 什么逼玩意 | `ef1addfacc9c6dda` | ✅ | — |
| 155 | `N07.png` | L1 | NORMAL_USABLE |  |  | `7f9166df23017f18` | ✅ | — |
| 156 | `N08.png` | L1 | NORMAL_USABLE |  |  | `81c61cd99506b7e0` | ✅ | — |
| 157 | `N09.png` | L1 | NORMAL_USABLE |  |  | `c509938396e9c795` | ✅ | — |
| 158 | `N10.png` | L1 | NORMAL_USABLE |  |  | `068f9e819fdf5906` | ✅ | — |
| 159 | `N11.png` | L1 | NORMAL_USABLE |  |  | `752a7949f8c5c43b` | ✅ | — |
| 160 | `N12.png` | L1 | NORMAL_USABLE |  |  | `061126a16c1a670b` | ✅ | — |
| 161 | `N13.png` | L1 | NORMAL_USABLE |  |  | `8c5d1866c6787212` | ✅ | — |
| 162 | `N14.png` | L1 | FEATURED | ❤️ | 主要角色级别 | `20ec779ee6cb94eb` | ✅ | — |
| 163 | `N15.png` | L1 | NORMAL_USABLE |  |  | `5e4a007c56826b66` | ✅ | — |
| 164 | `N16.png` | L1 | NORMAL_USABLE |  |  | `35a8f0f10ac7c2e7` | ✅ | — |
| 165 | `N17.png` | L1 | NORMAL_USABLE |  |  | `95b4ce4b93d5cd0b` | ✅ | — |
| 166 | `N18.png` | L1 | NORMAL_USABLE |  |  | `3f90f4adecfb2d6e` | ✅ | — |
| 167 | `N19.png` | L1 | NORMAL_USABLE |  |  | `bdf450e7ebd058b2` | ✅ | — |
| 168 | `N20.png` | L1 | NORMAL_USABLE |  | 基因异种  | `a1e1f1d69e28173c` | ✅ | — |
| 169 | `N21.png` | L1 | NORMAL_USABLE |  | nx zx角色 | `0a5701c2095ab65b` | ✅ | — |
| 170 | `N22.png` | L1 | NORMAL_USABLE |  |  | `ec958ec6ef71712e` | ✅ | — |
| 171 | `N23.png` | L1 | NORMAL_USABLE |  |  | `e3ed036778aefbd2` | ✅ | — |
| 172 | `N24.png` | L1 | NORMAL_USABLE |  |  | `c8db45d9cb45ae58` | ✅ | — |
| 173 | `N25.png` | L1 | NORMAL_USABLE |  |  | `02835ffac18b1d99` | ✅ | — |
| 174 | `N26.png` | L1 | NORMAL_USABLE |  |  | `faed95ec0b24ee3c` | ✅ | — |
| 175 | `N27.png` | L1 | NORMAL_USABLE |  |  | `7f6b1a873085317e` | ✅ | — |
| 176 | `N28.png` | L1 | NORMAL_USABLE |  |  | `aed64780d4de0d64` | ✅ | — |
| 177 | `N29.png` | L1 | NORMAL_USABLE |  |  | `0c8edfe6a8efea94` | ✅ | — |
| 178 | `N30.png` | L1 | NORMAL_USABLE |  |  | `eec90399b9b75dbf` | ✅ | — |
| 179 | `S03_new.png` | L1 | NORMAL_USABLE |  | 反派 | `b6ed42b70307ff9e` | ✅ | — |
| 180 | `S03b_new.png` | L1 | FEATURED | ❤️ | 主要角色级别 | `fb1706a7314d9062` | ✅ | — |
| 181 | `S09.png` | L1 | FEATURED | ❤️ | 粉色的世界观的 传统魔法学院的  黑金 黑色的魔法人 会黑金造物 灵魂小魔物们 | `3fb5d1735086f389` | ✅ | — |
| 182 | `S10.png` | L1 | NORMAL_USABLE |  | 已完成主角四宫格非常优秀 | `21db31fe107d3246` | ✅ | — |
| 183 | `S13_new.png` | L1 | NORMAL_USABLE |  |  | `153122005a6b8e98` | ✅ | — |
| 184 | `S14_new.png` | L1 | NORMAL_USABLE |  |  | `64bcf3195e0d76f1` | ✅ | — |
| 185 | `S16_new.png` | L1 | NORMAL_USABLE |  |  | `b2566cc7fed7dd64` | ✅ | — |
| 186 | `S17_new.png` | L1 | FEATURED | ❤️ | 教皇参考主角画 | `4db434ec9a119810` | ✅ | — |
| 187 | `S18_new.png` | L1 | NORMAL_USABLE |  |  | `0d12e25840b9e8d4` | ✅ | — |
| 188 | `全新角色头像_3x5_CANDIDATE_r4c2.png` | L1 | NORMAL_USABLE |  | 没切好 角色不错 风格不对 可以修 | `93530a90c0471c88` | ✅ | ✅ |
| 189 | `全新角色头像_3x5_CANDIDATE_r5c1.png` | L1 | NORMAL_USABLE |  | 没切好 可以修 风格不对 | `64ebc61f5f57afba` | ✅ | ✅ |
| 190 | `大头联想角色_八款候选02_r1c1.png` | L1 | NORMAL_USABLE |  |  | `326d791ed4faddfb` | ✅ | ✅ |
| 191 | `大头联想角色_八款候选02_r1c2.png` | L1 | NORMAL_USABLE |  |  | `7f115a06910b5071` | ✅ | ✅ |
| 192 | `大头联想角色_八款候选02_r1c4.png` | L1 | NORMAL_USABLE |  |  | `ef83fba28866de87` | ✅ | ✅ |
| 193 | `大头联想角色_八款候选02_r2c1.png` | L1 | NORMAL_USABLE |  | 还不错 | `45374f49a8778790` | ✅ | ✅ |
| 194 | `大头联想角色_八款候选02_r2c3.png` | L1 | NORMAL_USABLE |  | 挺好的就 以及反复出现 | `9f06571b4994c7cf` | ✅ | ✅ |
| 195 | `大头联想角色_十五款3x5_候选03_r1c3.png` | L1 | NORMAL_USABLE |  |  | `3129f87e76e1805b` | ✅ | ✅ |
| 196 | `大头联想角色_十五款3x5_候选03_r1c5.png` | L1 | NORMAL_USABLE |  | 红色学院 | `72a84cee47799cf0` | ✅ | ✅ |
| 197 | `大头联想角色_十五款3x5_候选03_r2c4.png` | L1 | NORMAL_USABLE |  | 4宫格非常优秀 | `5f46b111c7b900b3` | ✅ | ✅ |
| 198 | `大头联想角色_十五款3x5_候选03_r2c5.png` | L1 | NORMAL_USABLE |  |  | `0459942036358de6` | ✅ | ✅ |
| 199 | `大头联想角色_十五款3x5_候选03_r3c3.png` | L1 | NORMAL_USABLE |  |  | `f8f8bf7141b67e01` | ✅ | ✅ |
| 200 | `大头联想角色_十五款候选02_r1c3.png` | L1 | FEATURED | ❤️ |  | `1aab6b0ae7e9981d` | ✅ | ✅ |
| 201 | `大头联想角色_十五款候选02_r1c5.png` | L1 | NORMAL_USABLE |  | 可以入配角 | `0c129063d45b9c07` | ✅ | ✅ |
| 202 | `大头联想角色_十五款候选02_r2c1.png` | L1 | FEATURED | ❤️ | 重复切没切好 | `b0816f5a4054f892` | ✅ | ✅ |
| 203 | `大头联想角色_十五款候选02_r2c2.png` | L1 | NORMAL_USABLE |  | 还不错 | `bd80ec09ab308d82` | ✅ | ✅ |
| 204 | `大头联想角色_十五款候选02_r2c4.png` | L1 | NORMAL_USABLE |  |  | `5077cf6ca49c9264` | ✅ | ✅ |
| 205 | `大头联想角色_十五款候选02_r2c5.png` | L1 | NORMAL_USABLE |  |  | `110061a85c4f4d60` | ✅ | ✅ |
| 206 | `大头联想角色_十五款候选02_r3c1.png` | L1 | NORMAL_USABLE |  | 主角级别 青色教派战力 | `ce352da098aa4fbd` | ✅ | ✅ |
| 207 | `大头联想角色_十五款候选02_r3c2.png` | L1 | NORMAL_USABLE |  |  | `6b5fc2fc10053249` | ✅ | ✅ |
| 208 | `大头联想角色_十五款候选02_r3c3.png` | L1 | NORMAL_USABLE |  |  | `605db18db41aaacc` | ✅ | ✅ |
| 209 | `大头联想角色_十五款候选02_r3c4.png` | L1 | NORMAL_USABLE |  |  | `ded1972ec63d35cf` | ✅ | ✅ |
| 210 | `大头联想角色_十五款候选02_r3c5.png` | L1 | NORMAL_USABLE |  |  | `e2620ff35839c159` | — | ✅ |
| 211 | `头像精修_3x5_CANDIDATE_r2c3.png` | L1 | NORMAL_USABLE |  |  | `2c5bc0817919b830` | ✅ | ✅ |
| 212 | `头像精修_3x5_CANDIDATE_r3c1.png` | L1 | NORMAL_USABLE |  |  | `4f2dd329ace0c3fd` | ✅ | ✅ |
| 213 | `头像精修_3x5_CANDIDATE_r3c2.png` | L1 | NORMAL_USABLE |  |  | `ca4099f0ccbd9aca` | ✅ | ✅ |
| 214 | `头像精修_3x5_CANDIDATE_r3c3.png` | L1 | NORMAL_USABLE |  |  | `d60e9d80d03f0674` | — | ✅ |
| 215 | `头像精修_3x5_CANDIDATE_r4c1.png` | L1 | NORMAL_USABLE |  |  | `3f0d5ca9027ed114` | ✅ | ✅ |
| 216 | `头像精修_3x5_CANDIDATE_r4c2.png` | L1 | NORMAL_USABLE |  |  | `487a7addddce32e5` | ✅ | ✅ |
| 217 | `头像精修_3x5_CANDIDATE_r4c3.png` | L1 | NORMAL_USABLE |  |  | `acc80c8196d795da` | ✅ | ✅ |
| 218 | `头像精修_3x5_CANDIDATE_r5c1.png` | L1 | NORMAL_USABLE |  |  | `cb3f008c06b39b6a` | ✅ | ✅ |
| 219 | `头像精修_3x5_CANDIDATE_r5c2.png` | L1 | NORMAL_USABLE |  |  | `28104b736750952c` | ✅ | ✅ |
| 220 | `头像精修_3x5_CANDIDATE_r5c3.png` | L1 | NORMAL_USABLE |  |  | `32d5974c4bc20c5b` | ✅ | ✅ |
| 221 | `头像精修_第三组_3x5_CANDIDATE_r1c1.png` | L1 | NORMAL_USABLE |  |  | `d432c9b97d636024` | ✅ | ✅ |
| 222 | `头像精修_第三组_3x5_CANDIDATE_r1c2.png` | L1 | NORMAL_USABLE |  | 还不错 | `3c2773d5b77f9182` | ✅ | ✅ |
| 223 | `头像精修_第三组_3x5_CANDIDATE_r1c3.png` | L1 | FEATURED | ❤️ | 主要角色级别 | `6bf5d1dabb6c243e` | ✅ | ✅ |
| 224 | `头像精修_第三组_3x5_CANDIDATE_r2c3.png` | L1 | FEATURED | ❤️ |  | `50dd21fdf40ea4f6` | ✅ | ✅ |
| 225 | `头像精修_第三组_3x5_CANDIDATE_r4c1.png` | L1 | NORMAL_USABLE |  |  | `5445f006fcb75e57` | ✅ | ✅ |
| 226 | `头像精修_第三组_3x5_CANDIDATE_r4c3.png` | L1 | NORMAL_USABLE |  |  | `bb573e7f0ed28950` | ✅ | ✅ |
| 227 | `头像精修_第三组_3x5_CANDIDATE_r5c1.png` | L1 | NORMAL_USABLE |  | 没拆且好 | `5065960bf4280cfd` | ✅ | ✅ |
| 228 | `头像精修_第三组_3x5_CANDIDATE_r5c3.png` | L1 | NORMAL_USABLE |  |  | `d8190e5a08b8d633` | ✅ | ✅ |
| 229 | `头像精修_第二组_3x5_CANDIDATE_r1c1.png` | L1 | NORMAL_USABLE |  |  | `66519de00e683221` | ✅ | ✅ |
| 230 | `头像精修_第二组_3x5_CANDIDATE_r1c2.png` | L1 | NORMAL_USABLE |  |  | `3894052600de1036` | — | ✅ |
| 231 | `头像精修_第二组_3x5_CANDIDATE_r1c3.png` | L1 | NORMAL_USABLE |  |  | `02fe164ef3f2ba53` | ✅ | ✅ |
| 232 | `头像精修_第二组_3x5_CANDIDATE_r2c2.png` | L1 | NORMAL_USABLE |  |  | `e135081b1bef4a94` | ✅ | ✅ |
| 233 | `头像精修_第二组_3x5_CANDIDATE_r3c1.png` | L1 | NORMAL_USABLE |  |  | `45774b03f4479bbd` | ✅ | ✅ |
| 234 | `头像精修_第二组_3x5_CANDIDATE_r3c2.png` | L1 | NORMAL_USABLE |  |  | `fd3d16fa55b6f352` | ✅ | ✅ |
| 235 | `头像精修_第二组_3x5_CANDIDATE_r5c3.png` | L1 | NORMAL_USABLE |  | 出现三次 | `89d5541cd1c472fe` | ✅ | ✅ |
| 236 | `第三批_城市_r1c1.png` | L1 | NORMAL_USABLE |  |  | `a1b3f0996dc853f4` | ✅ | ✅ |
| 237 | `第三批_城市_r1c2.png` | L1 | NORMAL_USABLE |  |  | `710290752eb5b956` | ✅ | ✅ |
| 238 | `第三批_城市_r1c4.png` | L1 | NORMAL_USABLE |  |  | `cc3b04cc9bed44c1` | ✅ | ✅ |
| 239 | `第三批_城市_r1c5.png` | L1 | NORMAL_USABLE |  |  | `06413b3751beeec6` | ✅ | ✅ |
| 240 | `第三批_城市_r2c1.png` | L1 | NORMAL_USABLE |  |  | `446bd9475941615c` | ✅ | ✅ |
| 241 | `第三批_城市_r2c2.png` | L1 | NORMAL_USABLE |  |  | `106eb23756be0a6f` | ✅ | ✅ |
| 242 | `第三批_城市_r2c3.png` | L1 | NORMAL_USABLE |  |  | `d8a4e616fcbaec94` | ✅ | ✅ |
| 243 | `第三批_城市_r2c4.png` | L1 | NORMAL_USABLE |  |  | `e01db43b7725d6eb` | ✅ | ✅ |
| 244 | `第三批_城市_r2c5.png` | L1 | NORMAL_USABLE |  |  | `6a5217631ccfad4d` | ✅ | ✅ |
| 245 | `第三批_城市_r3c1.png` | L1 | NORMAL_USABLE |  |  | `45a36d61dad91d0a` | ✅ | ✅ |
| 246 | `第三批_城市_r3c2.png` | L1 | NORMAL_USABLE |  |  | `edbec669ea19e217` | ✅ | ✅ |
| 247 | `第三批_城市_r3c3.png` | L1 | NORMAL_USABLE |  |  | `06f32a6054d775de` | ✅ | ✅ |
| 248 | `第三批_城市_r3c4.png` | L1 | NORMAL_USABLE |  |  | `c74d717763438c91` | ✅ | ✅ |
| 249 | `第三批_城市_r3c5.png` | L1 | NORMAL_USABLE |  |  | `78166adad9ea8006` | ✅ | ✅ |
| 250 | `第三批_跳染_r1c1.png` | L1 | NORMAL_USABLE |  |  | `72c33057d22a036a` | ✅ | ✅ |
| 251 | `第三批_跳染_r1c2.png` | L1 | NORMAL_USABLE |  |  | `c5ad00b9896f3b47` | ✅ | ✅ |
| 252 | `第三批_跳染_r1c3.png` | L1 | NORMAL_USABLE |  |  | `787877b859673e94` | ✅ | ✅ |
| 253 | `第三批_跳染_r1c4.png` | L1 | NORMAL_USABLE |  |  | `b770b16510fcf3c7` | ✅ | ✅ |
| 254 | `第三批_跳染_r1c5.png` | L1 | NORMAL_USABLE |  |  | `c1757827e7295504` | ✅ | ✅ |
| 255 | `第三批_跳染_r2c1.png` | L1 | NORMAL_USABLE |  |  | `0bae0b33fae92090` | ✅ | ✅ |
| 256 | `第三批_跳染_r2c2.png` | L1 | NORMAL_USABLE |  |  | `3915c6f946c5401f` | ✅ | ✅ |
| 257 | `第三批_跳染_r2c3.png` | L1 | NORMAL_USABLE |  |  | `ad3edcebdd5fc1a0` | ✅ | ✅ |
| 258 | `第三批_跳染_r2c4.png` | L1 | FEATURED | ❤️ | 粉色传统学院的
 | `b1e0c28aa11bc061` | ✅ | ✅ |
| 259 | `第三批_跳染_r2c5.png` | L1 | NORMAL_USABLE |  |  | `6a4f430fd1abfe45` | ✅ | ✅ |
| 260 | `第三批_跳染_r3c1.png` | L1 | NORMAL_USABLE |  |  | `f79462d2d3ed797c` | ✅ | ✅ |
| 261 | `第三批_跳染_r3c2.png` | L1 | NORMAL_USABLE |  |  | `7003d54ef58e8d40` | ✅ | ✅ |
| 262 | `第三批_跳染_r3c3.png` | L1 | NORMAL_USABLE |  |  | `5fd79b794460acc2` | ✅ | ✅ |
| 263 | `第三批_跳染_r3c4.png` | L1 | NORMAL_USABLE |  |  | `7309b5ad9264af6c` | ✅ | ✅ |
| 264 | `第三批_跳染_r3c5.png` | L1 | NORMAL_USABLE |  |  | `2d79efa00a9d6564` | ✅ | ✅ |
| 265 | `第三批_边境_r1c1.png` | L1 | NORMAL_USABLE |  |  | `1a3a9646f1a208c4` | ✅ | ✅ |
| 266 | `第三批_边境_r1c2.png` | L1 | NORMAL_USABLE |  |  | `b1396e63c2542490` | ✅ | ✅ |
| 267 | `第三批_边境_r1c3.png` | L1 | NORMAL_USABLE |  |  | `8ef7b67e09c60cb7` | ✅ | ✅ |
| 268 | `第三批_边境_r1c4.png` | L1 | NORMAL_USABLE |  |  | `de6cde57952b2561` | ✅ | ✅ |
| 269 | `第三批_边境_r1c5.png` | L1 | NORMAL_USABLE |  |  | `ff4a111db05d0097` | ✅ | ✅ |
| 270 | `第三批_边境_r2c1.png` | L1 | NORMAL_USABLE |  |  | `bcbbf2c69f78ed97` | ✅ | ✅ |
| 271 | `第三批_边境_r2c2.png` | L1 | NORMAL_USABLE |  |  | `e9cd457894264406` | ✅ | ✅ |
| 272 | `第三批_边境_r2c3.png` | L1 | NORMAL_USABLE |  |  | `6a1394b1606115bf` | ✅ | ✅ |
| 273 | `第三批_边境_r2c4.png` | L1 | NORMAL_USABLE |  |  | `928cd2c87507862b` | ✅ | ✅ |
| 274 | `第三批_边境_r2c5.png` | L1 | NORMAL_USABLE |  | 红色 | `5e699a3df9854678` | ✅ | ✅ |
| 275 | `第三批_边境_r3c1.png` | L1 | NORMAL_USABLE |  |  | `06c7f801619d6dfa` | ✅ | ✅ |
| 276 | `第三批_边境_r3c2.png` | L1 | NORMAL_USABLE |  |  | `843d3ac5239b7c79` | ✅ | ✅ |
| 277 | `第三批_边境_r3c3.png` | L1 | NORMAL_USABLE |  |  | `b099732309871d90` | ✅ | ✅ |
| 278 | `第三批_边境_r3c4.png` | L1 | NORMAL_USABLE |  |  | `3e46c05dc82dcce9` | ✅ | ✅ |
| 279 | `第三批_边境_r3c5.png` | L1 | NORMAL_USABLE |  |  | `109a5d56c7475cea` | ✅ | ✅ |
| 280 | `第二批_十五头像_3x5_候选01_r1c2.png` | L1 | NORMAL_USABLE |  |  | `373320b71784ee7e` | ✅ | ✅ |
| 281 | `第二批_十五头像_3x5_候选01_r1c3.png` | L1 | NORMAL_USABLE |  |  | `f76cd0759a053ac1` | ✅ | ✅ |
| 282 | `第二批_十五头像_3x5_候选01_r1c4.png` | L1 | FEATURED | ❤️ |  | `a7f4b8f0dc8c6f4f` | ✅ | ✅ |
| 283 | `第二批_十五头像_3x5_候选01_r2c1.png` | L1 | NORMAL_USABLE |  |  | `cffeb630b531ba1d` | ✅ | ✅ |
| 284 | `第二批_十五头像_3x5_候选01_r2c2.png` | L1 | NORMAL_USABLE |  |  | `e151d54bb66f4991` | ✅ | ✅ |
| 285 | `第二批_十五头像_3x5_候选01_r2c5.png` | L1 | NORMAL_USABLE |  |  | `99998f7759ba2731` | ✅ | ✅ |
| 286 | `第二批_十五头像_3x5_候选01_r3c1.png` | L1 | NORMAL_USABLE |  |  | `e60f2236b48a9ba4` | ✅ | ✅ |
| 287 | `第二批_十五头像_3x5_候选01_r3c2.png` | L1 | NORMAL_USABLE |  |  | `a03c87af84683d35` | ✅ | ✅ |
| 288 | `第二批_十五头像_3x5_候选01_r3c5.png` | L1 | NORMAL_USABLE |  |  | `67dc589dc5518b10` | ✅ | ✅ |

## 历史备份（同目录，一并镜像）

- `color_map_undated.json`（16.2 KB，0 items）
- `last_run_summary.json`（0.1 KB，0 items）
- `review_manifest.backup_20261006_补池前.json`（49.4 KB，148 items）
- `review_manifest.backup_20261007_L2分离前.json`（100.4 KB，297 items）
- `review_manifest.json`（104.8 KB，288 items）
- `review_manifest.json.backup_20261008_导入缺口四宫格前.json`（101.6 KB，281 items）

## 口径提醒

1. **FEATURED 红心 ≠ PASS**。本册只照录你点的红心，不替代 173 的逐条 USER 裁决。
2. **NORMAL_USABLE ≠ 可用**。它只是「没被标红心也没被标删」的默认态。
3. **灵感原话是原始素材**，不修改、不润色；时间戳保留在正本 json 里，本表不外扩。
4. 这份正本是 `REVIEW_WEB_01` 的读入源（`store.items`）。下次跑网页审核时把 `E_MIRROR_20261130/review_store/` 整体复制回目标目录即可恢复全部红心与灵感。

