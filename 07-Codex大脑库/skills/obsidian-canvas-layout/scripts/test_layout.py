#!/usr/bin/env python3
"""Fixtures test: 6-zone job and portfolio trees + safe write policy."""
import copy
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path
from layout import layout,validate,within,audit,relationship_audit,relationship_plan


def fixture():
    nodes=[];edges=[]
    for i in range(6):
        cx=i%3*13000;cy=i//3*14000
        z={'id':f'z{i}','type':'group','x':cx,'y':cy,'width':7900,'height':10000,'color':str(i+1)}
        nodes.append(z)
        root={'id':f'root{i}','type':'text','x':cx+3300,'y':cy+4500,'width':900,'height':260,'text':'Root '+str(i),'color':str(i+1)}
        nodes.append(root)
        for j in range(3):
            x=cx+200+j*1900;y=cy+500+j*2800
            g={'id':f'g{i}-{j}','type':'group','x':x,'y':y,'width':1600,'height':2100,'color':str((i+j)%6+1)}
            t={'id':f't{i}-{j}','type':'text','x':x+130,'y':y+140,'width':930,'height':260,'text':'role '+str(j),'color':g['color']}
            leaf={'id':f'l{i}-{j}','type':'text','x':x+130,'y':y+700,'width':930,'height':390,'text':'Company and job details\nABC'+str(j),'color':g['color']}
            nodes.extend([g,t,leaf]);edges.extend([{'id':f'e{i}-{j}','fromNode':root['id'],'toNode':t['id'],'fromSide':'right','toSide':'left'},{'id':f'f{i}-{j}','fromNode':t['id'],'toNode':leaf['id'],'fromSide':'bottom','toSide':'top'}])
    nodes.extend([{'id':'headline','type':'text','x':13000,'y':-4500,'width':800,'height':190,'text':'Global header'}])
    return {'nodes':nodes,'edges':edges}


def main():
    source=fixture();validate(source)
    original=copy.deepcopy(source)
    report=layout(source)
    assert report['zones']==6
    assert report['nodes']==67
    assert len(source['edges'])==36
    lookup={n['id']:n for n in source['nodes']}
    assert len({n['color'] for n in source['nodes'] if n['id'].startswith('z')})==6
    for i in range(6):
        zone=lookup['z'+str(i)]
        for j in range(3):
            assert within(zone,lookup[f'g{i}-{j}'])
            assert within(lookup[f'g{i}-{j}'],lookup[f'l{i}-{j}'])
    assert original['edges']==source['edges']
    assert all(original['nodes'][i]['text']==source['nodes'][i]['text'] for i in range(len(original['nodes'])) if 'text' in original['nodes'][i])
    with tempfile.TemporaryDirectory() as td:
        src=Path(td)/'test.canvas'
        src.write_text(json.dumps(original,ensure_ascii=False),encoding='utf8')
        script=Path(__file__).with_name('layout.py')
        dry=subprocess.run([sys.executable,str(script),str(src),'--dry-run'],capture_output=True,text=True)
        assert dry.returncode==0,dry.stderr
        assert json.loads(src.read_text(encoding='utf8'))==original
        run=subprocess.run([sys.executable,str(script),str(src),'--output',str(Path(td)/'test_LR_PREVIEW.canvas')],capture_output=True,text=True)
        assert run.returncode==0,run.stderr
        assert (Path(td)/'test_LR_PREVIEW.canvas').exists()
        repeat=subprocess.run([sys.executable,str(script),str(src),'--output',str(Path(td)/'test_LR_PREVIEW.canvas')],capture_output=True,text=True)
        assert repeat.returncode!=0 and 'Output exists' in repeat.stderr
        inplace=subprocess.run([sys.executable,str(script),str(src),'--in-place'],capture_output=True,text=True)
        assert inplace.returncode==0,inplace.stderr
        backup=Path(json.loads(inplace.stdout)['backup'])
        assert backup.exists() and backup.parent!=Path(td)
    print(json.dumps({'pass':True,'fixtureZones':report['zones'],'fixtureNodes':report['nodes'],'fixtureEdges':report['edges'],'previewRefusesOverwrite':True,'inplaceMakesBackup':True},ensure_ascii=False))



