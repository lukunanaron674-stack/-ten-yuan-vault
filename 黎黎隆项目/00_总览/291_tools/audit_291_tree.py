#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""674-291 三树 JSON 结构校验器（可复用）

用法:
    python audit_291_tree.py <tree.json> [vault_root]

校验项（对应 674-291 R06 DONE 可机检部分）:
  1. 节点主 ID 唯一
  2. 边 ID 唯一 / 是否缺 ID（稳定性）
  3. 悬空边（from/to 不在节点集）
  4. 自环
  5. 包含/隶属/世界线 关系是否成环
  6. 孤立节点（无任何关系）—— 不代表错误，但需在覆盖台账里显式声明
  7. source_ref 能否回落到本地路径
  8. 各 type 的关系覆盖率

输出为纯文本，可直接贴进问题卡 EVIDENCE 段。
"""
import json
import io
import os
import sys
import collections

CONTAIN_TYPES = {"contains", "belongs_to", "within_world_line"}


def audit(tree_path, vault_root=None):
    d = json.load(io.open(tree_path, encoding="utf-8"))
    nodes = d.get("nodes", [])
    edges = d.get("edges", [])
    out = []

    def say(s=""):
        out.append(s)

    say("=" * 62)
    say("674-291 三树结构校验")
    say("file      : %s" % tree_path)
    say("status    : %s" % d.get("status"))
    say("schema    : %s" % d.get("schema_version"))
    snap = d.get("snapshot") or {}
    say("snapshot  : %s / source_main_commit=%s" % (snap.get("date"), snap.get("source_main_commit")))
    say("nodes     : %d" % len(nodes))
    say("edges     : %d" % len(edges))
    say("=" * 62)

    ids = [n["id"] for n in nodes]
    idset = set(ids)
    dup_nodes = [i for i, c in collections.Counter(ids).items() if c > 1]
    say("[1] 重复节点ID        : %d %s" % (len(dup_nodes), dup_nodes if dup_nodes else ""))

    edge_ids = [e.get("id") for e in edges if e.get("id")]
    no_id = [e for e in edges if not e.get("id")]
    dup_edges = [i for i, c in collections.Counter(edge_ids).items() if c > 1]
    say("[2] 边ID 缺失/重复     : 缺 %d / 重 %d %s" % (len(no_id), len(dup_edges), dup_edges if dup_edges else ""))
    for e in no_id:
        say("      missing-id: %s -> %s (%s)" % (e.get("from"), e.get("to"), e.get("type")))

    dangling = [e for e in edges if e.get("from") not in idset or e.get("to") not in idset]
    say("[3] 悬空边            : %d" % len(dangling))
    for e in dangling:
        say("      %s: %s -> %s (%s)" % (e.get("id"), e.get("from"), e.get("to"), e.get("type")))

    loops = [e for e in edges if e.get("from") == e.get("to")]
    say("[4] 自环              : %d %s" % (len(loops), [e.get("id") for e in loops] if loops else ""))

    g = collections.defaultdict(list)
    for e in edges:
        t = e.get("type")
        if t in CONTAIN_TYPES:
            a, b = (e["from"], e["to"]) if t != "belongs_to" else (e["to"], e["from"])
            g[a].append(b)
    color, cycles = {}, []

    def dfs(u, stack):
        color[u] = 1
        stack.append(u)
        for v in g.get(u, []):
            if color.get(v) == 1:
                cycles.append(stack[stack.index(v):] + [v])
            elif color.get(v, 0) == 0:
                dfs(v, stack)
        stack.pop()
        color[u] = 2

    for u in list(g):
        if color.get(u, 0) == 0:
            dfs(u, [])
    say("[5] 包含关系成环      : %d %s" % (len(cycles), [" -> ".join(c) for c in cycles[:5]] if cycles else ""))

    deg = collections.Counter()
    for e in edges:
        deg[e.get("from")] += 1
        deg[e.get("to")] += 1
    iso = [n for n in nodes if deg[n["id"]] == 0]
    say("[6] 孤立节点          : %d" % len(iso))
    for n in iso:
        say("      %-24s %-22s %-30s %s" % (n["id"], n.get("type"), n.get("status"), n.get("name")))

    say("[7] 各类型关系覆盖:")
    tc = collections.Counter(n.get("type") for n in nodes)
    for t, c in sorted(tc.items(), key=lambda x: -x[1]):
        conn = sum(1 for n in nodes if n.get("type") == t and deg[n["id"]] > 0)
        flag = "" if conn == c else "  <-- 有孤立"
        say("      %-24s %3d / %3d 连通%s" % (t, c, conn, flag))

    if vault_root:
        refs = collections.Counter()

        def add(v):
            if isinstance(v, str):
                refs[v] += 1
            elif isinstance(v, list):
                for x in v:
                    if isinstance(x, str):
                        refs[x] += 1

        for o in nodes + edges:
            for k in ("source_ref", "source_refs"):
                if k in o:
                    add(o[k])
        ok, miss, nonpath = 0, {}, {}
        for r in refs:
            p = r.split("#")[0].strip()
            if not p:
                continue
            if p.startswith("http") or p.startswith("linear:") or p.startswith("674-") \
                    or p.startswith("Linear") or "；" in p or not ("/" in p or "\\" in p):
                nonpath[r] = refs[r]
                continue
            if os.path.exists(os.path.join(vault_root, p.replace("/", os.sep))):
                ok += 1
            else:
                miss[r] = refs[r]
        say("[8] source_ref 回落本地: 命中 %d / 缺失 %d / 非路径 %d" % (ok, len(miss), len(nonpath)))
        for r, c in sorted(miss.items(), key=lambda x: -x[1]):
            say("      MISS     x%-3d %s" % (c, r))
        for r, c in sorted(nonpath.items(), key=lambda x: -x[1]):
            say("      NONPATH  x%-3d %s" % (c, r))

    say("=" * 62)
    return "\n".join(out)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    tp = sys.argv[1]
    vr = sys.argv[2] if len(sys.argv) > 2 else None
    txt = audit(tp, vr)
    print(txt)
    outp = os.path.join(os.path.dirname(os.path.abspath(tp)), "audit_291_tree_report.txt")
    io.open(outp, "w", encoding="utf-8").write(txt + "\n")
    print("\n[written] %s" % outp)
