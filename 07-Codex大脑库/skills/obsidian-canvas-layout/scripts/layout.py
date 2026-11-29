#!/usr/bin/env python3
"""Safe balanced left/right layout for Obsidian JSON Canvas forests.

Standard library only. Geometry-only: preserves IDs, text, colors and edges.
Defaults to dry-run and never creates duplicate Canvas; --in-place modifies the source with an external-temp backup.
"""
import argparse
import copy
import hashlib
import json
import math
import re
import os
from pathlib import Path
import shutil
import tempfile
from datetime import datetime


def within(group, node, eps=2):
    return (node['x'] >= group['x']-eps and node['y'] >= group['y']-eps
            and node['x']+node['width'] <= group['x']+group['width']+eps
            and node['y']+node['height'] <= group['y']+group['height']+eps)


def bounds(nodes):
    if not nodes:
        raise ValueError('empty node collection')
    return (min(n['x'] for n in nodes), min(n['y'] for n in nodes),
            max(n['x']+n['width'] for n in nodes),
            max(n['y']+n['height'] for n in nodes))


def rect_overlap(a, b, margin=0):
    return (a['x'] < b['x']+b['width']-margin and b['x'] < a['x']+a['width']-margin
            and a['y'] < b['y']+b['height']-margin and b['y'] < a['y']+a['height']-margin)


def validate(data):
    nodes, edges = data.get('nodes'), data.get('edges')
    if not isinstance(nodes, list) or not isinstance(edges, list):
        raise ValueError('nodes and edges must be arrays')
    ids = [n.get('id') for n in nodes]
    if any(not x for x in ids) or len(set(ids)) != len(ids):
        raise ValueError('missing or duplicated node ID')
    idset = set(ids)
    for n in nodes:
        if n.get('type') not in ('text', 'file', 'link', 'group'):
            raise ValueError('unexpected node type: '+str(n.get('type')))
        for k in ('x','y','width','height'):
            if not isinstance(n.get(k),(int,float)) or not math.isfinite(n[k]):
                raise ValueError('invalid geometry: '+n['id'])
        if n['width']<=0 or n['height']<=0:
            raise ValueError('non-positive size: '+n['id'])
    for e in edges:
        if e.get('fromNode') not in idset or e.get('toNode') not in idset:
            raise ValueError('dangling edge: '+str(e.get('id')))
    return True


def top_zones(nodes):
    groups = [n for n in nodes if n['type']=='group']
    return [g for g in groups if not any(p['id']!=g['id'] and within(p,g) for p in groups)]