def test_explicit_child_projection_transaction():
    from layout import project_explicit_children
    with tempfile.TemporaryDirectory() as td:
        root=Path(td)
        source=root/'MAIN-01.md'
        source.write_text('---\\nid: MAIN-01\\nstatus: PARTIAL\\n---\\n# MAIN-01｜parent\\n\\n## 子问题 SUB\\n- SUB-01-01｜first\\n- SUB-01-02｜second\\n',encoding='utf-8')
        graph={'nodes':[{'id':'g','type':'group','x':0,'y':0,'width':2500,'height':1000,'color':'2'},
                        {'id':'p','type':'text','x':100,'y':100,'width':560,'height':320,'text':'# MAIN-01｜parent'}],
               'edges':[]}
        first=project_explicit_children(graph,source)
        assert first['status']=='written' and first['addedNodes']==2 and first['addedEdges']==2
        assert all('状态：UNKNOWN' in n['text'] for n in graph['nodes'] if n['id'].startswith('SUB-'))
        edited=copy.deepcopy(graph)
        next(n for n in edited['nodes'] if n['id']=='SUB-01-01')['x']+=40
        edited_before=copy.deepcopy(edited)
        repeated=project_explicit_children(edited,source)
        assert repeated['status']=='no-op' and edited==edited_before

        conflict={'nodes':copy.deepcopy(graph['nodes'][:2])+[
                    {'id':'SUB-01-01','type':'text','x':100,'y':500,'width':560,'height':320,'text':'# SUB-01-01｜existing'}],
                  'edges':[{'id':'candidate','fromNode':'SUB-01-01','toNode':'p','label':'candidate-parent'}]}
        conflict_before=copy.deepcopy(conflict)
        try:
            project_explicit_children(conflict,source)
        except ValueError:
            pass
        else:
            raise AssertionError('Conflicting edge should refuse projection')
        assert conflict==conflict_before

        canvas=root/'conflict.canvas'
        original=json.dumps(conflict,ensure_ascii=False,indent=2).encode('utf-8')
        canvas.write_bytes(original)
        script=Path(__file__).with_name('layout.py')
        refused=subprocess.run([sys.executable,str(script),str(canvas),'--apply-explicit-child-projection','--in-place',
                                '--relation-source',str(source)],capture_output=True,text=True)
        assert refused.returncode!=0 and canvas.read_bytes()==original

def test_group_free_radial():
    # Regression: an already grouped, author-arranged radial diagram must not be rejected.
    flat={'nodes':[
        {'id':'gA','type':'group','x':0,'y':0,'width':2500,'height':2400,'color':'5'},
        {'id':'a','type':'text','x':950,'y':950,'width':400,'height':250,'text':'A hub','color':'5'},
        {'id':'a1','type':'text','x':200,'y':300,'width':420,'height':260,'text':'A leaf'},
        {'id':'a2','type':'text','x':1750,'y':300,'width':420,'height':260,'text':'B leaf'},
        {'id':'gB','type':'group','x':3000,'y':0,'width':2500,'height':2400,'color':'2'},
        {'id':'b','type':'text','x':3950,'y':950,'width':400,'height':250,'text':'B hub','color':'2'},
        {'id':'b1','type':'text','x':3200,'y':300,'width':420,'height':260,'text':'B leaf'},
        {'id':'b2','type':'text','x':4750,'y':300,'width':420,'height':260,'text':'B leaf'}],
        'edges':[{'id':'e1','fromNode':'a','toNode':'a1'},{'id':'e2','fromNode':'a','toNode':'a2'},
                 {'id':'e3','fromNode':'b','toNode':'b1'},{'id':'e4','fromNode':'b','toNode':'b2'}]}
    chk=audit(flat)
    assert chk['canRunGeometryOnly'] and chk['groupFreeZones']==2
    before={n['id']:(n['text'],n.get('color')) for n in flat['nodes'] if n['type']=='text'}
    result=layout(flat)
    assert result['zones']==2 and all(v['mode']=='preserve_existing_radial' for v in result['zoneInfo'].values())
    assert before=={n['id']:(n['text'],n.get('color')) for n in flat['nodes'] if n['type']=='text'}


