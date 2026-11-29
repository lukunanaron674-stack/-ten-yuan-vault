---
type: problem-resolution
status: RESOLVED
version: v3.0
updated: 2026-11-28
linear: null
---

# R｜hermes-acp「MCP error -32000: Connection closed」

## 1. 问题树定位

- 一级：`F｜生产与工程`
- 二级：`F1 Reliability` / `F2 Durability` → `F-RECOVERY`
- Failure Taxonomy：**环境错误 / 工具启动错误**，不是模型错误、状态错误或资产错误。
- 结论：这是工程外壳的启动路径问题，不进 A/C/D/E 主干。

## 2. 现象

WorkBuddy 连接器面板中 `hermes-acp` 开关为开、红点，报错：

`MCP error -32000: Connection closed`

`linear` 同面板正常（60/60 工具已启用），排除全局 MCP 故障。

## 3. 证据链

1. `daemon.log` 2026-11-26 10:43:36Z / 10:44:28Z / 10:47:00Z 反复记录：
   - `stdio-probe-failed id=custom-mcp:hermes-acp command=hermes-acp`
   - `pidSpawned: null`
   - `errorCode: -32000`
   - 子进程 stderr：`'hermes-acp' 不是内部或外部命令，也不是可运行的程序`
2. `~/.workbuddy/mcp.json` 中 `hermes-acp.command = "hermes-acp"`（裸命令）。
3. 手动验证：
   - 绝对路径 `C:\Users\19308\.workbuddy\binaries\python\envs\default\Scripts\hermes-acp.exe --check` → `Hermes ACP check OK`
   - 同路径带配置 env 启动后 3 秒仍存活，stderr 正常输出 `ACP client connected`
4. 同期另一会话把 `~/.hermes/config.yaml` 从 DeepSeek 切到本地 Ollama `127.0.0.1:11435`，但端口与模型 `huihui_ai/Qwen3.8-abliterated:27b-q4_K_M` 均实测存在，**不是本次报错根因**。

## 4. 根因

GUI daemon 进程的环境 PATH 里没有 WorkBuddy 托管 Python 的 `Scripts` 目录，裸命令 `hermes-acp` 无法解析，stdio 子进程从未拉起，因此握手前连接关闭。

外部已有答案一致：桌面客户端启动 MCP 子进程时 PATH 与终端不同，Windows 下应写绝对路径或 `cmd /c` 包装（Amazon Devices Builder Tools 故障排除、MCP 官方调试指南综述）。本次采用绝对路径，最小改动。

## 5. 已执行修复

- 备份：`C:\Users\19308\.workbuddy\mcp.json.bak-20261126-185851`
- 修改：`mcpServers.hermes-acp.command` 改为
  `C:\Users\19308\.workbuddy\binaries\python\envs\default\Scripts\hermes-acp.exe`
- `env.HERMES_HOME` 与其他 server（linear / libtv）未动。
- 验证：用配置文件中的 env 手动拉起绝对路径进程，3 秒存活，stderr 无崩溃。

## 6. 剩余动作 / 验收条件

- 运行中的 WorkBuddy 需重新读取配置：在连接器面板对 `hermes-acp` 点「重连」，或重启 WorkBuddy。
- 验收：红点消失、工具数从「工具」变为具体数量、再次发起会话不再出现 -32000。
- 若重连后仍失败：回看 `daemon.log` 的 `stdio-child-stderr`；下一候选是 `cmd /c` 包装或 daemon 配置缓存未刷新。

## 7. 归档状态

- Canvas：`AI问题解决Canvas/F_工业与生产_L2.canvas` 已挂 F2 → 本文件。
- Linear：未建新工单（本地配置修复，未到需要跨端工单的程度）。
- 状态：`RESOLVED_PENDING_UI_RECONNECT`，用户确认红点消失后改 `RESOLVED`。

---

## 8. v2.0 根因纠正（2026-11-27）｜v1.0 只修了表层

**v1.0 结论不完整。** 绝对路径只解决了「进程起不来」，没解决「协议对不上」。2026-11-27 实测确认真根因是 **协议类型错配：ACP ≠ MCP**，问题从 F2 Durability / 环境错误 细化到 F-STATE / 接口契约错误。

### 8.1 新证据（实测）