def layout(data, group_gap=160, forest_gap=300, aspect=1.4):
    validate(data)
    nodes = data['nodes']; by = {n['id']:n for n in nodes}
    original = copy.deepcopy(data)
    zones = top_zones(nodes)
    if len(zones)<2:
        raise ValueError('Need at least two independent top-level group zones; refusing single-root guessing')
    zones.sort(key=lambda n:(n['y'],n['x'],n['id']))
    source_zone_children={z['id']:{n['id'] for n in nodes if n['type']!='group' and within(z,n)} for z in zones}
    source_zone_groups={z['id']:{n['id'] for n in nodes if n['type']=='group' and n['id']!=z['id'] and within(z,n)} for z in zones}
    all_ids=set()
    for z in zones:
        if all_ids.intersection(source_zone_children[z['id']]):
            raise ValueError('Top-level zones share content')
        all_ids.update(source_zone_children[z['id']])
    membership={node_id:zid for zid,arr in source_zone_children.items() for node_id in arr}
    if any(membership.get(e['fromNode']) != membership.get(e['toNode']) for e in data['edges']):
        raise ValueError('Cross-zone/global edge present; manual review required')
    zone_info={}
    for z in zones:
        members=source_zone_children[z['id']]
        subgroups=[n for n in nodes if n['type']=='group' and n['id']!=z['id'] and within(z,n)]
        immediate=[g for g in subgroups if not any(p['id']!=g['id'] and within(p,g) for p in subgroups)]
        if len(immediate)<2:
            if len(immediate)==0:
                # Group-free radial diagrams are already laid out by the author.
                # Keep every child offset unchanged; only forest-pack entire root groups.
                zone_info[z['id']]={'mode':'preserve_existing_radial','leftBranches':0,
                                   'rightBranches':0,'width':z['width'],'height':z['height']}
                continue
            raise ValueError('Zone has only one subgroup; ambiguous layout: '+z['id'])
        immediate.sort(key=lambda n:(n['y'],n['x'],n['id']))
        childmap={g['id']:[n for n in nodes if n['id']!=g['id'] and within(g,n)] for g in immediate}
        assigned=[set(n['id'] for n in vv if n['type']!='group') for vv in childmap.values()]
        if any(assigned[i].intersection(assigned[j]) for i in range(len(assigned)) for j in range(i+1,len(assigned))):
            raise ValueError('Overlapping child branch groups in '+z['id'])
        nonbranch=[by[id] for id in members if not any(id in s for s in assigned)]
        if not nonbranch: raise ValueError('No center candidate: '+z['id'])
        childset=set().union(*assigned)
        outdegree={n['id']:sum(e['fromNode']==n['id'] and e['toNode'] in childset for e in data['edges']) for n in nonbranch}
        hub=max(nonbranch,key=lambda n:(outdegree[n['id']],-abs(n['x']-(z['x']+z['width']/2))))
        if outdegree[hub['id']]<1:
            raise ValueError('Cannot identify connected hub: '+z['id'])
        others=sorted((n for n in nonbranch if n['id']!=hub['id']),key=lambda n:(n['y'],n['x']))
        side_groups=[immediate[::2],immediate[1::2]]
        heights=[sum(g['height'] for g in ss)+group_gap*max(0,len(ss)-1) for ss in side_groups]
        center_y=max(*heights,hub['height']+900)/2
        hub['x']=0;hub['y']=round(center_y-hub['height']/2)
        for side,arr in enumerate(side_groups):
            cursor=(2*center_y-heights[side])/2
            for g in arr:
                target_x= -185-g['width'] if side==0 else hub['width']+185
                dx=round((target_x-g['x'])/20)*20
                dy=round((cursor-g['y'])/20)*20
                for n in childmap[g['id']]:n['x']+=dx;n['y']+=dy
                g['x']+=dx;g['y']+=dy
                cursor+=g['height']+group_gap
        cursor=hub['y']+hub['height']+150
        for n in others:
            n['x']=round(hub['x']+hub['width']/2-n['width']/2)
            n['y']=round(cursor/20)*20;cursor+=n['height']+90
        included=[hub]+immediate+others
        a,b,c,d=bounds(included)
        z.update(x=a-210,y=b-210,width=c-a+420,height=d-b+420)
        zone_info[z['id']]={'leftBranches':len(side_groups[0]),'rightBranches':len(side_groups[1]),'width':z['width'],'height':z['height']}
    keys=[z['id'] for z in zones]
    def plan(cols):
        rows=[keys[i:i+cols] for i in range(0,len(keys),cols)]
        col_width=[max((by[key]['width'] for row in rows if len(row)>c for key in [row[c]]),default=0) for c in range(cols)]
        row_height=[max(by[k]['height'] for k in row) for row in rows]
        gap=forest_gap; width=sum(col_width)+gap*(len(col_width)-1);height=sum(row_height)+gap*(len(rows)-1)
        score=width*height*(1+0.3*abs(math.log((width/height)/aspect)))
        shifts={}
        for iy,row in enumerate(rows):
            for ix,k in enumerate(row):
                z=by[k]
                x=sum(col_width[:ix])+gap*ix+(col_width[ix]-z['width'])/2
                y=sum(row_height[:iy])+gap*iy+(row_height[iy]-z['height'])/2
                shifts[k]=(round((x-z['x'])/20)*20,round((y-z['y'])/20)*20)
        return score,cols,rows,shifts,width,height
    options=[plan(c) for c in range(2,min(len(zones),3)+1)]
    _,cols,rows,shifts,_,_=min(options,key=lambda a:(a[0],a[1]))
    for z in zones:
        dx,dy=shifts[z['id']]
        moved=[n for n in nodes if n['id']==z['id'] or n['id'] in source_zone_children[z['id']] or n['id'] in source_zone_groups[z['id']]]
        for n in moved:n['x']+=dx;n['y']+=dy
    used=set().union(*source_zone_children.values())
    global_nodes=sorted((n for n in nodes if n['type']!='group' and n['id'] not in used),key=lambda n:(n['y'],n['x']))
    x=60;y=-750;row_h=0
    max_width=max((z['x']+z['width'] for z in zones),default=2000)
    for n in global_nodes:
        if x+n['width']>max_width-100 and x>60:x=60;y+=row_h+70;row_h=0
        n['x']=x;n['y']=y;x+=n['width']+85;row_h=max(row_h,n['height'])
    validate(data)
    current={n['id']:n for n in nodes}
    before={n['id']:n for n in original['nodes']}
    for id,n in current.items():
        b=before[id]
        for k,v in b.items():
            if k not in ('x','y','width','height') and n.get(k)!=v:
                raise ValueError('Content/color/metadata changed for '+id)
        if (n['width']!=b['width'] or n['height']!=b['height']) and id not in zone_info:
            raise ValueError('Non-top-level node size changed: '+id)
    if data['edges']!=original['edges']:
        raise ValueError('Edges mutated during layout')
    contents=[n for n in nodes if n['type']!='group']
    for i,a in enumerate(contents):
        for b in contents[i+1:]:
            if rect_overlap(a,b,5):raise ValueError('Text/card overlap: '+a['id']+' '+b['id'])
    for i,a in enumerate(zones):
        for b in zones[i+1:]:
            if rect_overlap(a,b):raise ValueError('Root group overlap: '+a['id']+' '+b['id'])
    return {'nodes':len(nodes),'edges':len(data['edges']),'zones':len(zones),'gridColumns':cols,'rows':rows,'zoneInfo':zone_info,'contentPreserved':True}



