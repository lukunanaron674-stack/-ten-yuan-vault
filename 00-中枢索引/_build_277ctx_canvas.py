# -*- coding: utf-8 -*-
"""生成 277-CTX 专家代理系统问题树 canvas（JSON Canvas 1.0 规范）
布局：左主干 + 右主干 双列，证据列独立自左至右；
高度按文字实测量 + 段内两列顶部对齐。
"""
import json, os, math, re

COL_L, COL_R, COL_E = -40, 640, 1340
W, HW = 660, 1340
GAP, PAD = 40, 40

def per_line(w):
    return max(10, int((w - 44) / 17.5))

def need_h(text, w):
    per = per_line(w)
    rows = 0
    for line in text.split("\n"):
        rows += max(1, math.ceil(len(line) / per)) if line else 1
    return rows * 24 + PAD

# ---------- 内容 ----------
T = {}

T["goal"] = """# Z｜专家代理系统（Z-EXP-01）

把"专家"从人格设定文档，变成**可派工、有工具边界、有写权边界、有结构化回传**的代理单元。
每个专家对一段明确 XN 负责；NX 必须上报；不得自称 VERIFIED。

体量 UNSCORED ｜ 目标 8/10 ｜ 当前 3/10"""

T["position"] = """# 定位｜这棵树的哪一格

Z0 问题系统（674-277 正本）
└ Z1-D　Agent 主权与责任　[REQ / HIGH]
　 └ **Z2-D1　专家代理系统　← 你在这里**
　　　└ Z3-D1a~f　卡定义 / 路由 / 边界 /
　　　　隔离 / 回传 / 治理

交叉：**B** 定 XN 段 · **F** 定回传 · 支持 **E**

**不是第 8 个 Z1**——与 D 重复，
违反 XN-Z-RELATION-01。"""

T["progress"] = """# 现状｜有什么，缺什么

- AG-00~17 → 19 份文件 / 18 个编号
　→ 知识层有，**运行层 0**
- AGENT_LEVELS L1–L10 → 判级尺已有
- canvas-layout v1.7.0 → **唯一真跑通的专家雏形**
- WorkBuddy 专家包机制 → 打包 / 注册通道已在

**缺**：没有一张卡有输入契约 /
工具白名单 / 回传 schema / 预算。"""

T["nx"] = """# 当前唯一 NX

**NX-EXP-1｜"该有几个专家"没有判据。**

18 个编号 ≠ 18 个代理。专家的真实成本是
上下文 + 调度 + 冲突裁决；全拆会让
description 总量膨胀、路由互抢、结论互打。

缺的是拆分 / 合并判据：
· 何时必须独占上下文
　（长链 / 脏输出 / 只读隔离）
· 何时该合并
　（同输入、同判断、只差章节）
· 上限多少（按描述 token 与并发反推）

**这条不解决，18 张卡只是 18 份新文档。**"""

T["gaps"] = """# 其余 NX（记账，不现在解）

- **NX-2** description 召回率未实测
　写了 ≠ 会触发，误触发也要记
- **NX-3** 两个专家结论相反时裁决权归谁
- **NX-4** 跨会话记忆边界：隔夜记得什么
- **NX-5** 每个专家的 token / 轮次 / 工具预算

四条都不阻塞先做 3 个专家。"""

T["xn_github"] = """# XN｜前人做完了什么（可直取）

**DIRECT_TRANSFER**
· **Anthropic Subagents**：md + frontmatter
　name / description / tools / model /
　permissionMode / maxTurns
　description 是唯一路由键；嵌套默认 3 层；并发 ≥20
· **Agent Skills**（agentskills.io，2026-10 已移交
　Linux Foundation）
　三级渐进披露；name ≤64；description ≤1024；
　正文 ≤500 行；scripts / references / assets

**ADAPT_REQUIRED（只学机制，不引框架）**
· MetaGPT ~7 万★：角色 = SOP 岗位 + 产物交接
· LangGraph ~3–4 万★：状态图 + checkpoint + 人审
· CrewAI ~5–6 万★：role / goal / task 三段
· OpenAI Agents SDK ~2 万★：handoff 转移语义

**不接**：AutoGen（仓库已归档）

★ 2026-12-12 检索，多源口径不一 → UNVERIFIED_COUNT"""

