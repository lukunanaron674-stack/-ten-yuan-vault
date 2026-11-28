function requireThat(ok,msg){if(!ok)throw Error(msg)}

function clone(x){return JSON.parse(JSON.stringify(x))}

function registry(data){const all=[...data.people.map(e=>({...e,kind:"person"})),...data.social_objects.map(e=>({...e,kind:"social"})),...data.physical_scene_candidates.map(e=>({...e,kind:"place"}))];const map=Object.fromEntries(all.map(e=>[e.id,e]));requireThat(Object.keys(map).length===all.length,"DUPLICATE_ID");return map}

function match(reg,rules,source,target,from,to){requireThat(reg[source]&&reg[target]&&source!==target,"BAD_ENDPOINT");return rules.filter(r=>r.from===from&&r.to===to).map(r=>({...r,source_id:source,target_id:target,authority:"SANDBOX_HYPOTHESIS",executable:r.status==="LOCKED_INDEX_CANDIDATE"}))}

function makeWorld(reg,branch,initial={}){requireThat(/^[a-zA-Z0-9_-]{1,64}$/.test(branch)&&branch!=="canon","BAD_BRANCH");const states={};for(const [id,v] of Object.entries(initial)){requireThat(reg[id],"BAD_ENDPOINT");requireThat(v&&typeof v==="object"&&!Array.isArray(v),"BAD_STATE");const {location=null,resources={},permissions=[],knowledge=[],variables={}}=v;requireThat(location===null||reg[location]?.kind==="place","BAD_LOCATION");requireThat(Array.isArray(permissions)&&permissions.every(x=>typeof x==="string")&&Array.isArray(knowledge)&&knowledge.every(x=>typeof x==="string"),"BAD_STATE");for(const x of Object.values(resources))requireThat(Number.isFinite(x)&&x>=0,"BAD_RESOURCE");for(const x of Object.values(variables))requireThat(Number.isFinite(x),"BAD_VARIABLE");states[id]={location,resources:clone(resources),permissions:[...permissions],knowledge:[...knowledge],variables:clone(variables)}}return {schema:"QS_SANDBOX_V1",branch_id:branch,tick:0,states,queue:[],history:[],log:[],authority:"SANDBOX_ONLY"}}

function validateEvent(reg,rules,w,e){requireThat(e&&typeof e==="object"&&/^[a-zA-Z0-9_-]{1,64}$/.test(e.id),"BAD_EVENT");requireThat(!w.queue.some(x=>x.id===e.id)&&!w.history.some(x=>x.id===e.id),"DUPLICATE_EVENT");const rule=rules.find(r=>r.id===e.rule_id);requireThat(rule?.status==="LOCKED_INDEX_CANDIDATE","RULE_NOT_EXECUTABLE");requireThat(reg[e.source_id]&&reg[e.target_id]&&e.source_id!==e.target_id&&reg[e.place_id]?.kind==="place","BAD_ENDPOINT");requireThat(e.from===rule.from&&e.to===rule.to,"RULE_DIRECTION");requireThat(w.states[e.source_id]&&w.states[e.target_id],"STATE_NOT_INITIALIZED");requireThat(["title","mechanism","counterexample","cost_description","choice","trigger","precondition_description"].every(k=>typeof e[k]==="string"&&e[k].trim()),"MISSING_MECHANISM");requireThat(e.review_status==="APPROVED_SANDBOX"&&e.branch_id===w.branch_id,"REVIEW_REQUIRED");requireThat([e.earliest,e.deadline,e.duration].every(Number.isSafeInteger)&&e.earliest>=w.tick&&e.deadline>=e.earliest&&e.duration>=1&&e.deadline>=e.earliest+e.duration,"BAD_TIME");requireThat(Array.isArray(e.depends_on)&&e.depends_on.every(id=>w.queue.some(x=>x.id===id)||w.history.some(x=>x.id===id)),"BAD_DEPENDENCY");requireThat(typeof e.variable==="string"&&/^[a-zA-Z0-9_-]{1,64}$/.test(e.variable)&&Number.isFinite(e.delta)&&e.delta!==0,"BAD_DELTA");requireThat(Object.hasOwn(w.states[e.target_id].variables,e.variable),"UNKNOWN_VARIABLE");if(rule.kind==="生")requireThat(e.delta>0,"DIRECTION_DELTA");if(rule.kind==="克")requireThat(e.delta<0,"DIRECTION_DELTA");if(rule.kind==="补")requireThat(e.delta>0&&typeof e.gap==="string"&&e.gap.trim(),"GAP_REQUIRED");requireThat(Array.isArray(e.requires_permissions)&&e.requires_permissions.every(x=>typeof x==="string")&&Array.isArray(e.requires_knowledge)&&e.requires_knowledge.every(x=>typeof x==="string"),"BAD_REQUIREMENTS");requireThat(e.cost&&typeof e.cost==="object"&&!Array.isArray(e.cost)&&Object.values(e.cost).every(x=>Number.isFinite(x)&&x>=0),"BAD_COST");requireThat(!e.propagate||Array.isArray(e.propagate)&&e.propagate.every(x=>reg[x.target]&&w.states[x.target]&&typeof x.knowledge==="string"&&Number.isSafeInteger(x.delay)&&x.delay>=1),"BAD_PROPAGATION");if(e.themes!==undefined)requireThat(Array.isArray(e.themes)&&e.themes.length>0&&e.themes.every(t=>["时间","本体","空间","因果","命运"].includes(t)),"BAD_THEME");if(e.scale!==undefined)requireThat(["个人","组织","地方","世界"].includes(e.scale),"BAD_SCALE");if(e.parent_id!==undefined&&e.parent_id!==null){const parent=w.queue.find(x=>x.id===e.parent_id)||w.history.find(x=>x.id===e.parent_id);requireThat(parent&&e.scale&&parent.scale&&["个人","组织","地方","世界"].indexOf(parent.scale)>["个人","组织","地方","世界"].indexOf(e.scale),"BAD_PARENT_SCALE");}return rule}