def audit(data):
    """Read-only geometry and graph audit; works for ungrouped legacy Canvas too."""
    validate(data)
    nodes=data['nodes'];edges=data['edges']
    zones=top_zones(nodes)
    owner={}
    for z in zones:
        for n in nodes:
            if n['type']=='group' or not within(z,n):continue
            if n['id'] in owner:
                raise ValueError('Node belongs to multiple root groups: '+n['id'])
            owner[n['id']]=z['id']
    cross=[e['id'] for e in edges if owner.get(e['fromNode'])!=owner.get(e['toNode'])]
    ungrouped=[n['id'] for n in nodes if n['type']!='group' and n['id'] not in owner]
    overlap=[]
    cards=[n for n in nodes if n['type']!='group']
    for i,a in enumerate(cards):
        for b in cards[i+1:]:
            if rect_overlap(a,b,5):overlap.append((a['id'],b['id']))
    group_overlaps=[]
    for i,a in enumerate(zones):
        for b in zones[i+1:]:
            if rect_overlap(a,b):group_overlaps.append((a['id'],b['id']))
    return {'nodes':len(nodes),'edges':len(edges),'topGroups':len(zones),
            'groupFreeZones':sum(not any(n['type']=='group' and n['id']!=z['id'] and within(z,n) for n in nodes) for z in zones),
            'crossCenterEdges':cross,'ungroupedNodes':ungrouped,
            'cardOverlaps':overlap,'groupOverlaps':group_overlaps,
            'canRunGeometryOnly':len(zones)>=2 and not cross and not overlap and not group_overlaps and not ungrouped}