T["xnow"] = """# XN｜我们已有的（不重新发明）

- **AG-00~17** 19 份文件 / **18 个编号**（AG-11 撞号：角色 + 键盘字母导航）→ 内容底稿，但只是知识层
- **AGENT_LEVELS L1–L10** 已冻结可判级；其"L7→L8
　六件套"（问题 schema / 模板 / spawn 规则 /
　回传协议 / 生命周期 / 预算）正是要补的东西
- **canvas-layout v1.7.0** → 有脚本有验收，真跑通
- **WorkBuddy 专家包机制** → agent / team 可打包注册
- **277 R1–R4** 已冻结局部 XN/NX/权力/汇总规则

**判断：理论不缺，缺"专家卡"这层皮。不引框架。**"""

T["schema"] = """# 要做的东西｜专家卡 schema v0.1（13 字段）

`name` · `description`（唯一路由键，必须写"做什么"+"何时用"）· `level`（L1–L10，按实有能力判，不按 prompt 长度）
`serves_z`（必须挂 Z1-B/C/D/E/F 之一）· `covers_xn`（负责哪段 XN）· `reports_nx`（什么必须上报而不是自己拍板）
`tools`（白名单，空 = 只读）· `write_right`（NONE / STAGING / CANON，默认 STAGING）· `canon_readonly`（默认 true）
`input_contract` · `output_contract`（五段：Z / XN / NX / EVIDENCE / PATH / BLOCKER）· `budget` · `stop_conditions` · `evidence_boundary`

**硬规则：`covers_xn` 写不出来 → 这个专家不该存在，先并回现有专家。**"""

T["route"] = """# 路线｜三批，不铺 18 个

**首批 3 个（选型已定）**
E1 **EXP-GH-XN**｜GitHub XN 侦察 → 服务 Z1-B
E2 **EXP-CANVAS**｜Canvas 排版 → 走 Z1-F
E3 **EXP-EVID**｜证据核验 → 怼"候选冒充 VERIFIED"

选型理由：输入输出确定、当天可验、失败有 STOP、
直接挂在现有 Z1 上。

**共同排除**：生图 / H3 / 小说——要动生产端，
与 298 暂停、173 审图权冲突。

R1 schema 冻结 + 3 张卡落盘（本次）
R2 各真跑 1 次真实任务，留回执
R3 回读 277，再决定是否扩编"""

T["path"] = """# PATH｜现实谁能执行（277 L6 状态链）

- WorkBuddy 会话内 Skill 加载 → **EXECUTABLE**
　（canvas skill 已实证产出）
- 子代理派发（只读 / 受限工具）→ **EXECUTABLE**
- Obsidian 人读专家卡 → **READABLE**
- 常驻专家团（定时唤醒 / 互发消息 / 自动升级）
　→ **NOT_EXIST**
　AGENT_LEVELS 原文：每小时调度 ≠ L8；
　本机无 spawn / 销毁协议
- 跨端（Codex / 4090 / H3）调同一张卡
　→ **FOUND，未验证**

**第一版只能是"会话内专家卡 + 显式触发"。**
说"专家团已常驻"就是虚报。"""

T["done"] = """# DONE / STOP

**DONE**
- schema 冻结，可机器校验
- 3 个专家各真跑 1 次，有回执文件
- 触发 / 误触发有记录
- covers_xn 与 reports_nx 写实
- 回执能回读成 277 状态字段
- 不新建平行树，不改 canon

**STOP**
- AG-00~17 全转代理并称"已运行"
- 把 GitHub 规范当"本机已安装"
- 专家直接写 canon
- 聊天散文冒充结构化回传
- 生图 / H3 / 小说未授权就跑"""

T["pitfalls"] = """# 坑位（会真咬人）

1. **description 是唯一路由键**；
　"何时用"写进正文 = 没写
2. 非内置 subagent 描述合计 >15k token
　会告警；18 个编号按 300 字/卡已接近上限
3. 嵌套默认 3 层；"总控→域→专家→子专家→工具"直接断
4. Canvas 节点 id 必须 16 位小写十六进制
5. CJK 字宽按 ×1.5 估，否则中文卡必挤字
6. **AG 库文档 ≠ 代理**；README 原话"不代表实际安装\""""