1. 用 `hermes-acp.exe` 直接 stdio 握手：
   - `initialize` 需要 `protocolVersion` 为**整数 1**（ACP），MCP 的日期串 `"2024-11-05"` 报 `-32602 Invalid params`。
   - `tools/list` 返回 `-32601 Method not found`——ACP 协议根本没有该方法。
   - `session/new` / `session/prompt` 才是 ACP 的核心方法，实测返回 `sessionId`。
2. `session/prompt` 真实对话跑通：`hermes-agent 0.19.0` + `custom:qwen27b-64k`（= 贼子64k 本体），13k tokens / 57.7s，返回 `end_turn`。Hermes 本体完全健康。
3. WorkBuddy `mcp.json` 的 `mcpServers` 仅支持 `http` / `stdio` 两种 **MCP** 传输；会话里 `mcp__hermes-acp` 工具列表始终为空，证实握手从未成功。
4. 结论：把 ACP server 直接塞进 `mcpServers`，无论重连多少次都不可能暴露工具。

### 8.2 外部答案（GitHub，2026-11-27）

同一问题的成熟解法是**加一层 ACP↔宿主协议桥**，不是改 ACP server 本身：

| 仓库 | 做法 |
|---|---|
| `formulahendry/vscode-acp` (416★) | VS Code 侧做 ACP client，驱动 Claude/Codex/Hermes 等 agent |
| `VoixKz/hermes-acp-sdk` | Python `HermesClient` over ACP，typed events，自带工具以 MCP 注入 |
| `Occa-Labs/adapter-hermes` | 把 `hermes acp` 子进程经 stdio 包成 runtime adapter |
| `lsaether/acp-tui` | 终端 ACP client，配合 hermes-bridge |

共同模式：ACP 是 agent 侧协议，宿主侧永远需要一个 client/adapter 翻译。

### 8.3 已执行修复 v2.0

- 自写零依赖桥：`C:/work/hermes-mcp-bridge/hermes_mcp_bridge.py`
  - 对上（WorkBuddy）讲 stdio MCP：`initialize` / `tools/list` / `tools/call`。
  - 对下（Hermes）用 `acp.stdio.spawn_agent_process` 驱动 `hermes-acp.exe`（protocolVersion=1）。
  - 暴露 3 工具：`hermes_chat(prompt, session_id?, cwd?)` / `hermes_new_session(cwd?)` / `hermes_status()`。
  - 架构坑：Windows Proactor 无法对 `sys.stdout` 做 `connect_write_pipe`（WinError 6），改为**主线程同步读写 stdio + 后台 asyncio 线程跑 ACP**。
  - `spawn_agent_process` 是 async context manager，必须 `__aenter__` 保持全生命周期，不能每次 `await`。
- `mcp.json` 的 `hermes-acp` 由「直接指向 exe」改为「指向 venv python + 桥脚本」，新增 `HERMES_ACP_EXE` 环境变量。
- 备份：`mcp.json.bak-20261127-hermes-bridge`；本卡 `.bak-20261127`。

### 8.4 v2.0 验收（本地端到端实测）

| 检查 | 结果 |
|---|---|
| MCP initialize | ✅ protocolVersion 2024-11-05 / serverInfo hermes-mcp-bridge 1.0.0 |
| tools/list | ✅ 3 工具（hermes_chat / hermes_new_session / hermes_status） |
| hermes_status | ✅ hermes-agent 0.19.0 / protocol 1 / ready |
| hermes_chat 真实对话 | ✅ 返回 `BRIDGE-OK`，15.1s，13,300 tokens，session 可续 |
| 会话续接 | ✅ session_id 返回并可复用（default_session） |

### 8.5 剩余动作

- ~~需重启 WorkBuddy（或连接器面板点 `hermes-acp` 重连）才会重读 `mcp.json`、加载桥脚本。~~ ✅ 已完成。
- 验收：会话里 `mcp__hermes-acp__hermes_chat` 等 3 个工具出现；调用返回 hermes-agent 0.19.0 status。 ✅ 已完成。
- 注意：桥进程会按需懒启动 Hermes（首个工具调用才 spawn），首调用含冷启动约 15s。
- 状态：`RESOLVED`。

---

## 9. v2.1 终验收口（2026-11-28）

用户回报「mcp 接上了」。在**新会话内**实测确认，不是本地 probe 自证：

