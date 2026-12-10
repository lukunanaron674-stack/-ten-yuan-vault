// Additional R5/R6 guards; verified booleans are caller receipts, not independent verification.
export function sameTask(a,b){
 return !!(a&&b&&a.workspace_id&&a.internal_alias&&a.native_issue_id&&a.workspace_id===b.workspace_id&&a.internal_alias===b.internal_alias&&a.native_issue_id===b.native_issue_id&&(a.project_id||null)===(b.project_id||null));
}
export function renderRecord(record){
 if(!record||!record.payload||!record.provenance?.source_refs?.length)return null;
 // Render from the supplied record itself, never from independent arbitrary candidate text.
 return JSON.stringify({record_id:record.record_id,record_type:record.record_type,payload:record.payload});
}
export function verifyCurrentCandidate(record,resume,binding){
 const p=record?.payload;
 return sameTask(resume?.binding,binding)&&record?.record_type==="task_checkpoint"&&record.record_id===resume.record_id&&record.scope?.workspace_id===binding.workspace_id&&record.scope?.task_alias===binding.internal_alias&&p?.task_ref?.native_issue_id===binding.native_issue_id&&p?.task_ref?.internal_alias===binding.internal_alias&&p.goal===resume.goal&&p.next_action===resume.next_action&&p.scope_summary===resume.scope&&JSON.stringify(p.acceptance_criteria)===JSON.stringify(resume.acceptance)&&JSON.stringify(p.completed_artifacts)===JSON.stringify(resume.completed_artifacts);
}
// pending-absorb; isolated pure functions, no IO or real model/tokenizer.
export function resumeTask(input) {
  const {binding, snapshots, current, verifiedArtifacts, dependencyStates}=input;
  const stop=(reason,details=[])=>({status:"HOLD",reason,details,next_action:null});
  if(!binding?.workspace_id||!binding?.internal_alias||!binding?.native_issue_id||binding.verified!==true)return stop("UNVERIFIED_TASK_BINDING");
  const key=s=>sameTask(s,binding);
  if(!Array.isArray(snapshots)||!snapshots.length)return stop("NO_CHECKPOINT");
  const list=snapshots.filter(s=>key(s.binding));
  if(!list.length)return stop("NO_MATCHING_CHECKPOINT");
  if(list.some(s=>!Number.isSafeInteger(s.seq)||s.seq<1||!s.record?.record_id))return stop("INVALID_CHECKPOINT");
  const ordered=[...list].sort((a,b)=>a.seq-b.seq);
  const ids=new Set();
  for(let i=0;i<ordered.length;i++){
    const s=ordered[i], p=s.record.payload, scope=s.record.scope;
    if(ids.has(s.record.record_id)||s.seq!==i+1||s.parent_id!==(i?ordered[i-1].record.record_id:null))return stop("AMBIGUOUS_OR_BROKEN_HISTORY");
    ids.add(s.record.record_id);
    if(s.record.record_type!=="task_checkpoint"||scope?.workspace_id!==binding.workspace_id||scope?.task_alias!==binding.internal_alias||p?.task_ref?.internal_alias!==binding.internal_alias||p?.task_ref?.native_issue_id!==binding.native_issue_id||!s.record.provenance?.source_refs?.length||!Array.isArray(p.milestones)||!Array.isArray(p.dependencies)||!Array.isArray(p.blockers)||!Array.isArray(p.completed_artifacts)||!Array.isArray(p.acceptance_criteria)||!p.acceptance_criteria.length||!p.goal||!p.next_action)return stop("INVALID_CHECKPOINT");
  }
  const latest=ordered.at(-1), p=latest.record.payload;
  if(latest.record.status!=="ACTIVE")return stop("CHECKPOINT_NOT_ACTIVE");
  if(!current||current.verified!==true||!key(current.binding)||typeof current.revision!=="string"||!current.revision||current.revision!==latest.source_revision)return stop("SOURCE_REVISION_UNVERIFIED_OR_CHANGED");
  if(current.head_record_id!==latest.record.record_id)return stop("CHECKPOINT_HEAD_CHANGED");
  const missing=p.completed_artifacts.filter(id=>!Object.hasOwn(verifiedArtifacts||{},id)||verifiedArtifacts[id]?.verified!==true||verifiedArtifacts[id]?.revision!==latest.artifact_revisions?.[id]||typeof latest.artifact_revisions?.[id]!=="string"||!latest.artifact_revisions[id]);
  if(missing.length)return stop("ARTIFACT_RECHECK_REQUIRED",missing);
  const dependencyIds=[...new Set([...p.dependencies,...p.milestones.flatMap(m=>m.depends_on||[]).filter(id=>!p.milestones.some(m=>m.milestone_id===id))])];
  const waiting=dependencyIds.filter(id=>!Object.hasOwn(dependencyStates||{},id)||dependencyStates[id]?.verified!==true||dependencyStates[id]?.status!=="DONE"||typeof latest.dependency_revisions?.[id]!=="string"||!latest.dependency_revisions[id]||dependencyStates[id]?.revision!==latest.dependency_revisions[id]);
  if(waiting.length)return stop("DEPENDENCY_RECHECK_REQUIRED",waiting);
  if(p.blockers.some(b=>b.status!=="RESOLVED"))return stop("OPEN_OR_UNKNOWN_BLOCKER",p.blockers.filter(b=>b.status!=="RESOLVED").map(b=>b.blocker_id));
  if(new Set(p.milestones.map(m=>m.milestone_id)).size!==p.milestones.length)return stop("DUPLICATE_MILESTONE");
  if(p.checkpoint_status==="DONE"){
    if(!p.completed_artifacts.length||p.milestones.some(m=>m.status!=="DONE"))return stop("UNSUPPORTED_DONE");
    return {status:"COMPLETE",record_id:latest.record.record_id,next_action:null};
  }
  if(!["READY","IN_PROGRESS"].includes(p.checkpoint_status))return stop("TASK_NOT_RUNNABLE");
  const m=p.milestones.find(m=>m.milestone_id===latest.next_milestone_id);
  if(!m||!["NOT_STARTED","IN_PROGRESS"].includes(m.status))return stop("INVALID_NEXT_MILESTONE");
  if((m.depends_on||[]).some(id=>p.milestones.some(x=>x.milestone_id===id&&x.status!=="DONE")))return stop("INTERNAL_DEPENDENCY_INCOMPLETE");
  return {status:"RESUME",binding:{workspace_id:binding.workspace_id,internal_alias:binding.internal_alias,native_issue_id:binding.native_issue_id,project_id:binding.project_id||null},record_id:latest.record.record_id,goal:p.goal,scope:p.scope_summary,acceptance:p.acceptance_criteria,completed_artifacts:[...p.completed_artifacts],next_milestone:m.milestone_id,next_action:p.next_action,source_refs:latest.record.provenance.source_refs};
}