def relationship_audit(data, source_paths):
    """Read explicit Markdown relationships without changing Canvas or sources.

    The parser intentionally recognizes only frontmatter parent/depends_on fields
    and IDs listed under a `## 子问题 SUB` section. STAGING sources stay candidates.
    """
    validate(data)
    nodes=data['nodes']
    text_nodes=[n for n in nodes if n['type']!='group' and isinstance(n.get('text'),str)]
    ids_in_canvas={}
    for n in text_nodes:
        first=next((line.strip() for line in n['text'].splitlines() if line.strip()),'')
        token_re=r'(?:Q-CHAR-\d{3}(?:\.\d+)?|MAIN-\d{2}|SUB-\d{2}-\d{2}(?:-\d{2})?|CAP-\d{2}|G\d+(?:-[A-Z]{2,})?)'
        # A semantic node ID must be its visible title, not a cross-reference in prose.
        title_match=re.match(r'^\s*(?:#+\s*)?(?:\[\[.*?\|)?('+token_re+r')(?:\]\])?(?:\s|$|[｜|:：])',first)
        if title_match: ids_in_canvas.setdefault(title_match.group(1),[]).append(n['id'])
    declarations=[];source_records=[]
    for path in source_paths:
        raw=path.read_text(encoding='utf-8-sig')
        front={}
        match=re.match(r'\A---\s*\n(.*?)\n---\s*(?:\n|$)',raw,re.S)
        if match:
            for line in match.group(1).splitlines():
                kv=re.match(r'^([A-Za-z0-9_-]+):\s*(.*?)\s*$',line)
                if kv:front[kv.group(1)]=kv.group(2).strip('"\'')
        status=front.get('status','').upper()
        certainty='candidate' if 'STAGING' in status or 'DRAFT' in status or 'PROPOSED' in status else 'explicit'
        id_pattern=r'(?:Q-CHAR-\d{3}(?:\.\d+)?|MAIN-\d{2}|SUB-\d{2}-\d{2}(?:-\d{2})?|CAP-\d{2}|G\d+(?:-[A-Z]{2,})?)'
        ids=lambda val: re.findall(id_pattern,val or '')
        heading=' '.join(re.findall(r'^#\s+(.+)$',raw,re.M)[:1])
        own=ids(front.get('q_id','')+' '+front.get('problem_id','')+' '+front.get('id','')+' '+path.stem+' '+heading)
        parent=ids(front.get('parent','')+' '+front.get('parent_id',''))
        child_ids=[]
        in_children=False
        for line in raw.splitlines():
            if re.match(r'^#{1,6}\s+',line):
                in_children=bool(re.match(r'^#{1,6}\s+子问题\s+SUB\b',line.strip()))
                continue
            if in_children and line.lstrip().startswith(('-', '*', '+')):
                child_ids.extend(ids(line))
        if own and parent:
            declarations.append({'type':'parent-child','parent':parent[0],'child':own[0],'certainty':certainty,'source':str(path)})
        for child in dict.fromkeys(child_ids):
            declarations.append({'type':'parent-child','parent':own[0] if own else None,'child':child,'certainty':certainty,'source':str(path)})
        dep_text=front.get('depends_on','')
        # Accept simple YAML scalar/list values, but no aliases or implicit guesses.
        dep_text+=' '+ ' '.join(re.findall(r'^\s+-\s*(.+?)\s*$',match.group(1),re.M)) if match and re.search(r'^depends_on:\s*$',match.group(1),re.M) else ''
        for dep in dict.fromkeys(ids(dep_text)):
            for child in own[:1]:
                declarations.append({'type':'dependency','from':dep,'to':child,'certainty':certainty,'source':str(path)})
        source_records.append({'path':str(path),'status':status or 'UNKNOWN','ids':list(dict.fromkeys(own+parent+child_ids))})
    # Merge only identical explicit declarations and retain their source list.
    merged={}
    for d in declarations:
        key=(d['type'],d.get('parent'),d.get('child'),d.get('from'),d.get('to'),d['certainty'])
        if key not in merged: merged[key]={**d,'sources':[]}
        merged[key]['sources'].append(d['source'])
    relations=list(merged.values())
    parent_map={}
    for r in relations:
        if r['type']=='parent-child' and r['parent'] and r['certainty']=='explicit':
            parent_map.setdefault(r['child'],set()).add(r['parent'])
    conflicts=sorted(k for k,v in parent_map.items() if len(v)>1)
    # Detect cycles in explicit parent-child + dependency graph.
    graph={}
    for r in relations:
        if r['certainty']!='explicit': continue
        a,b=(r.get('parent'),r.get('child')) if r['type']=='parent-child' else (r.get('from'),r.get('to'))
        if a and b: graph.setdefault(a,[]).append(b)
    visiting=set();visited=set();cycles=[]
    def walk(node,stack):
        if node in visiting:
            cycles.append(stack[stack.index(node):]+[node]);return
        if node in visited:return
        visiting.add(node)
        for child in graph.get(node,[]):walk(child,stack+[child])
        visiting.remove(node);visited.add(node)
    for node in graph:walk(node,[node])
    for r in relations:
        ends=[r.get('parent'),r.get('child')] if r['type']=='parent-child' else [r.get('from'),r.get('to')]
        r['canvasNodes']={e:ids_in_canvas.get(e,[]) for e in ends if e}
        r['missingCanvasIDs']=[e for e in ends if e and not ids_in_canvas.get(e)]
    return {'status':'relationship-audit-only','sources':source_records,'relations':relations,
            'siblings':{p:sorted(c for c,parents in parent_map.items() if p in parents) for p in sorted({p for parents in parent_map.values() for p in parents})},
            'parentConflicts':conflicts,'cycles':cycles,'canvasDuplicateIDs':{k:v for k,v in ids_in_canvas.items() if len(v)>1},
            'unknownAndMissingAreNotCreated':True}