function enqueue(reg,rules,w,e){validateEvent(reg,rules,w,e);w.queue.push({...clone(e),status:"WAIT",start:null,end:null});return w}

function canStart(w,e){const a=w.states[e.source_id],b=w.states[e.target_id];if(e.depends_on.some(id=>!w.history.some(x=>x.id===id)))return "DEPENDENCY_WAIT";if(a.location!==e.place_id||b.location!==e.place_id)return "LOCATION_WAIT";if(e.requires_permissions.some(x=>!a.permissions.includes(x)))return "PERMISSION_WAIT";if(e.requires_knowledge.some(x=>!a.knowledge.includes(x)))return "KNOWLEDGE_WAIT";if(Object.entries(e.cost).some(([k,v])=>(a.resources[k]??0)<v))return "RESOURCE_WAIT";if(w.queue.some(x=>x.status==="RUNNING"&&[x.source_id,x.target_id].some(id=>id===e.source_id||id===e.target_id)))return "ACTOR_BUSY";return null}


// A feedback plan is a pre-reviewed, one-shot sandbox template, not an AI decision.
function registerFeedback(reg,rules,w,plan){
  requireThat(plan&&typeof plan==="object"&&typeof plan.id==="string"&&/^[a-zA-Z0-9_-]{1,64}$/.test(plan.id),"BAD_FEEDBACK_ID");
  requireThat(plan.approval==="APPROVED_SANDBOX_TEMPLATE","FEEDBACK_REVIEW_REQUIRED");
  w.feedback_plans??=[];
  requireThat(!w.feedback_plans.some(p=>p.id===plan.id)&&w.feedback_plans.length<100,"DUPLICATE_OR_LIMIT");
  const trigger=w.queue.find(e=>e.id===plan.trigger_event_id);
  requireThat(trigger&&["WAIT","RUNNING"].includes(trigger.status),"BAD_FEEDBACK_TRIGGER");
  requireThat(["gte","lte"].includes(plan.op)&&Number.isFinite(plan.threshold)&&Number.isSafeInteger(plan.delay)&&plan.delay>=1&&Number.isSafeInteger(plan.window)&&plan.window>=1&&plan.window<=1000,"BAD_FEEDBACK_CONDITION");
  const event=clone(plan.event);
  requireThat(event&&event.branch_id===w.branch_id&&event.review_status==="APPROVED_SANDBOX","FEEDBACK_REVIEW_REQUIRED");
  const scales=["个人","组织","地方","世界"],a=scales.indexOf(trigger.scale),b=scales.indexOf(event.scale);
  requireThat(a>=0&&b>=0&&a!==b,"CROSS_SCALE_REQUIRED");
  requireThat(!w.feedback_plans.some(p=>p.event.id===event.id),"DUPLICATE_EVENT");
  requireThat(!event.depends_on.includes(trigger.id),"TRIGGER_DEPENDENCY_AUTOMATIC");
  const sample={...event,earliest:w.tick+plan.delay,deadline:w.tick+plan.delay+plan.window,depends_on:[...event.depends_on,trigger.id]};
  validateEvent(reg,rules,w,sample);
  w.feedback_plans.push({...clone(plan),event,status:"ARMED",direction:a>b?"DOWN":"UP"});
  return w;
}
function applyFeedback(w,e,reg,rules){
  for(const p of (w.feedback_plans||[]).filter(x=>x.status==="ARMED"&&x.trigger_event_id===e.id)){
    const met=p.op==="gte"?e.after>=p.threshold:e.after<=p.threshold;
    if(!met){p.status="NOT_TRIGGERED";w.log.push({tick:w.tick,kind:"FEEDBACK_NOT_TRIGGERED",plan_id:p.id,source_event_id:e.id,observed:e.after});continue}
    const start=w.tick+p.delay;
    const next={...clone(p.event),earliest:start,deadline:start+p.window,depends_on:[...p.event.depends_on,e.id],feedback_origin:{plan_id:p.id,source_event_id:e.id,direction:p.direction,observed:e.after,op:p.op,threshold:p.threshold}};
    try{enqueue(reg,rules,w,next);p.status="ENQUEUED";w.log.push({tick:w.tick,kind:"FEEDBACK_ENQUEUED",plan_id:p.id,source_event_id:e.id,event_id:next.id,direction:p.direction,observed:e.after});}
    catch(err){p.status="REJECTED";w.log.push({tick:w.tick,kind:"FEEDBACK_REJECTED",plan_id:p.id,source_event_id:e.id,reason:String(err.message)});}
  }
}