T["readme"] = """# 阅读顺序

目标 Z → 定位 → 现状 → 当前唯一 NX → 前人 XN → 我们已有 XN → schema → 路线 → PATH → DONE / STOP → 坑位
右列：BB1 GitHub 证据明细 · BB2 首批专家卡草案 · BB3 AG→专家映射 · BB4 边界与历史
只看 NX 就知道卡在哪；只看 PATH 就知道现在能不能真跑。"""

T["bb1"] = """# BB1｜GitHub 证据明细

**Claude Code Subagents**（官方文档）
· md + YAML frontmatter
· name / description / tools / disallowedTools /
　model / permissionMode / maxTurns
· description 决定委派；组合超 15,000 token 启动告警
· MAX_SUBAGENT_SPAWN_DEPTH 默认 3
· MAX_CONCURRENT_SUBAGENTS 默认 ≥20
· 三种用法：保留上下文 / 限工具强制约束 / 路由便宜模型

**Agent Skills 开放标准**（agentskills.io）
· 2025-12 发布；2026-10 移交 Linux Foundation
　Agentic AI Foundation；70+ 平台采纳
· name ≤64、小写+连字符、须与目录同名
· description ≤1024，必须写"何时用"
· 正文建议 ≤500 行 / 5k token
· 三级：元数据 ~100 token 常驻 → 正文命中才读 → 资源按需
· 脚本可执行但源码不进上下文，只有输出计 token

**框架对照（只作判据参考）**
· MetaGPT：角色 = SOP 岗位，靠产物交接不靠对话串
· LangGraph：状态图 + checkpoint + 时间旅行回放
· CrewAI：role / goal / task，任务必须有交付物
· AutoGen：对话式，仓库归档 → 不选"""

T["bb2"] = """# BB2｜首批 3 张专家卡（草案）

**E1 EXP-GH-XN｜GitHub XN 侦察**
入：一句 Z + 需要什么能力
出：候选方案表（仓库 / 许可 / 最后提交 /
　可迁移判定 / 不能证明什么）
工具：WebSearch / WebFetch / GitHub 连接器（只读）
STOP：只找到二手聚合站、star 数互相矛盾 → 标 UNVERIFIED
等级：L5（专项工具代理）

**E2 EXP-CANVAS｜Canvas 排版**
入：内容清单（节点 / 边 / 颜色语义）
出：合规 canvas + 结构验收报告
　（id / 色 / 重叠 / 边端点 / 原内容保全）
工具：Read / Write / Bash(python)
STOP：跨中心边、无顶层分组、原文件已被本地改动
　→ FAIL CLOSED
等级：L6（能判 ACCEPT / RETRY）

**E3 EXP-EVID｜证据核验**
入：一条主张 + 声称的证据
出：能证 / 不能证 / 缺哪一项（含 SHA、来源、时间）
工具：Read / Grep / Bash(hash)
STOP：拿不到原始字节 → 只报"未独立核验"
等级：L5"""

T["bb3"] = """# BB3｜18 个编号怎么收（已定稿 2026-12-12）

口径：19 文件 / 18 编号。`AG-11_键盘字母导航.md` =
navigation-index，归 AG-11，**不占岗位号**。
收敛后代理单元 **14 个**（18 − 4）。

**保留独立 8**
AG-00 导演（编排，可能 L7）· AG-05 生图
AG-06 风格审核 · AG-07 H3 渲染 · AG-08 视频审核
AG-09 主题 · AG-10 世界观 · AG-11 角色

**合并 3 个单元（覆盖 7 个编号）**
AG-01 剧本 + AG-12 短剧 → 叙事
AG-02 十元 + AG-13 十元链 + AG-14 动态链 → 十元
AG-03 分镜 + AG-04 素材 → 视听
只改登记归属，**不删文件、不改文件名**。

**待定 3**
AG-15 十元整理师（自述是最后阅读编排层，更像 L7）
AG-16 材料采集 / AG-17 材料解构（是否并成材料域未决）

**判据**
独占 = 长链探索 / 输出脏（日志、搜索结果）/ 只读隔离
合并 = 同输入包 + 同判断 + 只差输出章节
上限 = 描述合计 ≤15k token；按 300 字约 40 张

正本：`Agent系统/01_Agent库/00_AG岗位总表_20261212.md`"""

