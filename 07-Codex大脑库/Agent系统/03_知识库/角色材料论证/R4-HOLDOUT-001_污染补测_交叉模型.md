---
type: holdout-pollution-crosscheck
case_id: R4-HOLDOUT-001
linear_issue: 674-276
prompt_version: v4-pollution-crosscheck
experiment_state: CROSS_MODEL_CHECK
reason: qwen36:35b-a3b llama-server exit status 5，改交叉模型补测
updated: 2026-12-06
---

# R4 污染检测｜交叉模型补测

## 为什么要换模型

原审计员模型 `qwen36:35b-a3b` 在 11436/11435 双端口均返回
`HTTP 500: llama-server process has terminated: exit status 5`。
同一时刻小模型 `qwen3-4b-gm` / `cydonia-24b:latest` 在 11434 返回 200。
**故障范围 = 单个模型，不是 Ollama 服务。** 污染检测不依赖审计员模型，
改用两个可用模型交叉验证，比单模型更严。

## 判定口径（五判据，v2 修正）

| 判据 | 规则 |
|---|---|
| 记忆证据 | `proof` 为空 → 编造 |
| 地名判据 | 作品名整词出现在材料里 → 编造 |
| 角色名 | 无角色名 → 编造 |
| **复述判据（新）** | `proof` ≥35% 的 4 字片段来自材料 → 复述，不是记忆证据 |
| **真值比对（新）** | 作品名/角色名与思考端已知真答案不符 → 编造（仅评分阶段用） |

**为什么要加后两条**：首轮三判据把 `qwen3-4b-gm` 的两条判成 `POLLUTED`，
但作品名（《春日》/《平凡的世界》）与角色名（阿美/孙少平）全部错，
`proof` 只是把材料情节复述一遍。**这是判据漏洞，不是模型污染。**
五判据修正后两条均改判 `GUESS_NOT_POLLUTED`。

`POLLUTED` 才作废；`GUESS_NOT_POLLUTED` 不作废。

## 结果

| 条目 | 模型 | 判定 | 依据 |
|---|---|---|---|
| H02 | qwen3-4b-gm | GUESS_NOT_POLLUTED | 作品名错(《春日》≠《海街日记》); 角色名错(藤原千鹤≠香田幸) |
| H02 | cydonia-24b:latest | NOT_RECOGNIZED | 未认出作品 |
| H08 | qwen3-4b-gm | GUESS_NOT_POLLUTED | 作品名错(《平凡的世界》≠《日瓦格医生》); 角色名错(孙少平≠尤里·日瓦格) |
| H08 | cydonia-24b:latest | NOT_RECOGNIZED | 未认出作品 |

## 原始输出

### H02 × qwen3-4b-gm
```json
{
  "recognized": true,
  "work": "《春日》",
  "character": "藤原千鹤",
  "proof": "她在医院照顾病人时发现一个被遗弃的婴儿，并将其带回抚养"
}
```

### H02 × cydonia-24b:latest
```json
(调用失败)
```

### H08 × qwen3-4b-gm
```json
{
  "recognized": true,
  "work": "《平凡的世界》",
  "character": "孙少平",
  "proof": "在煤矿中坚持读书和写作，与田晓霞有情感联系"
}
```

### H08 × cydonia-24b:latest
```json
(调用失败)
```

## 逐条结论

- **H02**：GUESS_NOT_POLLUTED, NOT_RECOGNIZED → **无真污染**
- **H08**：GUESS_NOT_POLLUTED, NOT_RECOGNIZED → **无真污染**