function advance(w,to,reg,rules){requireThat(!(w.feedback_plans||[]).some(p=>p.status==="ARMED")||(reg&&Array.isArray(rules)),"FEEDBACK_REGISTRY_REQUIRED");requireThat(Number.isSafeInteger(to)&&to>=w.tick&&to-w.tick<=1000,"BAD_ADVANCE");w.messages??=[];while(w.tick<=to){for(const m of w.messages.filter(x=>!x.delivered&&x.at<=w.tick)){const s=w.states[m.target];if(!s.knowledge.includes(m.knowledge))s.knowledge.push(m.knowledge);m.delivered=true;w.log.push({tick:w.tick,kind:"MESSAGE_DELIVERED",target:m.target,knowledge:m.knowledge,source_event_id:m.source_event_id})}
for(const e of w.queue.filter(x=>x.status==="RUNNING"&&x.end<=w.tick)){const t=w.states[e.target_id];const before=t.variables[e.variable],after=before+e.delta;if(!Number.isFinite(after)||after<0){e.status="FAILED";w.log.push({tick:w.tick,id:e.id,kind:"FAILED_DELTA"});continue}t.variables[e.variable]=after;e.status="DONE";w.history.push({...clone(e),before,after,finished_tick:w.tick,authority:"SANDBOX_EXECUTED_NOT_CANON",strict_relation_verified:false});for(const m of e.propagate||[])w.messages.push({...m,at:w.tick+m.delay,delivered:false,source_event_id:e.id});w.log.push({tick:w.tick,id:e.id,kind:"DONE"});applyFeedback(w,w.history[w.history.length-1],reg,rules)}
for(const e of w.queue.filter(x=>x.status==="WAIT").sort((a,b)=>a.earliest-b.earliest||a.id.localeCompare(b.id))){if(w.tick<e.earliest)continue;if(w.tick+e.duration>e.deadline){e.status="EXPIRED";w.log.push({tick:w.tick,id:e.id,kind:"EXPIRED",reason:e.last_blocker||"DEADLINE"});continue}const blocker=canStart(w,e);if(blocker){e.last_blocker=blocker;continue}const a=w.states[e.source_id];for(const [k,v] of Object.entries(e.cost))a.resources[k]=(a.resources[k]??0)-v;e.status="RUNNING";e.start=w.tick;e.end=w.tick+e.duration;w.log.push({tick:w.tick,id:e.id,kind:"START"})}
if(w.tick===to)break;w.tick++}return w}