T["bb4"] = """# BB4｜边界与历史

**归属沿革**
· 2026-10-07 277 曾并入 276（Duplicate）
· 2026-12-06 恢复独立；12-07 问题系统正本迁入 277
· 277 管标准与状态；276 管认领 / 资源 / 派工 / 验收
· 294 管编号。本文件是 277 下的 Z2，不接管派工

**写权**
· canon（黎黎隆问题系统.canvas / 问题总纲）只读
· 新增一律 STAGING，USER 拍板后才进正本
· 专家不得自行把候选 XN 升 VERIFIED

**为什么现在能做**
· 277 R1–R4 已冻结局部 XN/NX/权力/汇总规则
· canvas 排版专家已有真跑通内核
· 缺的只是"专家卡"这层皮

**不做什么**
· 不引入 LangGraph / CrewAI 依赖
· 不建第二套问题树
· 不宣称任何专家已常驻"""

# ---------- 分段布局 ----------
H = {k: need_h(v, HW if k in ("goal", "schema", "readme") else W) for k, v in T.items()}

nodes = []
y = -700

# A goal（宽卡）
h = H["goal"]; nodes.append(("goal", COL_L, y, HW, h, "1", T["goal"])); y += h + GAP
# B position / progress
hb = max(H["position"], H["progress"])
nodes.append(("position", COL_L, y, W, H["position"], "6", T["position"]))
nodes.append(("progress", COL_R, y, W, H["progress"], "4", T["progress"]))
y += hb + GAP
# C nx / gaps
hc = max(H["nx"], H["gaps"])
nodes.append(("nx", COL_L, y, W, H["nx"], "2", T["nx"]))
nodes.append(("gaps", COL_R, y, W, H["gaps"], "2", T["gaps"]))
y += hc + GAP
# D xn_github / xnow
hd = max(H["xn_github"], H["xnow"])
nodes.append(("xn_github", COL_L, y, W, H["xn_github"], "5", T["xn_github"]))
nodes.append(("xnow", COL_R, y, W, H["xnow"], "4", T["xnow"]))
y += hd + GAP
# E schema（宽卡）
h = H["schema"]; nodes.append(("schema", COL_L, y, HW, h, "3", T["schema"])); y += h + GAP
# F route / path
hf = max(H["route"], H["path"])
nodes.append(("route", COL_L, y, W, H["route"], "3", T["route"]))
nodes.append(("path", COL_R, y, W, H["path"], "6", T["path"]))
y += hf + GAP
# G done / pitfalls
hg = max(H["done"], H["pitfalls"])
nodes.append(("done", COL_L, y, W, H["done"], "4", T["done"]))
nodes.append(("pitfalls", COL_R, y, W, H["pitfalls"], "1", T["pitfalls"]))
y += hg + GAP
# H readme（宽卡）
h = H["readme"]; nodes.append(("readme", COL_L, y, HW, h, "6", T["readme"]))

# 证据列独立流
ey = -700
for k, c in (("bb1", "5"), ("bb2", "3"), ("bb3", "5"), ("bb4", "6")):
    h = need_h(T[k], W)
    nodes.append((k, COL_E, ey, W, h, c, T[k]))
    ey += h + GAP

# ---------- 组装 + id 规范化 ----------
name2hex = {}
out_nodes = []
for i, (nm, x, yy, w, hh, c, txt) in enumerate(nodes, start=1):
    nid = "%016x" % i
    name2hex[nm] = nid
    out_nodes.append({"id": nid, "type": "text", "x": x, "y": yy,
                      "width": w, "height": hh, "color": c, "text": txt})