def relationship_plan(data, source_paths):
    """Build a read-only edge proposal from explicit relationships and exact Canvas titles."""
    report=relationship_audit(data,source_paths)
    edges=data['edges']; proposals=[]
    cycle_nodes={node for cycle in report['cycles'] for node in cycle}
    conflict_children=set(report['parentConflicts'])
    for relation in report['relations']:
        ends=(relation.get('parent'),relation.get('child')) if relation['type']=='parent-child' else (relation.get('from'),relation.get('to'))
        if relation['certainty']!='explicit':
            state='MANUAL_CANDIDATE'
        elif any(e in cycle_nodes for e in ends if e):
            state='CYCLE_BLOCKED'
        elif relation['type']=='parent-child' and relation.get('child') in conflict_children:
            state='PARENT_CONFLICT'
        elif not ends[0] or not ends[1]:
            state='UNKNOWN_ENDPOINT'
        elif relation['missingCanvasIDs']:
            state='MISSING_CANVAS_NODE'
        elif any(len(relation['canvasNodes'].get(e,[]))!=1 for e in ends):
            state='AMBIGUOUS_CANVAS_NODE'
        else:
            from_id=relation['canvasNodes'][ends[0]][0];to_id=relation['canvasNodes'][ends[1]][0]
            expected_label='parent-child' if relation['type']=='parent-child' else 'depends_on'
            same_pair=[e for e in edges if (e['fromNode']==from_id and e['toNode']==to_id) or (e['fromNode']==to_id and e['toNode']==from_id)]
            if any(e['fromNode']==from_id and e['toNode']==to_id and e.get('label')==expected_label for e in same_pair):
                state='ALREADY_CONNECTED'
            elif same_pair:
                state='EDGE_CONFLICT'
            else:
                state='PROPOSED'
        entry={'relation_type':relation['type'],'semantic_from':ends[0],'semantic_to':ends[1],
               'certainty':relation['certainty'],'source':relation['sources'],'state':state,
               'proposal_key':f"{relation['type']}|{ends[0]}|{ends[1]}",
               'changesExistingEdges':False,'movesExistingNodes':False}
        if state=='PROPOSED':
            entry['canvas_edge']={'fromNode':relation['canvasNodes'][ends[0]][0],
                                  'toNode':relation['canvasNodes'][ends[1]][0],
                                  'label':'parent-child' if relation['type']=='parent-child' else 'depends_on'}
        proposals.append(entry)
    return {'status':'relationship-plan-only','relations':proposals,
            'summary':{s:sum(p['state']==s for p in proposals) for s in sorted({p['state'] for p in proposals})},
            'writesCanvas':False,'generatesNodeIDs':False,'cycleCheck':report['cycles'],
            'manualLayoutPreserved':True,'originalEdgesPreserved':True,
            'parentConflicts':report['parentConflicts'],'danglingSemanticIDs':[p for p in proposals if p['state'] in ('UNKNOWN_ENDPOINT','MISSING_CANVAS_NODE','AMBIGUOUS_CANVAS_NODE')]}


def apply_relationship_plan(data, source_paths):
    """Apply only fully resolved proposals; caller must separately authorize a write."""
    original=copy.deepcopy(data)
    plan=relationship_plan(data,source_paths)
    blocked=[p for p in plan['relations'] if p['state'] not in ('PROPOSED','ALREADY_CONNECTED')]
    if blocked:
        raise ValueError('Relationship plan has unresolved/manual-gate entries; no changes made')
    additions=[]
    for proposal in plan['relations']:
        if proposal['state']!='PROPOSED':continue
        edge=proposal['canvas_edge']; stable_id='rel_'+hashlib.sha256(proposal['proposal_key'].encode('utf-8')).hexdigest()[:16]
        if any(e.get('id')==stable_id for e in data['edges']):
            raise ValueError('Stable edge ID already exists with a different relation: '+stable_id)
        additions.append({'id':stable_id,'fromNode':edge['fromNode'],'toNode':edge['toNode'],
                          'label':edge['label'],'fromSide':'right','toSide':'left'})
    if not additions:
        return {'status':'no-op','addedEdges':0,'plan':plan,'contentPreserved':True}
    data['edges'].extend(additions)
    validate(data)
    if data['nodes']!=original['nodes'] or data['edges'][:len(original['edges'])]!=original['edges']:
        raise ValueError('Relationship apply changed existing nodes or edges')
    return {'status':'written','addedEdges':len(additions),'newEdges':additions,
            'plan':plan,'contentPreserved':True,'geometryPreserved':True}


