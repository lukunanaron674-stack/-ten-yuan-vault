"""R31b: fixed Git snapshot, current/deleted path coverage and resumable raw-byte scan.
Coverage is not semantic identity resolution; this scanner cannot grant DEDUP_PASS.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import unicodedata


def git(repo, *args):
    return subprocess.check_output(['git', '-C', str(repo), *args])


def canonical_hash(obj):
    return hashlib.sha256(json.dumps(obj, ensure_ascii=True, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def manifest(repo, ref):
    commit = git(repo, 'rev-parse', '--verify', ref + '^{commit}').decode().strip()
    current = []
    for rec in git(repo, 'ls-tree', '-r', '-z', commit).split(b'\0'):
        if not rec:
            continue
        meta, path = rec.split(b'\t', 1)
        mode, kind, sha = meta.decode().split()
        current.append({'scope':'current','path':os.fsdecode(path),'sha':sha,'kind':kind,'mode':mode})
    history = []
    raw = git(repo, 'log', '-m', '--full-history', '--root', '--raw', '-z', '--no-abbrev', '--no-renames', '--diff-filter=D', '--format=', commit, '--')
    parts = raw.split(b'\0')
    i = 0
    while i < len(parts):
        meta = parts[i].strip()
        i += 1
        if not meta:
            continue
        m = re.fullmatch(rb':([0-7]{6}) [0-7]{6} ([0-9a-f]+) [0-9a-f]+ D', meta)
        if not m or i >= len(parts) or not parts[i]:
            raise ValueError('unrecognized deletion record: ' + repr(meta[:150]))
        path = os.fsdecode(parts[i]); i += 1
        mode, sha = (x.decode() for x in m.groups())
        history.append({'scope':'deleted','path':path,'sha':sha,'kind':'commit' if mode=='160000' else 'blob','mode':mode})
    entries = sorted({json.dumps(e,sort_keys=True):e for e in current+history}.values(), key=lambda e:(e['scope'],e['path'],e['sha'],e['mode']))
    return commit, entries


def scan(repo, ref, checkpoint, queries, limit=None):
    commit, entries = manifest(repo, ref)
    query_hash = canonical_hash(queries)
    mid = canonical_hash({'commit':commit,'entries':entries,'queries':queries})
    checkpoint = Path(checkpoint)
    if checkpoint.exists():
        state = json.loads(checkpoint.read_text())
        if state['manifest_hash'] != mid or state['query_hash'] != query_hash:
            raise ValueError('checkpoint input drift; do not reuse across snapshots or queries')
    else:
        state = {'commit':commit,'manifest_hash':mid,'query_hash':query_hash,'entries':entries,'results':{}}
    def persist():
        checkpoint.parent.mkdir(parents=True,exist_ok=True)
        fd, tmp = tempfile.mkstemp(dir=checkpoint.parent,prefix=checkpoint.name+'.')
        with os.fdopen(fd,'w',encoding='utf-8') as f:
            json.dump(state,f,ensure_ascii=True,sort_keys=True)
            f.flush(); os.fsync(f.fileno())
        os.replace(tmp,checkpoint)
    def norm(s):
        return re.sub(r'[^\w]','',unicodedata.normalize('NFKC',s).casefold()).replace('_','')
    terms={q: norm(q) for q in queries if norm(q)}
    if not terms:
        raise ValueError('no nonempty query aliases')
    count=0
    for e in entries:
        key=canonical_hash(e)
        if key in state['results']:
            continue
        if limit is not None and count>=limit:
            break
        result={'entry':e,'status':'UNRESOLVED','hits':[]}
        try:
            if e['kind']!='blob':
                raise ValueError('non-blob object; submodule history not covered')
            data=git(repo,'cat-file','blob',e['sha'])
            algorithm='sha256' if len(e['sha'])==64 else 'sha1'
            actual=hashlib.new(algorithm,b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
            result.update(actual_sha=actual,bytes=len(data))
            if actual!=e['sha']:
                raise ValueError('raw Git object hash mismatch')
            if data.startswith(b'version https://git-lfs.github.com/spec/v1'):
                raise ValueError('unresolved LFS pointer')
            if b'\0' in data:
                raise ValueError('binary or non-UTF8 document requires separate extraction')
            body=data.decode('utf-8-sig','strict')
            n=norm(body)
            result['hits']=[q for q,v in terms.items() if v in n]
            result['status']='READ_VERIFIED'
        except (ValueError,UnicodeError,subprocess.CalledProcessError) as exc:
            result['error']=str(exc)
        state['results'][key]=result
        count+=1
        persist()
    persist()
    verified=sum(r['status']=='READ_VERIFIED' for r in state['results'].values())
    return {'commit':commit,'manifest_hash':mid,'expected':len(entries),'attempted':len(state['results']),'verified':verified,'unresolved':len(state['results'])-verified,'coverage_complete':verified==len(entries),'identity_verdict':'ARCHIVE_PENDING_SEMANTIC_REVIEW','hits':[r for r in state['results'].values() if r['hits']]}


def selftest():
    with tempfile.TemporaryDirectory() as d:
        repo=Path(d)/'repo'; repo.mkdir()
        git(repo,'init','-q'); git(repo,'config','user.name','fixture'); git(repo,'config','user.email','fixture@example.invalid')
        (repo/'old.md').write_text('Petite Maman old record',encoding='utf-8')
        (repo/'same.md').write_text('other text',encoding='utf-8')
        git(repo,'add','.');git(repo,'commit','-qm','initial')
        git(repo,'rm','old.md'); (repo/'binary.doc').write_bytes(b'\xd0\x00\x01');git(repo,'add','.');git(repo,'commit','-qm','delete and binary')
        head, entries=manifest(repo,'HEAD'); ck=Path(d)/'checkpoint.json'
        q=['Petite Maman']
        first=scan(repo,head,ck,q,1); second=scan(repo,head,ck,q); third=scan(repo,head,ck,q)
        checks={
            'fixed_current_and_deleted':len(entries)==3 and sum(e['scope']=='deleted' for e in entries)==1,
            'resume':first['attempted']==1 and second['attempted']==3 and third==second,
            'history_hit':len(second['hits'])==1 and second['hits'][0]['entry']['scope']=='deleted',
            'raw_hash':all(r['entry']['sha']==r['actual_sha'] for r in json.loads(ck.read_text())['results'].values()),
            'binary_fails_closed':second['unresolved']==1 and not second['coverage_complete'],
            'never_grants_identity':second['identity_verdict']=='ARCHIVE_PENDING_SEMANTIC_REVIEW',
        }
        try: scan(repo,head,ck,['different'])
        except ValueError: checks['query_drift']=True
        else: checks['query_drift']=False
        (repo/'new.md').write_text('new',encoding='utf-8');git(repo,'add','.');git(repo,'commit','-qm','new')
        try: scan(repo,'HEAD',ck,q)
        except ValueError: checks['ref_drift']=True
        else: checks['ref_drift']=False
        for k,v in checks.items():print(k,'PASS' if v else 'FAIL')
        assert all(checks.values())
        print('assertions',len(checks))
        print('source_sha256',hashlib.sha256(Path(__file__).read_bytes()).hexdigest())


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--selftest',action='store_true');p.add_argument('--repo');p.add_argument('--ref',default='HEAD');p.add_argument('--checkpoint');p.add_argument('--query',action='append');p.add_argument('--limit',type=int)
    a=p.parse_args()
    if a.selftest:selftest()
    else:
        if not a.repo or not a.checkpoint or not a.query:p.error('--repo --checkpoint --query required')
        print(json.dumps(scan(a.repo,a.ref,a.checkpoint,a.query,a.limit),ensure_ascii=True))