E = [("goal", "position", "bottom", "top", None),
     ("goal", "progress", "bottom", "top", None),
     ("position", "nx", "bottom", "top", None),
     ("progress", "gaps", "bottom", "top", None),
     ("nx", "gaps", "right", "left", None),
     ("nx", "xn_github", "bottom", "top", None),
     ("gaps", "xnow", "bottom", "top", None),
     ("xn_github", "schema", "bottom", "top", None),
     ("xnow", "schema", "bottom", "top", None),
     ("schema", "route", "bottom", "top", None),
     ("schema", "path", "bottom", "top", None),
     ("route", "path", "right", "left", None),
     ("route", "done", "bottom", "top", None),
     ("path", "pitfalls", "bottom", "top", None),
     ("done", "readme", "bottom", "top", None),
     ("pitfalls", "readme", "bottom", "top", None),
     ("xn_github", "bb1", "right", "left", "证据明细"),
     ("schema", "bb2", "right", "left", "卡草案"),
     ("schema", "bb3", "right", "left", "AG→专家"),
     ("readme", "bb4", "right", "left", "边界")]

out_edges = []
for i, (a, b, fs, ts, lb) in enumerate(E, start=1):
    d = {"id": "%016x" % (4096 + i), "fromNode": name2hex[a],
         "fromSide": fs, "toNode": name2hex[b], "toSide": ts}
    if lb:
        d["label"] = lb
    out_edges.append(d)

canvas = {"nodes": out_nodes, "edges": out_edges,
          "metadata": {"version": "1.0-1.0", "frontmatter": {}}}

# ---------- 校验 ----------
errs = []
hex16 = re.compile(r"^[0-9a-f]{16}$")
ids = [x["id"] for x in out_nodes]
if len(ids) != len(set(ids)):
    errs.append("duplicate node id")
eids = [x["id"] for x in out_edges]
if len(eids) != len(set(eids)):
    errs.append("duplicate edge id")
for x in out_nodes:
    if not hex16.match(x["id"]):
        errs.append("bad id " + x["id"])
    if x["color"] not in {"1", "2", "3", "4", "5", "6"}:
        errs.append("bad color " + str(x["color"]))
for ed in out_edges:
    if ed["fromNode"] not in ids or ed["toNode"] not in ids:
        errs.append("dangling edge " + ed["id"])
    if ed["fromNode"] == ed["toNode"]:
        errs.append("self loop " + ed["id"])

def ov(a, b):
    return not (a["x"] + a["width"] <= b["x"] or b["x"] + b["width"] <= a["x"]
                or a["y"] + a["height"] <= b["y"] or b["y"] + b["height"] <= a["y"])

for i in range(len(out_nodes)):
    for j in range(i + 1, len(out_nodes)):
        if ov(out_nodes[i], out_nodes[j]):
            errs.append("overlap %s/%s" % (out_nodes[i]["id"], out_nodes[j]["id"]))

T2 = {name2hex[k]: (per_line(v2 and 0 or 0) if False else None) for k, v2 in ()}
# 孤立检测
linked = set()
for ed in out_edges:
    linked.add(ed["fromNode"]); linked.add(ed["toNode"])
for x in out_nodes:
    if x["id"] not in linked:
        errs.append("unconnected node " + x["id"])

if errs:
    print("ERR")
    for x in errs:
        print(" ", x)
    raise SystemExit(1)

path = "C:/work/ten-yuan-vault/00-中枢索引/277-CTX_专家代理系统_问题树_20261212.canvas"
with open(path, "w", encoding="utf-8") as f:
    json.dump(canvas, f, ensure_ascii=False, indent=2)

xs = [x["x"] for x in out_nodes] + [x["x"] + x["width"] for x in out_nodes]
ys = [x["y"] for x in out_nodes] + [x["y"] + x["height"] for x in out_nodes]
print("OK nodes=%d edges=%d bounds=(%d,%d)-(%d,%d)" %
      (len(out_nodes), len(out_edges), min(xs), min(ys), max(xs), max(ys)))
for k in ("goal", "position", "nx", "xn_github", "schema", "route", "path", "done", "bb1", "bb2", "bb3", "bb4"):
    print("  %-10s h=%d" % (k, H[k] if k in H else need_h(T[k], W)))
print("written:", path, os.path.getsize(path), "bytes")