def _project_explicit_children_inplace(data, source_path):
    """Project explicitly listed SUB cards for a MAIN source into an existing Canvas.

    Only source-defined IDs and statements are used. New statuses stay UNKNOWN;
    the containing group is used only as a layout boundary, never as a relation.
    """
    validate(data)
    source_path=Path(source_path)
    raw=source_path.read_text(encoding='utf-8-sig')
    fm=re.match(r'\A---\s*\n(.*?)\n---\s*(?:\n|$)',raw,re.S)
    front={}
    if fm:
        for line in fm.group(1).splitlines():
            kv=re.match(r'^([A-Za-z0-9_-]+):\s*(.*?)\s*$',line)
            if kv: front[kv.group(1)]=kv.group(2).strip('"\'')
    status=front.get('status','').upper()
    if any(x in status for x in ('STAGING','DRAFT','PROPOSED')):
        raise ValueError('Staging source cannot create Canvas cards')
    token_re=r'(?:Q-CHAR-\d{3}(?:\.\d+)?|MAIN-\d{2}|SUB-\d{2}-\d{2}(?:-\d{2})?|CAP-\d{2}|G\d+(?:-[A-Z]{2,})?)'
    heading=re.search(r'^#\s+(.+)$',raw,re.M)
    parent_ids=re.findall(token_re,' '.join((front.get('problem_id',''),front.get('id',''),source_path.stem,heading.group(1) if heading else '')))
    parent_id=next((x for x in parent_ids if x.startswith('MAIN-')),None)
    if not parent_id:
        raise ValueError('Source has no explicit MAIN ID')
    children=[]; in_section=False
    for line in raw.splitlines():
        if re.match(r'^#{1,6}\s+',line):
            in_section=bool(re.match(r'^#{1,6}\s+子问题\s+SUB\b',line.strip()))
            continue
        if in_section and line.lstrip().startswith(('-', '*', '+')):
            match=re.match(r'\s*[-*+]\s+(SUB-\d{2}-\d{2}(?:-\d{2})?)\s*[｜|]\s*(.+?)\s*$',line)
            if match: children.append((match.group(1),match.group(2)))
    if not children or len({q for q,_ in children})!=len(children):
        raise ValueError('Source child list is empty or has duplicate IDs')

    def canvas_semantics():
        result={}
        for node in data['nodes']:
            if node['type']=='group' or not isinstance(node.get('text'),str): continue
            first=next((s.strip() for s in node['text'].splitlines() if s.strip()),'')
            m=re.match(r'^\s*(?:#+\s*)?('+token_re+r')(?:\s|$|[｜|:：])',first)
            if m: result.setdefault(m.group(1),[]).append(node)
        return result
    sem=canvas_semantics()
    if len(sem.get(parent_id,[]))!=1:
        raise ValueError('Expected exactly one existing parent Canvas node: '+parent_id)
    parent=sem[parent_id][0]
    groups=[n for n in data['nodes'] if n['type']=='group' and within(n,parent)]
    if not groups:
        raise ValueError('Parent has no containing layout group')
    groups.sort(key=lambda n:(n['width']*n['height'],n['id']))
    if len(groups)>1 and groups[0]['width']*groups[0]['height']==groups[1]['width']*groups[1]['height']:
        raise ValueError('Containing layout group is ambiguous')
    group=groups[0]
    before=copy.deepcopy(data)
    added_nodes=[]; added_edges=[]
    new_children=[(qid,statement) for qid,statement in children if qid not in sem]
    card_w,card_h,gap_x,gap_y,cols=560,320,80,60,3
    grid_w=cols*card_w+(cols-1)*gap_x
    x_start=group['x']+max(40,min(960,(group['width']-grid_w)/2))
    if x_start+grid_w>group['x']+group['width']-20:
        raise ValueError('Layout group is too narrow for child card grid')
    y_start=group['y']+group['height']+100
    for i,(qid,statement) in enumerate(new_children):
        col,row=i%cols,i//cols
        node={'id':qid,'type':'text',
              'text':f'# {qid}｜{statement}\n\n状态：UNKNOWN（{parent_id} 未提供此 SUB 的独立状态）\n来源：[[{source_path.stem}#子问题 SUB]]',
              'x':round(x_start+col*(card_w+gap_x)),'y':round(y_start+row*(card_h+gap_y)),
              'width':card_w,'height':card_h,'color':'2'}
        if any(rect_overlap(node,n,5) for n in data['nodes'] if n['type']!='group'):
            raise ValueError('New child card overlaps an existing card: '+qid)
        if any(rect_overlap(node,n,5) for n in added_nodes):
            raise ValueError('New child cards overlap near '+qid)
        data['nodes'].append(node); added_nodes.append(node); sem[qid]=[node]

    for qid,_ in children:
        if len(sem.get(qid,[]))!=1:
            raise ValueError('Expected at most one exact child Canvas node: '+qid)
        child=sem[qid][0]
        if child not in added_nodes and not within(group,child):
            raise ValueError('Existing child node is outside the parent layout group: '+qid)
        pair=[e for e in data['edges'] if {e.get('fromNode'),e.get('toNode')}=={parent['id'],child['id']}]
        if any(e['fromNode']==parent['id'] and e['toNode']==child['id'] and e.get('label')=='parent-child' for e in pair):
            continue
        if pair: raise ValueError('Existing parent-child edge conflicts for '+qid)
        edge_id='rel_'+hashlib.sha256(f'parent-child|{parent_id}|{qid}'.encode()).hexdigest()[:16]
        if any(e.get('id')==edge_id for e in data['edges']):
            raise ValueError('Stable edge ID collision: '+edge_id)
        edge={'id':edge_id,'fromNode':parent['id'],'toNode':child['id'],'label':'parent-child','fromSide':'right','toSide':'left'}
        data['edges'].append(edge); added_edges.append(edge)

    if added_nodes:
        last_y=max(n['y']+n['height'] for n in added_nodes)
        group['height']=max(group['height'],last_y+40-group['y'])
    expanded=copy.deepcopy(group)
    ancestors=[n for n in before['nodes'] if n['type']=='group' and n['id']!=group['id'] and within(n,group)]
    if ancestors:
        ancestor=min(ancestors,key=lambda n:(n['width']*n['height'],n['id']))
        peers=[n for n in before['nodes'] if n['type']=='group' and n['id'] not in (group['id'],ancestor['id'])
               and within(ancestor,n) and not within(group,n)]
    else:
        peers=[n for n in top_zones(before['nodes']) if n['id']!=group['id']]
    for other in peers:
        if rect_overlap(expanded,other):
            raise ValueError('Expanded layout group overlaps another top-level group: '+other['id'])
    validate(data)
    if data['edges'][:len(before['edges'])]!=before['edges']:
        raise ValueError('Existing edges changed during child projection')
    for old in before['nodes']:
        current=next(n for n in data['nodes'] if n['id']==old['id'])
        if old['id']==group['id']:
            if any(current.get(k)!=v for k,v in old.items() if k!='height'):
                raise ValueError('Containing group changed beyond its height')
        elif current!=old:
            raise ValueError('Existing node changed during child projection: '+old['id'])
    if added_nodes:
        cards=[n for n in data['nodes'] if n['type']!='group']
        for i,a in enumerate(cards):
            for b in cards[i+1:]:
                if rect_overlap(a,b,5): raise ValueError('Text/card overlap: '+a['id']+' '+b['id'])
    return {'status':'written' if added_nodes or added_edges else 'no-op',
            'parent':parent_id,'sourceChildren':len(children),'addedNodes':len(added_nodes),
            'addedEdges':len(added_edges),'contentPreserved':True,'unknownStatusesPreserved':True}