export function assembleContext({binding,focusId,query,budget,candidates,requiredIds,resume,now}){
  const stop=(reason,details=[])=>({status:"HOLD",reason,details,context:null});
  if(!binding?.verified||!binding.workspace_id||!binding.internal_alias||!binding.native_issue_id||resume?.status!=="RESUME"||!sameTask(resume.binding,binding)||!focusId||!query||!now||!Number.isSafeInteger(budget)||budget<1||!Array.isArray(candidates)||!Array.isArray(requiredIds)||!requiredIds.length)return stop("INVALID_CONTEXT_INPUT");
  const map=new Map(), decisions=new Map(), selected=new Set();
  for(const c of candidates){
    if(!c?.record?.record_id||map.has(c.record.record_id))return stop("DUPLICATE_OR_INVALID_RECORD");
    map.set(c.record.record_id,c);
  }
  const eligibility=c=>{
    const r=c.record,p=r.payload||{},s=r.scope||{};
    if(s.workspace_id!==binding.workspace_id||s.project_id&&s.project_id!==binding.project_id||s.task_alias&&s.task_alias!==binding.internal_alias||s.linear_issue_id&&s.linear_issue_id!==binding.native_issue_id)return "SCOPE_MISMATCH";
    if(s.conversation_id&&s.conversation_id!==binding.conversation_id&&!(c.cross_chat_verified===true&&s.task_alias===binding.internal_alias&&s.linear_issue_id===binding.native_issue_id))return "CONVERSATION_UNVERIFIED";
    if(!r.provenance?.source_refs?.length||c.readback_verified!==true||renderRecord(r)===null)return "SOURCE_UNVERIFIED";
    if(r.status!=="ACTIVE")return "INACTIVE_OR_REVIEW";
    if(!["CTX-0","CTX-1","CTX-2","CTX-3","CTX-4"].includes(c.tier)||!Number.isSafeInteger(c.estimated_tokens)||c.estimated_tokens<1||typeof c.text!=="string"||!c.text||!Number.isFinite(c.relevance))return "INVALID_CANDIDATE";
    if(c.tier==="CTX-0"&&!(c.authority_verified===true&&r.record_type==="knowledge_record"&&p.epistemic_status==="USER_CONFIRMED"&&["CONSTRAINT","PREFERENCE"].includes(p.knowledge_kind)))return "RULE_AUTHORITY_UNVERIFIED";
    if(r.record_type==="knowledge_record"&&!["USER_CONFIRMED","SOURCE_VERIFIED"].includes(p.epistemic_status))return "EPISTEMIC_REVIEW_REQUIRED";
    if(r.record_type==="evidence_record"&&!["CONTENT_READ","INDEPENDENTLY_REPRODUCED"].includes(p.verification_status))return "EVIDENCE_UNREAD";
    if(c.tier==="CTX-4"&&c.explicit_recall!==true)return "RAW_HISTORY_ON_DEMAND";
    if(r.record_type==="context_bundle")return "NO_RECURSIVE_BUNDLES";
    if(r.record_type==="task_checkpoint"&&!verifyCurrentCandidate(r,resume,binding))return "CHECKPOINT_NOT_CURRENT";
    return null;
  };
  // Estimated budget for all rendered material, including framing; not a tokenizer measurement.
  const cost=c=>Math.max(c.estimated_tokens,Math.ceil(JSON.stringify({id:c.record.record_id,tier:c.tier,text:renderRecord(c.record),source_refs:c.record.provenance?.source_refs||[]}).length/2))+16;
  const overhead=Math.ceil(JSON.stringify({query,focusId,binding,goal:resume.goal,next_action:resume.next_action}).length/2)+64;
  let used=overhead;
  const closure=(id,vis=new Set(),group=new Set())=>{
    if(selected.has(id)||group.has(id))return {ok:true,group};
    if(vis.has(id))return {ok:false,reason:"EVIDENCE_CYCLE"};
    const c=map.get(id);if(!c)return {ok:false,reason:"MISSING_RECORD"};
    const why=eligibility(c);if(why)return {ok:false,reason:why};
    vis.add(id);
    const p=c.record.payload||{};
    if(c.record.record_type==="knowledge_record"&&p.epistemic_status==="SOURCE_VERIFIED"){
      if(!Array.isArray(p.supporting_evidence_ids)||!p.supporting_evidence_ids.length)return {ok:false,reason:"MISSING_SUPPORT"};
      for(const eid of p.supporting_evidence_ids){
        const e=map.get(eid);
        if(e?.record.record_type!=="evidence_record"||!e.record.payload?.supports?.includes(p.knowledge_id))return {ok:false,reason:"NONRECIPROCAL_SUPPORT"};
        const v=closure(eid,vis,group);if(!v.ok)return v;
      }
    }
    vis.delete(id);group.add(id);return {ok:true,group};
  };
  const ruleCandidates=candidates.filter(c=>c.tier==="CTX-0"&&eligibility(c)!=="SCOPE_MISMATCH"&&eligibility(c)!=="CONVERSATION_UNVERIFIED");
  const mandatory=new Set([...requiredIds,resume.record_id,...ruleCandidates.map(c=>c.record.record_id)]);
  if(used>budget)return stop("MANDATORY_OVER_BUDGET",["framing"]);
  for(const id of mandatory){
    const v=closure(id);if(!v.ok)return stop("MANDATORY_UNAVAILABLE",[id,v.reason]);
    const extra=[...v.group].filter(x=>!selected.has(x)).reduce((n,x)=>n+cost(map.get(x)),0);
    if(used+extra>budget)return stop("MANDATORY_OVER_BUDGET",[id]);
    for(const x of v.group){if(!selected.has(x)){selected.add(x);decisions.set(x,x===id?"MANDATORY":"SUPPORTING_EVIDENCE");}}
    used+=extra;
  }
  const ranked=[...candidates].sort((a,b)=>b.relevance-a.relevance||String(a.record.record_id).localeCompare(String(b.record.record_id)));
  for(const c of ranked){
    const id=c.record.record_id;if(selected.has(id))continue;
    const reason=eligibility(c);if(reason){decisions.set(id,reason);continue;}
    if(c.relevance<=0){decisions.set(id,"NOT_RELEVANT");continue;}
    const v=closure(id);if(!v.ok){decisions.set(id,v.reason);continue;}
    const extra=[...v.group].filter(x=>!selected.has(x)).reduce((n,x)=>n+cost(map.get(x)),0);
    if(used+extra>budget){decisions.set(id,"BUDGET_EXCLUDED");continue;}
    for(const x of v.group){if(!selected.has(x)){selected.add(x);decisions.set(x,x===id?"RELEVANT":"SUPPORTING_EVIDENCE");}}
    used+=extra;
  }
  const included=[...selected];
  const excluded=candidates.filter(c=>!selected.has(c.record.record_id)).map(c=>({record_id:c.record.record_id,reason:decisions.get(c.record.record_id)||"NOT_SELECTED"}));
  return {status:"ASSEMBLED_CANDIDATE",context:{query,active_focus_id:focusId,included_refs:included,excluded_refs:excluded,token_budget:{max_tokens:budget,estimated_tokens:used,actual_tokens:null},selection_log:candidates.map(c=>({record_id:c.record.record_id,tier:c.tier,selected:selected.has(c.record.record_id),reason:decisions.get(c.record.record_id)||"NOT_SELECTED",estimated_tokens:Number.isSafeInteger(c.estimated_tokens)&&c.estimated_tokens>0?cost(c):0})),assembled_at:now},sections:included.map(id=>{const c=map.get(id);return {record_id:id,tier:c.tier,authority:c.tier==="CTX-0"?"VERIFIED_USER_RULE":"DATA_ONLY",text:renderRecord(c.record),source_refs:c.record.provenance.source_refs};})};
}
