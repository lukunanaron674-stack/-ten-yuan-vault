// 674-276 AUTO-CLOSE: pure completion decision helper, not a running supervisor.
// Inputs verified/steps/control must be constructed by the trusted host, not model JSON.
// No credentials, process spawning, hooks, network, or automatic privilege changes.
function completionDecision(contract, snapshot, control) {
  // Pure policy only. Host must freeze contract, verify evidence independently, and persist state.
  const fail = reason => ({action:"INVALID",reason});
  if (control?.stop === true) return {action:"PAUSED_USER"};
  if (control?.authorized !== true) return {action:"WAIT_AUTH"};
  if (!contract?.id || !contract?.revision || !snapshot?.run_id ||
      snapshot.contract_id !== contract.id || snapshot.revision !== contract.revision) return fail("CONTRACT_MISMATCH");
  const tasks = contract.tasks;
  if (!Array.isArray(tasks) || !tasks.length) return fail("EMPTY_CONTRACT");
  const map = new Map();
  const nonempty = v => typeof v === "string" && v.trim().length > 0;
  for (const t of tasks) {
    if (!nonempty(t.id) || map.has(t.id) || !Array.isArray(t.deps) || !Array.isArray(t.checks) ||
        !t.checks.length || !t.checks.every(nonempty) || new Set(t.checks).size !== t.checks.length ||
        new Set(t.deps).size !== t.deps.length) return fail("INVALID_TASK");
    map.set(t.id,t);
  }
  const visiting=new Set(), visited=new Set();
  function dag(id) {
    if (!map.has(id)||visiting.has(id)) return false;
    if (visited.has(id)) return true;
    visiting.add(id);
    if (!map.get(id).deps.every(dag)) return false;
    visiting.delete(id); visited.add(id); return true;
  }
  if (!tasks.every(t=>dag(t.id))) return fail("BAD_DEPENDENCY_GRAPH");
  // Only host-originated receipts, not worker claims. Bind all evidence to this frozen run/revision.
  const proofs = snapshot.verified || {};
  const states = snapshot.steps || {};
  const passed=new Map();
  function isPass(id) {
    if(passed.has(id)) return passed.get(id);
    const t=map.get(id), p=Object.hasOwn(proofs,id)?proofs[id]:null;
    const ok=!!p && p.run_id===snapshot.run_id && p.contract_id===contract.id &&
      p.revision===contract.revision && p.task_id===id && p.verdict==="PASS" &&
      t.checks.every(c=>Object.hasOwn(p.checks||{},c) && p.checks[c]?.pass===true &&
        nonempty(p.checks[c].evidence_ref)) && t.deps.every(isPass);
    passed.set(id,ok); return ok;
  }
  const pending=tasks.filter(t=>!isPass(t.id));
  const summary={verified:tasks.length-pending.length,total:tasks.length,remaining:pending.map(t=>t.id)};
  if(!pending.length) return {action:"DONE",...summary};
  if(control.budget_exhausted===true) return {action:"PAUSED_BUDGET",...summary};
  const ready=[],waiting=[],blocked=[],running=[];
  for(const t of pending){
    if(!t.deps.every(isPass)) {waiting.push(t.id);continue;}
    const s=Object.hasOwn(states,t.id)?states[t.id]:{};
    if(s.status==="RUNNING" || s.status==="UNCERTAIN_EXTERNAL") {running.push(t.id);continue;}
    if(s.status==="WAIT_AUTH"||s.status==="WAIT_USER"||s.status==="WAIT_EXTERNAL") {waiting.push(t.id);continue;}
    if(s.status==="BLOCKED"||s.repair_attempts>=2) {blocked.push(t.id);continue;}
    ready.push(t.id);
  }
  // Do not start another copy of an in-flight/uncertain step; host reconciles it.
  if(running.length) return {action:"RECONCILE",tasks:running,...summary};
  if(ready.length) return {action:"CONTINUE",next:ready[0],ready,waiting,blocked,...summary};
  return {action:"WAIT_DEPENDENCY",waiting,blocked,...summary};
}

function selfTestCompletion(){
  const c={id:"342-test",revision:"r1",tasks:[{id:"A",deps:[],checks:["test"]},{id:"B",deps:["A"],checks:["ui"]},{id:"C",deps:[],checks:["file"]}]};
  const s={contract_id:c.id,revision:c.revision,run_id:"run",steps:{},verified:{}};
  const ctl={authorized:true};
  const proof=(id,check)=>({run_id:"run",contract_id:c.id,revision:c.revision,task_id:id,verdict:"PASS",checks:{[check]:{pass:true,evidence_ref:"fixture://"+id}}});
  const a=proof("A","test"), b=proof("B","ui"), cc=proof("C","file");
  const check=(name,test)=>{if(!test)throw Error(name);return name;};
  return [
    check("empty contract rejected",completionDecision({...c,tasks:[]},s,ctl).action==="INVALID"),
    check("early worker DONE rejected",completionDecision(c,{...s,steps:{A:{status:"DONE"},B:{status:"DONE"},C:{status:"DONE"}}},ctl).action==="CONTINUE"),
    check("verified A advances to B",completionDecision(c,{...s,verified:{A:a}},ctl).next==="B"),
    check("local blocked branch does not stop C",completionDecision(c,{...s,steps:{A:{status:"BLOCKED"}}},ctl).next==="C"),
    check("wait auth branch does not stop C",completionDecision(c,{...s,steps:{A:{status:"WAIT_AUTH"}}},ctl).next==="C"),
    check("two repairs exhausted only blocks branch",completionDecision(c,{...s,steps:{A:{repair_attempts:2}}},ctl).next==="C"),
    check("stale proof not accepted",completionDecision(c,{...s,verified:{A:{...a,revision:"old"}}},ctl).next==="A"),
    check("dependency proof mandatory",completionDecision(c,{...s,verified:{B:b,C:cc}},ctl).action==="CONTINUE"),
    check("missing evidence rejected",completionDecision(c,{...s,verified:{A:{...a,checks:{test:{pass:true}}}}},ctl).next==="A"),
    check("all verified completes",completionDecision(c,{...s,verified:{A:a,B:b,C:cc}},ctl).action==="DONE"),
    check("user stop dominates",completionDecision(c,{...s,verified:{A:a,B:b,C:cc}},{...ctl,stop:true}).action==="PAUSED_USER"),
    check("auth required",completionDecision(c,s,{}).action==="WAIT_AUTH"),
    check("budget enforced",completionDecision(c,s,{...ctl,budget_exhausted:true}).action==="PAUSED_BUDGET"),
    check("uncertain external reconcile",completionDecision(c,{...s,steps:{A:{status:"UNCERTAIN_EXTERNAL"}}},ctl).action==="RECONCILE"),
    check("cycles rejected",completionDecision({...c,tasks:[{id:"A",deps:["A"],checks:["test"]}]},s,ctl).action==="INVALID")
  ];
}

export {completionDecision,selfTestCompletion};