def project_explicit_children(data, source_path):
    """Apply child projection transactionally; a refusal leaves input data untouched."""
    working=copy.deepcopy(data)
    result=_project_explicit_children_inplace(working,source_path)
    data.clear()
    data.update(working)
    return result


def external_backup(path):
    stamp=datetime.now().strftime('%Y%m%d_%H%M%S_%f')
    backup_dir=Path(tempfile.gettempdir())/'obsidian-canvas-layout-backups'
    backup_dir.mkdir(parents=True,exist_ok=True)
    backup=backup_dir/(str(abs(hash(str(path))))+'_'+path.name+'.bak_'+stamp)
    shutil.copy2(path,backup)
    return backup


def atomic_copy_file(source, target):
    target.parent.mkdir(parents=True,exist_ok=True)
    fd,tmp=tempfile.mkstemp(prefix='.canvas-restore-',suffix='.tmp',dir=target.parent)
    os.close(fd)
    try:
        shutil.copy2(source,tmp)
        os.replace(tmp,target)
    finally:
        if os.path.exists(tmp):os.unlink(tmp)


def atomic_json_write(path, data):
    path.parent.mkdir(parents=True,exist_ok=True)
    fd,tmp=tempfile.mkstemp(prefix='.canvas-lr-',suffix='.tmp',dir=path.parent)
    try:
        with os.fdopen(fd,'w',encoding='utf-8') as f:
            json.dump(data,f,ensure_ascii=False,indent=2);f.write('\n')
        os.replace(tmp,path)
    finally:
        if os.path.exists(tmp):os.unlink(tmp)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('canvas',type=Path)
    p.add_argument('--output',type=Path)
    p.add_argument('--dry-run',action='store_true')
    p.add_argument('--audit-only',action='store_true',help='Read-only audit for existing, grouped or legacy ungrouped Canvas')
    p.add_argument('--relationship-audit',action='store_true',help='Read-only semantic audit from explicit Markdown source relations')
    p.add_argument('--relationship-plan',action='store_true',help='Read-only edge proposal from explicit source relations and Canvas titles')
    p.add_argument('--apply-relationship-plan',action='store_true',help='Apply a fully resolved relationship plan in place; requires --in-place')
    p.add_argument('--apply-explicit-child-projection',action='store_true',help='Create explicitly listed child cards and parent edges in place; requires --in-place and one --relation-source')
    p.add_argument('--relation-source',type=Path,action='append',default=[],help='Markdown source for --relationship-audit; repeatable')
    p.add_argument('--restore-backup',type=Path,help='Restore this external backup to the selected Canvas path')
    p.add_argument('--in-place',action='store_true',help='Modify the existing Canvas path after making a backup outside the Vault')
    p.add_argument('--group-gap',type=int,default=160)
    p.add_argument('--forest-gap',type=int,default=300)
    args=p.parse_args()
    if args.in_place and args.output: p.error('--output and --in-place are exclusive')
    if args.apply_relationship_plan and not args.in_place:p.error('--apply-relationship-plan requires --in-place')
    if args.apply_explicit_child_projection and not args.in_place:p.error('--apply-explicit-child-projection requires --in-place')
    try:
        inp=args.canvas.resolve(strict=True)
        data=json.loads(inp.read_text(encoding='utf-8'))
        if args.restore_backup:
            backup=args.restore_backup.resolve(strict=True)
            snapshot=json.loads(backup.read_text(encoding='utf-8'));validate(snapshot)
            rollback_safety=external_backup(inp)
            atomic_copy_file(backup,inp)
            print(json.dumps({'status':'restored','path':str(inp),'restoredFrom':str(backup),'rollbackSafetyBackup':str(rollback_safety)},ensure_ascii=False));return
        if args.apply_relationship_plan:
            if not args.relation_source:p.error('--apply-relationship-plan requires at least one --relation-source')
            sources=[x.resolve(strict=True) for x in args.relation_source]
            result=apply_relationship_plan(data,sources)
            if result['status']=='no-op':
                print(json.dumps({'status':'no-op','source':str(inp),**result},ensure_ascii=False));return
            backup=external_backup(inp)
            atomic_json_write(inp,data)
            print(json.dumps({'status':'written','path':str(inp),'backup':str(backup),**result},ensure_ascii=False));return
        if args.apply_explicit_child_projection:
            if len(args.relation_source)!=1:p.error('--apply-explicit-child-projection requires exactly one --relation-source')
            source=args.relation_source[0].resolve(strict=True)
            result=project_explicit_children(data,source)
            if result['status']=='no-op':
                print(json.dumps({'source':str(inp),**result},ensure_ascii=False));return
            backup=external_backup(inp)
            atomic_json_write(inp,data)
            reread=json.loads(inp.read_text(encoding='utf-8'))
            validate(reread)
            if reread!=data: raise ValueError('Projected Canvas read-back mismatch')
            print(json.dumps({'path':str(inp),'backup':str(backup),**result},ensure_ascii=False));return
        if args.relationship_audit or args.relationship_plan:
            if not args.relation_source:p.error('--relationship-audit/--relationship-plan requires at least one --relation-source')
            sources=[x.resolve(strict=True) for x in args.relation_source]
            report=relationship_plan(data,sources) if args.relationship_plan else relationship_audit(data,sources)
            print(json.dumps({'source':str(inp),**report},ensure_ascii=False))
            return
        if args.audit_only:
            print(json.dumps({'status':'audit-only','source':str(inp),**audit(data)},ensure_ascii=False))
            return
        result=layout(data,args.group_gap,args.forest_gap)
        if args.dry_run or (not args.in_place and args.output is None):
            print(json.dumps({'status':'dry-run','source':str(inp),**result},ensure_ascii=False));return
        target=inp if args.in_place else (args.output or inp.with_name(inp.stem+'_LR_PREVIEW.canvas'))
        if target.exists() and not args.in_place: raise FileExistsError('Output exists (no overwrite): '+str(target))
        if args.in_place:
            backup=external_backup(inp)
            result['backup']=str(backup)
        atomic_json_write(target,data)
        print(json.dumps({'status':'written','path':str(target),**result},ensure_ascii=False))
    except (ValueError,OSError,KeyError,TypeError,json.JSONDecodeError) as exc:
        p.exit(1,'FAIL CLOSED: '+str(exc)+'\n')

if __name__=='__main__':main()

