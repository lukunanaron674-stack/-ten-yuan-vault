#!/usr/bin/env python3
"""674-27: read-only pinned Git inventory and conservative duplicate reference audit."""
import argparse, collections, json, os, pathlib, re, subprocess, tempfile, urllib.parse

DERIVED = {
    "07-Codex大脑库/skills/vision-scale/GitHub仓库交互目录.html",
    "07-Codex大脑库/skills/vision-scale/GitHub视野索引.json",
    "07-Codex大脑库/skills/vision-scale/GitHub视野文字树.md",
    "00-中枢索引/GitHub全仓目录视野索引_v0.2.md",
}
def git(*args):
    return subprocess.check_output(["git", *args])
def tree(ref):
    out = []
    for line in git("ls-tree", "-rlz", ref).split(b"\0"):
        if not line:
            continue
        head, raw = line.split(b"\t", 1)
        mode, typ, sha, size = head.decode("ascii").split()
        if typ != "blob":
            raise ValueError("unsupported tracked entry: " + typ)
        path = raw.decode("utf-8", "strict")
        out.append((path, sha, int(size), mode))
    if len({x[0] for x in out}) != len(out):
        raise ValueError("duplicate paths")
    return out
def aliases(path):
    name = path.rsplit("/", 1)[-1]
    s = {path, name, urllib.parse.quote(path, safe="/"), urllib.parse.quote(name)}
    if name.lower().endswith((".md", ".canvas")):
        for p in (path, name):
            if len(p.rsplit("/",1)[-1].rsplit(".",1)[0]) >= 3:
                s.add(p.rsplit(".",1)[0])
    return {a.casefold() for a in s if a}
def groups(rows):
    d = collections.defaultdict(list)
    for p, sha, size, mode in rows:
        d[sha].append((p,size,mode))
    return {sha: sorted(a) for sha,a in d.items() if len(a)>1}
def pattern_index(dups):
    aliases_to_paths = collections.defaultdict(set)
    for g in dups.values():
        for p,_,_ in g:
            for a in aliases(p):
                aliases_to_paths[a].add(p)
    patt = re.compile("|".join(re.escape(x) for x in sorted(aliases_to_paths,key=lambda x:(-len(x),x)))) if aliases_to_paths else None
    return aliases_to_paths,patt
def candidates(text, alias_map, patt):
    # Conservative possible inbound mention, not proof of a resolved Obsidian link.
    # Longest-first matching is conservative, and basename aliases preserve same-name ambiguity; overlapping mentions may be missed.
    if not patt: return set()
    result=set()
    for m in patt.finditer(text.casefold()):
        result.update(alias_map[m.group()])
        leaf=m.group().rsplit("/",1)[-1]
        result.update(alias_map.get(leaf,()))
    return result
def canvas_refs(text):
    obj=json.loads(text)
    if not isinstance(obj,dict) or not isinstance(obj.get("nodes"),list):
        raise ValueError("invalid canvas nodes")
    return [(n["file"],str(n.get("id",""))) for n in obj["nodes"] if isinstance(n,dict) and n.get("type")=="file" and isinstance(n.get("file"),str)]