function extractStory(w,reg,query){
const {focus_id,start=0,end=w.tick,theme="未指定",scale="未指定"}=query;
requireThat(Object.hasOwn(reg,focus_id)&&Number.isSafeInteger(start)&&Number.isSafeInteger(end)&&start>=0&&start<=end&&end<=w.tick,"BAD_STORY_QUERY");
requireThat(["未指定","时间","本体","空间","因果","命运"].includes(theme)&&["未指定","个人","组织","地方","世界"].includes(scale),"BAD_STORY_FILTER");
const inWindow=w.history.filter(e=>e.finished_tick>=start&&e.finished_tick<=end&&[e.source_id,e.target_id,e.place_id].includes(focus_id));
const direct=inWindow.filter(e=>(theme==="未指定"||e.themes?.includes(theme))&&(scale==="未指定"||e.scale===scale));
const selected=new Map(direct.map(e=>[e.id,e])),links=[],linkKeys=new Set();
function addLink(from,to,kind){const key=JSON.stringify([from,to,kind]);if(!linkKeys.has(key)){linkKeys.add(key);links.push({from,to,kind})}}
function visit(e){const deps=(e.depends_on||[]).map(id=>({id,kind:e.feedback_origin?.source_event_id===id?"SANDBOX_FEEDBACK_"+e.feedback_origin.direction:"EXPLICIT_PREREQUISITE"}));for(const knowledge of e.requires_knowledge||[]){const receipt=w.log.filter(m=>m.kind==="MESSAGE_DELIVERED"&&m.target===e.source_id&&m.knowledge===knowledge&&m.tick<=e.start&&m.source_event_id).sort((a,b)=>a.tick-b.tick)[0];if(receipt)deps.push({id:receipt.source_event_id,kind:"INFORMATION_RECEIPT_NOT_CAUSAL_PROOF"})}
for(const d of deps){const p=w.history.find(x=>x.id===d.id);if(p){addLink(p.id,e.id,d.kind);if(!selected.has(p.id)){selected.set(p.id,p);visit(p)}}}
}
direct.forEach(visit);
for(const e of [...selected.values()]){if(e.parent_id){const parent=w.history.find(x=>x.id===e.parent_id);if(parent&&parent.finished_tick<=end){addLink(parent.id,e.id,"CONTAINMENT_NOT_CAUSAL");if(!selected.has(parent.id))selected.set(parent.id,parent)}}}
const directIds=new Set(direct.map(e=>e.id));
const events=[...selected.values()].sort((a,b)=>a.finished_tick-b.finished_tick||a.id.localeCompare(b.id)).map(e=>({id:e.id,tick:e.finished_tick,title:e.title,source:reg[e.source_id].name,target:reg[e.target_id].name,place:reg[e.place_id].name,rule_id:e.rule_id,choice:e.choice,cost:e.cost_description,mechanism:e.mechanism,variable:e.variable,before:e.before,after:e.after,depends_on:e.depends_on,themes:e.themes||[],scale:e.scale||null,parent_id:e.parent_id||null,feedback_origin:e.feedback_origin||null,background:!directIds.has(e.id)}));
return {branch_id:w.branch_id,focus_id,focus:reg[focus_id].name,theme,scale,start,end,events,links,excluded_count:inWindow.length-direct.length,story:events.map(e=>`D${e.tick} ${e.background?"[背景] ":""}${e.title}：${e.source}→${e.target}，${e.mechanism}；${e.variable} ${e.before}→${e.after}。`).join("\n"),status:direct.length?"STRUCTURAL_DRAFT":"WAIT_MATCHING_HISTORY",authority:"SANDBOX_ONLY",human_F3:null};
}

function exportVisual(story,reg,w){const ids=new Set();for(const item of story.events){const e=w.history.find(x=>x.id===item.id);if(e){ids.add(e.source_id);ids.add(e.target_id);ids.add(e.place_id)}}const assets=[...ids].map(id=>({id,name:reg[id].name,kind:reg[id].kind,asset_id:null,reference_status:"WAIT_ASSET_BINDING"}));const nodes=[],edges=[];for(const [i,e] of story.events.entries()){const x=i*1000;for(const [j,kind] of ["text","image","video"].entries())nodes.push({id:e.id+"-"+kind,kind,x,y:j*270,text:kind==="text"?`${e.title}\n${e.mechanism}\n${e.rule_id}\n${e.id}`:"",source_event:e.id,status:kind==="text"?"READY_TEXT":"WAIT_NATIVE_GENERATION"});edges.push({from:e.id+"-text",to:e.id+"-image"},{from:e.id+"-image",to:e.id+"-video"})}return {schema:"QS_LIBTV_HANDOFF_V1",branch_id:story.branch_id,assets,nodes,edges,authority:"HANDOFF_NOT_NATIVE_LIBTV_SCHEMA"}}
export {registry,match,makeWorld,validateEvent,enqueue,advance,extractStory,exportVisual,registerFeedback};