def test_relationship_audit():
    canvas={'nodes':[{'id':'main','type':'text','x':0,'y':0,'width':500,'height':200,'text':'MAIN-01 | Parent'},
                     {'id':'child','type':'text','x':600,'y':0,'width':500,'height':200,'text':'SUB-01-01 | Child'},
                     {'id':'ref','type':'text','x':1200,'y':0,'width':500,'height':200,'text':'Notes mention MAIN-01 and SUB-01-01'}],
            'edges':[]}
    with tempfile.TemporaryDirectory() as td:
        src=Path(td)/'MAIN-01.md'
        src.write_text('---\nstatus: PARTIAL\nproblem_level: MAIN\n---\n# MAIN-01 | Parent\n\n## 子问题 SUB\n- SUB-01-01 child\n- SUB-01-02 missing\n',encoding='utf-8')
        result=relationship_audit(canvas,[src])
        rels=result['relations']
        assert [(r['parent'],r['child'],r['certainty']) for r in rels]==[
            ('MAIN-01','SUB-01-01','explicit'),('MAIN-01','SUB-01-02','explicit')]
        assert rels[0]['canvasNodes']=={'MAIN-01':['main'],'SUB-01-01':['child']}
        assert rels[1]['missingCanvasIDs']==['SUB-01-02']
        assert result['siblings']=={'MAIN-01':['SUB-01-01','SUB-01-02']}
        assert not result['canvasDuplicateIDs']

        staging=Path(td)/'STAGING.md'
        staging.write_text('---\nstatus: STAGING\n---\n# Proposal\n\n## 子问题 SUB\n- SUB-01-03 candidate\n',encoding='utf-8')
        proposed=relationship_audit(canvas,[staging])
        assert proposed['relations'][0]['certainty']=='candidate'

    graph={'nodes':[{'id':'g2av','type':'text','x':0,'y':0,'width':500,'height':150,'text':'G2-AV | Avatar goal'},
                    {'id':'qroot','type':'text','x':0,'y':250,'width':500,'height':150,'text':'Q-CHAR-001 | Avatar identity'},
                    {'id':'qchild1','type':'text','x':0,'y':500,'width':500,'height':150,'text':'Q-CHAR-001.1 | S10 anchor'},
                    {'id':'qchild4','type':'text','x':0,'y':750,'width':500,'height':150,'text':'Q-CHAR-001.4 | H04 angles'},
                    {'id':'main','type':'text','x':700,'y':0,'width':500,'height':150,'text':'MAIN-01 | External dependency'}],
           'edges':[]}
    before=copy.deepcopy(graph)
    with tempfile.TemporaryDirectory() as td:
        paths=[]
        for name,qid,parent,status,extra in [
            ('Q-CHAR-001.md','Q-CHAR-001','G2-AV','OPEN',''),
            ('Q-CHAR-001.1.md','Q-CHAR-001.1','Q-CHAR-001','DONE',''),
            ('Q-CHAR-001.4.md','Q-CHAR-001.4','Q-CHAR-001','DONE','depends_on: MAIN-01\n')]:
            src=Path(td)/name
            src.write_text(f'---\nq_id: "{qid}"\nparent: "{parent}"\nstatus: "{status}"\n{extra}---\n# {qid} | test\n',encoding='utf-8')
            paths.append(src)
        plan=relationship_plan(graph,paths)
        assert plan['status']=='relationship-plan-only' and plan['writesCanvas'] is False
        assert [x['state'] for x in plan['relations']]==['PROPOSED','PROPOSED','PROPOSED','PROPOSED']
        assert plan['relations'][3]['relation_type']=='dependency'
        assert relationship_audit(graph,paths)['siblings']=={'G2-AV':['Q-CHAR-001'],'Q-CHAR-001':['Q-CHAR-001.1','Q-CHAR-001.4']}
        assert relationship_plan(graph,paths)==plan
        assert plan['manualLayoutPreserved'] and plan['originalEdgesPreserved']
        assert graph==before

        applied=copy.deepcopy(graph)
        applied['edges'].append({'id':'stable-edge-1','fromNode':'g2av','toNode':'qroot','label':'parent-child'})
        replay=relationship_plan(applied,paths)
        assert replay['relations'][0]['state']=='ALREADY_CONNECTED'
        assert all(x['state']=='PROPOSED' for x in replay['relations'][1:])

        conflict=copy.deepcopy(graph)
        conflict['edges'].append({'id':'manual-edge','fromNode':'qchild1','toNode':'qroot'})
        conflict_plan=relationship_plan(conflict,paths)
        assert conflict_plan['relations'][1]['state']=='EDGE_CONFLICT'

        src=Path(td)/'isolated.canvas'
        original_bytes=json.dumps(graph,ensure_ascii=False,indent=2).encode('utf-8')
        src.write_bytes(original_bytes)
        script=Path(__file__).with_name('layout.py')
        apply_cmd=[sys.executable,str(script),str(src),'--apply-relationship-plan','--in-place',
                   '--relation-source',str(paths[1]),'--relation-source',str(paths[2])]
        applied_run=subprocess.run(apply_cmd,capture_output=True,text=True)
        assert applied_run.returncode==0,applied_run.stderr
        applied_report=json.loads(applied_run.stdout)
        backup=Path(applied_report['backup'])
        assert backup.exists() and backup.parent!=Path(td)
        after=json.loads(src.read_text(encoding='utf-8'))
        assert len(after['edges'])==3 and after['nodes']==graph['nodes']
        coords_before={n['id']:(n['x'],n['y']) for n in graph['nodes']}
        assert coords_before=={n['id']:(n['x'],n['y']) for n in after['nodes']}
        applied_bytes=src.read_bytes()
        repeat=subprocess.run(apply_cmd,capture_output=True,text=True)
        assert repeat.returncode==0 and json.loads(repeat.stdout)['status']=='no-op'
        assert hashlib.sha256(src.read_bytes()).hexdigest()==hashlib.sha256(applied_bytes).hexdigest()
        rollback=subprocess.run([sys.executable,str(script),str(src),'--restore-backup',str(backup)],capture_output=True,text=True)
        assert rollback.returncode==0,rollback.stderr
        assert hashlib.sha256(src.read_bytes()).hexdigest()==hashlib.sha256(original_bytes).hexdigest()

        blocked_src=Path(td)/'blocked.canvas'
        blocked_graph={'nodes':[n for n in graph['nodes'] if n['id']!='g2av'],'edges':[]}
        blocked_bytes=json.dumps(blocked_graph,ensure_ascii=False,indent=2).encode('utf-8')
        blocked_src.write_bytes(blocked_bytes)
        blocked=subprocess.run([sys.executable,str(script),str(blocked_src),'--apply-relationship-plan','--in-place',
                               '--relation-source',str(paths[0])],capture_output=True,text=True)
        assert blocked.returncode!=0 and blocked_src.read_bytes()==blocked_bytes,(blocked.returncode,blocked.stdout,blocked.stderr)

        cycle_a=Path(td)/'Q-CHAR-010.md';cycle_b=Path(td)/'Q-CHAR-011.md'
        cycle_a.write_text('---\nq_id: Q-CHAR-010\nparent: Q-CHAR-011\n---\n# Q-CHAR-010\n',encoding='utf-8')
        cycle_b.write_text('---\nq_id: Q-CHAR-011\nparent: Q-CHAR-010\n---\n# Q-CHAR-011\n',encoding='utf-8')
        cyclic_canvas={'nodes':[{'id':'ca','type':'text','x':0,'y':0,'width':400,'height':150,'text':'Q-CHAR-010'},
                               {'id':'cb','type':'text','x':500,'y':0,'width':400,'height':150,'text':'Q-CHAR-011'}], 'edges':[]}
        cyclic=relationship_plan(cyclic_canvas,[cycle_a,cycle_b])
        assert cyclic['cycleCheck'] and all(x['state']=='CYCLE_BLOCKED' for x in cyclic['relations'])

if __name__=='__main__':
    main()
    test_group_free_radial()
    test_relationship_audit()
    test_explicit_child_projection_transaction()