def audit(ref):
    commit=git("rev-parse",ref+"^{commit}").decode().strip()
    rows=tree(commit); dup=groups(rows); amap,patt=pattern_index(dup)
    targets={p for g in dup.values() for p,_,_ in g}
    paths_by_sha=collections.defaultdict(list)
    for p,sha,size,mode in rows: paths_by_sha[sha].append(p)
    mentions=collections.defaultdict(set); direct=collections.defaultdict(list)
    skipped=[]; errors=[]; read=0; text_count=0; excluded=0; binary=0
    # Read each distinct blob once. One request at a time avoids pipe deadlock.
    proc=subprocess.Popen(["git","cat-file","--batch"],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
    try:
        for sha,sources in paths_by_sha.items():
            usable=[p for p in sources if p not in DERIVED]
            excluded+=len(sources)-len(usable)
            if not usable: continue
            proc.stdin.write((sha+"\n").encode());proc.stdin.flush()
            h=proc.stdout.readline().decode("ascii").split()
            if len(h)!=3 or h[0]!=sha or h[1]!="blob": raise RuntimeError("blob read failed "+sha)
            n=int(h[2]); raw=proc.stdout.read(n)
            if len(raw)!=n or proc.stdout.read(1)!=b"\n": raise RuntimeError("short blob "+sha)
            read+=1
            try:
                if b"\0" in raw: raise UnicodeError("NUL")
                body=raw.decode("utf-8-sig","strict")
            except UnicodeError:
                binary+=len(usable);skipped.extend(usable);continue
            text_count+=len(usable)
            hits=candidates(body,amap,patt)
            for dst in hits:
                for src in usable:
                    if src!=dst: mentions[dst].add(src)
            for src in usable:
                if not src.endswith(".canvas"): continue
                try:
                    for dst,node in canvas_refs(body):
                        if dst in targets and src!=dst: direct[dst].append({"source":src,"node_id":node})
                except (ValueError,TypeError) as e: errors.append({"path":src,"reason":"canvas parse/shape"})
    finally:
        proc.stdin.close();proc.stdout.close();proc.wait()
    if proc.returncode!=0: raise RuntimeError("git cat-file failed")
    out=[]
    for sha,items in sorted(dup.items()):
        members=[]
        for p,size,mode in items:
            state="EXACT_CANVAS_REFERENCE" if direct[p] else "POSSIBLE_TEXT_MENTION" if mentions[p] else "NO_STATIC_HIT_NOT_SAFE"
            members.append({"path":p,"bytes":size,"mode":mode,"status":state,"canvas_refs":direct[p],"possible_source_count":len(mentions[p]),"possible_sources":sorted(mentions[p])[:30],"delete_allowed":False})
        out.append({"blob":sha,"members":members})
    assert text_count+binary+excluded==len(rows)
    return {"schema":"674-27-duplicate-audit/v1","commit":commit,"tree":git("rev-parse",commit+"^{tree}").decode().strip(),"tracked_files":len(rows),"unique_blobs_read":read,"text_paths":text_count,"non_utf8_or_binary_paths":binary,"derived_excluded":excluded,"parse_errors":errors,"unreadable_examples":skipped[:30],"groups":out,"summary":dict(collections.Counter(m["status"] for g in out for m in g["members"])),"coverage":"Pinned tracked Git blobs only; exact Canvas file path + conservative static UTF8 alias mentions. Non-UTF8/binary, dynamic links, local untracked paths, and actual Obsidian resolution remain unknown. No automatic deletion."}
def selftest():
    rs=[("a/alpha.md","1",4,"100644"),("b/alpha.md","1",4,"100644"),("a/图.png","2",3,"100644"),("b/图.png","2",3,"100644"),("unique.md","3",2,"100644")]
    g=groups(rs); assert len(g)==2
    a,p=pattern_index(g)
    assert candidates("[[alpha]]",a,p)=={"a/alpha.md","b/alpha.md"}
    assert {"a/图.png","b/图.png"}<=candidates("图.png",a,p)
    assert candidates("different",a,p)==set()
    assert canvas_refs('{"nodes":[{"type":"file","id":"n1","file":"a/alpha.md"}]}')==[("a/alpha.md","n1")]
    assert "b/alpha.md" in a["alpha.md"]
    try: canvas_refs('{"nodes":{}}')
    except ValueError: pass
    else: raise AssertionError("bad canvas")
    print("selftest 7/7 PASS")

def write_output(dest, data):
    dest=pathlib.Path(dest).resolve()
    root=pathlib.Path(git("rev-parse","--show-toplevel").decode().strip()).resolve()
    if dest==root or root in dest.parents: raise ValueError("output must be outside worktree")
    dest.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile(mode="w",encoding="utf-8",dir=dest.parent,delete=False) as f:
        f.write(data);tmp=f.name
    os.replace(tmp,dest)

def project_report(report,html_out,index_out=None):
    """One source, pinned inventory + full per-member evidence. No worktree writes."""
    commit=report["commit"]
    path="07-Codex大脑库/skills/vision-scale/GitHub仓库交互目录.html"
    template=git("show",commit+":"+path).decode("utf-8")
    start='<script id="data" type="application/json">'
    left,tail=template.split(start,1)
    old,after=tail.split("</script>",1)
    data=json.loads(old)
    files=tree(commit)
    dirs=set()
    for p,_,_,_ in files:
        parts=p.split("/")
        for i in range(1,len(parts)): dirs.add("/".join(parts[:i]))
    allpaths=sorted(dirs|{p for p,_,_,_ in files},key=lambda p:(p.count("/"),p))
    oldpaths=[""]
    for i,(parent,name,*_) in enumerate(data["rows"]):
        if i: oldpaths.append((oldpaths[parent]+"/" if oldpaths[parent] else "")+name)
    oldset=set(oldpaths[1:]);newset=set(allpaths)
    lookup={p:(sha,size) for p,sha,size,_ in files}
    ids={"":0}; rows=[[-1,"","tree",0,0,0]]
    dup=groups(files); groupmap={g["blob"]:g for g in report["groups"]}
    if set(dup)!=set(groupmap): raise ValueError("audit group set drift")
    dup_paths={p for g in dup.values() for p,_,_ in g}
    for p in allpaths:
        parent,name=p.rsplit("/",1) if "/" in p else ("",p)
        isdir=p in dirs
        ids[p]=len(rows)
        rows.append([ids[parent],name,"tree" if isdir else "blob",0 if isdir else 1,0 if isdir else lookup[p][1],int(p in dup_paths)])
    for i in range(len(rows)-1,0,-1):
        r=rows[i];par=rows[r[0]];par[3]+=r[3];par[4]+=r[4]
    ordered=sorted(dup.items(),key=lambda z:(-(len(z[1])-1)*z[1][0][1],z[0]))
    dups=[];audits=[];stats=collections.Counter()
    for sha,g in ordered:
        members={m["path"]:m for m in groupmap[sha]["members"]}
        if set(members)!={p for p,_,_ in g}: raise ValueError("audit member drift")
        dups.append([ids[p] for p,_,_ in g])
        states={m["status"] for m in members.values()}
        status="EXACT" if "EXACT_CANVAS_REFERENCE" in states else "POSSIBLE" if "POSSIBLE_TEXT_MENTION" in states else "NO_HIT"
        stats[status]+=1
        audits.append({"sha":sha,"status":status,"members":members,"refs":[],"scope":"已扫描固定快照；全部禁止自动删除"})
    counts={"entries":len(allpaths),"directories":len(dirs),"files":len(files),"submodules":0,"max_depth":max((p.count("/")+1 for p in allpaths),default=0)}
    data.update(ref=commit,rows=rows,counts=counts,dup=dups,added=len(newset-oldset),removed=len(oldset-newset),dupStats={"groups":len(dups),"paths":len(dup_paths),"extra":len(dup_paths)-len(dups),"logicalBytes":sum((len(g)-1)*g[0][1] for g in dup.values())})
    data["audit"]={"source_ref":commit,"counts":dict(stats),"groups":audits,"coverage":report["coverage"]+" 文本路径 "+str(report["text_paths"])+"；非UTF8/二进制 "+str(report["non_utf8_or_binary_paths"])+"；派生排除 "+str(report["derived_excluded"])+"；解析错误 "+str(len(report["parse_errors"])),"path_summary":report["summary"],"report_url":"https://github.com/"+data["repo"]+"/commit/"+commit}
    assert rows[0][3]==len(files)
    assert len(rows)==len(allpaths)+1 and sum(stats.values())==len(dups)
    assert sum(report["summary"].values())==len(dup_paths)
    write_output(html_out,left+start+json.dumps(data,ensure_ascii=False,separators=(",",":")).replace("<","\\u003c")+"</script>"+after)
    if index_out:
        index={"schema":"github-vision/v1","repository":data["repo"],"commit":commit,"tree_sha":report["tree"],"scope":"pinned tracked Git snapshot","row_fields":["parent_index","basename","git_type"],"root":0,"counts":counts,"rows":[r[:3] for r in rows],"validation":{"passed":3,"assertions":["file rollup","row coverage and group reconciliation","all duplicate members accounted"],"execution":"actual pinned Git snapshot projection"}}
        write_output(index_out,json.dumps(index,ensure_ascii=False,separators=(",",":")))
    print("projection",json.dumps({"counts":counts,"group_status":dict(stats),"member_status":report["summary"]},ensure_ascii=False))

def main():
    p=argparse.ArgumentParser();p.add_argument("--ref",default="HEAD");p.add_argument("--out");p.add_argument("--selftest",action="store_true");p.add_argument("--html-out");p.add_argument("--index-out");args=p.parse_args()
    if args.selftest: selftest();return
    if not args.out: p.error("--out required")
    data=audit(args.ref);dest=pathlib.Path(args.out)
    write_output(dest,json.dumps(data,ensure_ascii=False,indent=2))
    if args.html_out: project_report(data,args.html_out,args.index_out)
    elif args.index_out: p.error("--index-out requires --html-out")
    print(json.dumps({k:v for k,v in data.items() if k in ("commit","tracked_files","text_paths","non_utf8_or_binary_paths","derived_excluded","summary")},ensure_ascii=False))
if __name__=="__main__": main()