| 检查 | 结果 |
|---|---|
| `mcp__hermes-acp__hermes_status` 从会话内调用 | ✅ bridge 1.0.0 / agent 0.19.0 / protocol 1 / `ready: true` |
| 工具暴露 | ✅ `hermes_chat` / `hermes_new_session` / `hermes_status` 三个均已出现在会话工具列表 |
| Canvas 排版 skill 复核 | ✅ 16 节点 / 15 边 / `cardOverlaps: []` / `crossCenterEdges: []`，径向图不强行几何重排 |

**根因最终版**：不是 PATH（v1.0），也不是模型/端口。是 **ACP agent 被当成 MCP server 配置**，协议层天生不通。修复方式 = 加一层 stdio MCP↔ACP 桥。这是本次唯一有长期价值的结论，已同步工作区长期记忆。

**边界**（别踩）：桥的方向是 WorkBuddy 使唤 Hermes（可调用其浏览器/libtv/终端工具），不是 Hermes 接管 WorkBuddy 主对话。后者需要 WorkBuddy 原生 ACP 宿主支持，当前没有。

**状态**：`RESOLVED`，本卡关闭。

---

## 10. v3.0 追问｜「27b 能进模型下拉，Hermes 应该也能」（2026-11-28）

### 10.1 问题树定位（延伸节点）

F 生产与工程 → F2 接口契约 → **模型槽 vs 工具槽的层级混淆**。用户看到模型下拉里"配置自定义模型"已能加 `zei-64k`（本地 Ollama），推断 Hermes 也能同法加入。结论：**能，但不是同一层**——27b 是模型（HTTP `/v1/chat/completions`），Hermes 是 agent（ACP stdio），中间缺一层协议翻译。

### 10.2 外部答案（GitHub + WorkBuddy 文档）

- WorkBuddy `models.json` 的 `url` 字段只认 OpenAI-compatible `/v1/chat/completions`；`useCustomProtocol` 在缓存里全为 `false`，无 ACP 选项。官方文档只列 Expert/Skill/Connector/资料库，无 ACP 宿主开关。
- GitHub 搜 "OpenAI compatible to ACP adapter" 无现成仓库（0 results）。前人只在 ACP↔MCP 层有方案（vscode-acp / adapter-hermes），模型槽层没有——本桥是自写首例。

### 10.3 已执行 v3.0

- 新增 `C:/work/hermes-mcp-bridge/hermes_http_bridge.py`：对上 OpenAI-compatible HTTP（`/v1/chat/completions` + `/v1/models` + `/health`，支持 stream SSE），对下复用 `hermes_mcp_bridge.py` 的 `Bridge`/`ACPLoop` 驱动 Hermes ACP。
- 端口 **11500**（11435 是 Ollama，11436 被 Windows 保留报 WinError 10013，扫端口后定 11500）。
- `models.json` 新增 `hermes-64k` 条目，`supportsToolCall: false`（关键：模型槽只传 token，Hermes 的工具在它自己进程里跑）。备份 `models.json.bak-20261128-hermes-model`。
- 启动器 `start_http_bridge.cmd`（HTTP 桥是独立进程，WorkBuddy 不拉起，须手动或自启）。

### 10.4 v3.0 验收

| 检查 | 结果 |
|---|---|
| `/health` | ✅ 200 bridge 1.0.0 / model hermes-64k |
| `/v1/models` | ✅ 返回 hermes-64k |
| `/v1/chat/completions` 真实对话 | ✅ 返回 `HTTP-BRIDGE-OK`，82.3s（冷启 13k tokens），session 可续 |
| models.json 注册 | ✅ 6 条（新增 hermes-64k），JSON 校验通过 |
| Canvas 排版 skill | ✅ `--audit-only` 16 节点/15 边/零重叠，径向图不几何重排 |

### 10.5 权衡（必须让用户拍板）

**选中 Hermes 模型 ≠ 能力升级，是换场地：**

| 场地 | 大脑 | 工具 |
|---|---|---|
| 贼子 64K + WorkBuddy tools | 同一个 qwen27b-64k | WorkBuddy 全套（文件/MCP/新接的 hermes_chat） |
| Hermes 64K 模型槽 | 同一个 qwen27b-64k | Hermes 自己的（浏览器/libtv/终端），WorkBuddy 侧全废 |

即：脑子是同一个，选 Hermes 槽等于**用 WorkBuddy 的工具能力换 Hermes 的自主工具循环**。用户拍板前不删任何条目，两条路并列保留。

**状态**：v3.0 实现完成，`WAIT_USER_DECISION`（是否将 Hermes 设为默认；HTTP 桥是否设开机自启）。R 卡主体仍 `RESOLVED`。
