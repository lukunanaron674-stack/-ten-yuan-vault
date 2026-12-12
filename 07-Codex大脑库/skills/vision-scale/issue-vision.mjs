// 674-148 — read-only issue view projection; no mutation or network.
// Run: node issue-vision.mjs <issue-id|WORKSPACE> [tree|active|up|down|peers|same-depth|validate] [levels]
import fs from "node:fs";
import { fileURLToPath } from "node:url";
import { resolve, dirname } from "node:path";

// Internal aliases are labels inside a canonical Linear issue, never Linear IDs.
export function registerInternalAlias(registry, entry) {
 const alias=String(entry?.alias??"").trim().toUpperCase();
 const m=alias.match(/^(\d+)-([A-Z]+)$/);
 if(!m) throw Error("INVALID_ALIAS");
 const nativeIssue="674-"+m[1];
 if(entry.native_issue!==nativeIssue) throw Error("NATIVE_ISSUE_MISMATCH");
 if(!String(entry.title??"").trim()||!String(entry.source??"").trim()) throw Error("MISSING_TITLE_OR_SOURCE");
 const entries=registry?.internal_alias_registry?.entries??[];
 const existing=entries.find(x=>x.alias===alias);
 if(existing){
  if(existing.native_issue===nativeIssue&&existing.title===entry.title&&existing.source===entry.source) return {registry,created:false,status:"ALREADY_REGISTERED"};
  throw Error("ALIAS_CONFLICT");
 }
 const next=JSON.parse(JSON.stringify(registry));
 next.internal_alias_registry??={version:1,authority:"674-294",scope:"Verified aliases only",unknown_policy:"UNKNOWN_ALIAS",entries:[]};
 next.internal_alias_registry.entries.push({alias,title:entry.title,native_issue:nativeIssue,parent_alias:entry.parent_alias??null,source:entry.source});
 return {registry:next,created:true,status:"REGISTERED_PENDING_PERSISTENCE"};
}

// Named routes are a separate namespace from internal aliases and Linear IDs.
// A route can only resolve through one exact binding and one exact alias row.
export function resolveRegisteredRoute(raw, registry) {
 const routeId=String(raw??"").trim().toUpperCase();
 if(!/^[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)*-\d{2,}$/.test(routeId)) return {status:"INVALID_ROUTE",input:raw};
 const routeRegistry=registry?.linear_route_bindings;
 if(!routeRegistry||routeRegistry.authority!=="674-294"||routeRegistry.schema_version!=="1.0"||!Array.isArray(routeRegistry.entries))
  return {status:"UNKNOWN_ROUTE",input:raw,routeId};
 const matches=routeRegistry.entries.filter(x=>x?.route_id===routeId);
 if(matches.length===0) return {status:"UNKNOWN_ROUTE",input:raw,routeId};
 if(matches.length!==1) return {status:"CONFLICTING_ROUTE",input:raw,routeId};
 const binding=matches[0], target=binding.target, source=binding.source;
 if(!target||!source||typeof binding.title!=="string"||!binding.title.trim()||typeof binding.source_section!=="string"||!binding.source_section.trim())
  return {status:"INVALID_ROUTE_BINDING",input:raw,routeId};
 const alias=target.alias, nativeIssue=target.issue_id;
 if(typeof alias!=="string"||typeof nativeIssue!=="string"||!/^674-\d+$/.test(nativeIssue))
  return {status:"INVALID_ROUTE_BINDING",input:raw,routeId};
 if(routeRegistry.entries.some(x=>x!==binding&&x?.target?.alias===alias)) return {status:"CONFLICTING_ROUTE",input:raw,routeId};
 const issueUrlMatches=(url,issueId)=>typeof url==="string"&&url.startsWith(`https://linear.app/674/issue/${issueId}`)&&
  (url.length===`https://linear.app/674/issue/${issueId}`.length||url[`https://linear.app/674/issue/${issueId}`.length]==="/");
 if(!issueUrlMatches(target.url,nativeIssue)||source.issue_id!=="674-294"||!issueUrlMatches(source.url,"674-294")||source.field!=="description"||!source.updated_at)
  return {status:"CONFLICTING_ROUTE",input:raw,routeId};
 const aliases=registry?.internal_alias_registry?.entries;
 if(!Array.isArray(aliases)) return {status:"UNKNOWN_ALIAS",input:raw,routeId,alias,nativeIssue};
 const aliasRows=aliases.filter(x=>x?.alias===alias);
 if(aliasRows.length===0) return {status:"UNKNOWN_ALIAS",input:raw,routeId,alias,nativeIssue};
 if(aliasRows.length!==1) return {status:"AMBIGUOUS_ALIAS",input:raw,routeId,alias,nativeIssue};
 const aliasRow=aliasRows[0];
 if(aliasRow.native_issue!==nativeIssue||aliasRow.title!==binding.title||!aliasRow.parent_alias||routeId===alias) return {status:"CONFLICTING_ROUTE",input:raw,routeId,alias,nativeIssue};
 const roundAliases=binding.round_aliases;
 if(!Array.isArray(roundAliases)||roundAliases.length===0) return {status:"INVALID_ROUTE_BINDING",input:raw,routeId};
 const seenRounds=new Set(), seenAliases=new Set();
 for(const round of roundAliases){
  if(!round||typeof round.round_id!=="string"||typeof round.alias!=="string"||seenRounds.has(round.round_id)||seenAliases.has(round.alias))
   return {status:"CONFLICTING_ROUTE",input:raw,routeId};
  seenRounds.add(round.round_id);seenAliases.add(round.alias);
  const rows=aliases.filter(x=>x?.alias===round.alias);
  if(rows.length!==1||rows[0].native_issue!==nativeIssue||rows[0].parent_alias!==alias)
   return {status:"CONFLICTING_ROUTE",input:raw,routeId};
 }
 return {status:"ROUTE_RESOLVED",input:raw,routeId,alias,nativeIssue,title:binding.title,
  parentAlias:aliasRow.parent_alias??null,targetUrl:target.url,targetIssue:target.issue_id,sourceIssue:source.issue_id,sourceUrl:source.url,
  sourceSection:binding.source_section,roundAliases:roundAliases.map(x=>({...x}))};
}

export function parseIssueReference(raw, registry) {
 const token=String(raw??"").trim().toUpperCase();
 if(/^[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)*-\d{2,}$/.test(token)) return resolveRegisteredRoute(token,registry);
 const m=token.match(/^(?:(\d+)-)?(\d+)(?:-([A-Z]+))?$/);
 if(!m) return {status:"INVALID_REFERENCE",input:raw};
 const nativeNumber=m[2], suffix=m[3]??"";
 const nativeIssue="674-"+nativeNumber;
 if(!suffix) return {status:"NATIVE_ISSUE",input:raw,nativeIssue};
 const alias=nativeNumber+"-"+suffix;
 const entries=registry?.internal_alias_registry?.entries??[];
 const found=entries.find(x=>x.alias===alias && x.native_issue===nativeIssue);
 if(!found) return {status:"UNKNOWN_ALIAS",input:raw,alias,nativeIssue};
 return {status:"ALIAS_RESOLVED",input:raw,alias,nativeIssue,title:found.title,parent_alias:found.parent_alias??null,source:found.source};
}
const ACTIVE = new Set(["In Progress","Todo","Backlog","Triage","Blocked"]);
const isActive = x => !!x && !x.archived_at && ACTIVE.has(x.status);
const zLabel = x => x?.scale ? `Z≈${x.scale.Z}${x.scale.confidence==="low"?"?":""}` : "Z=待标";
const workloadLabel = x => {
 const w=x?.workload||{};
 const W=Number.isFinite(w.W_round)?`W/轮≈${w.W_round}`:(w.marker_status==="ARCHIVED_MARKED"?"W/轮=归档":"W/轮=历史");
 const D=Number.isFinite(w.D_round)?`D≈${w.D_round}`:"D=—";
 return `${zLabel(x)}｜${W}｜${D}`;
};
export function view(index,origin,delta=0,mode="vertical"){
 const m=index.issues,n=origin==="WORKSPACE"?{L:0,ancestors:[],children:index.roots,parent:null,id:"WORKSPACE"}:m[origin];
 if(!n)throw Error("UNKNOWN_ORIGIN");
 if(!Number.isInteger(delta))throw Error("INVALID_DELTA");
 if(!["vertical","peers","same-depth"].includes(mode))throw Error("INVALID_MODE");
 if(mode!=="vertical"&&delta!==0)throw Error("HORIZONTAL_REQUIRES_V0");
 const node=id=>{
  if(id==="WORKSPACE")return {id,title:"674 工单工作区（虚拟根）",L:0,V:n.L,scale:index.scale?.workspace??null,workload_coverage:index.scale?.workload_coverage??null,workload_rounds:index.workload_rounds??[]};
  const x=m[id];return {id,title:x.title,L:x.L,V:n.L-x.L,status:x.status,archived:!!x.archived_at,parent:x.parent,project:x.project,scale:x.scale??null,workload:x.workload??null};
 };
 let ids=[];
 if(mode==="peers"){ids=origin==="WORKSPACE"?[]:(n.parent?m[n.parent].children:index.roots).filter(id=>id!==origin)}
 else if(mode==="same-depth"){ids=Object.values(m).filter(x=>x.L===n.L&&x.id!==origin).map(x=>x.id)}
 else if(delta===0)ids=[origin];
 else if(delta>0){const target=n.L-delta;if(target<0)return {status:"OUTSIDE_INTERNAL_FRAME",origin,delta,reason:"use external V exploration or redefine frame; do not invent parent"};ids=[target===0?"WORKSPACE":n.ancestors[target-1]]}
 else {let frontier=[origin];for(let i=0;i< -delta;i++){frontier=frontier.flatMap(id=>id==="WORKSPACE"?index.roots:m[id].children);if(!frontier.length)break}ids=frontier}
 return {status:ids.length?"OK":"NO_TARGET_IN_FRAME",origin,delta,mode,targets:ids.map(node)};
}
export function validateVolumeCoverage(index){
 const nodes=Object.values(index.issues||{}),active=nodes.filter(isActive);
 const marked=nodes.filter(x=>x.workload?.marker_status);
 const numeric=active.filter(x=>Number.isFinite(x.workload?.W_round)&&Number.isFinite(x.workload?.D_round));
 const historical=nodes.filter(x=>["HISTORICAL_MARKED","ARCHIVED_MARKED"].includes(x.workload?.marker_status));
 const rounds=index.workload_rounds||[];
 const roundsWithWD=rounds.filter(r=>Number.isFinite(r.W_estimate)&&Number.isFinite(r.D_estimate));
 const missing=nodes.filter(x=>!x.workload?.marker_status).map(x=>x.id);
 const activeMissing=active.filter(x=>!Number.isFinite(x.workload?.W_round)||!Number.isFinite(x.workload?.D_round)).map(x=>x.id);
 return {pass:marked.length===nodes.length&&numeric.length===active.length&&rounds.length===5&&roundsWithWD.length===5,total:nodes.length,markerCoverage:`${marked.length}/${nodes.length}`,activeNodes:active.length,activeNumericWD:`${numeric.length}/${active.length}`,historicalMarkers:historical.length,roundsWithWD:`${roundsWithWD.length}/5`,missingMarkers:missing,activeMissingWD:activeMissing};
}
export function renderTree(index,origin="WORKSPACE",maxDepth=Infinity,activeOnly=false){
 const m=index.issues;if(origin!=="WORKSPACE"&&!m[origin])throw Error("UNKNOWN_ORIGIN");
 if(!(maxDepth===Infinity||Number.isInteger(maxDepth)&&maxDepth>=0))throw Error("INVALID_DEPTH");
 function visible(id){return !activeOnly||isActive(m[id])||m[id].children.some(visible)}
 const lines=[];
 const label=id=>{
  if(id==="WORKSPACE"){const c=index.scale?.workload_coverage;return `674｜工单工作区（虚拟根 L0） [Z≈${index.scale?.workspace?.Z??"待标"}｜W/轮=不汇总｜WD覆盖=${c?.marker_coverage??"待核"}]`;}
  const x=m[id],branch=x.scale?.subtree_nodes>1?`｜枝=${x.scale.subtree_nodes}节点`:"";
  const status=x.status+(x.archived_at?" · 归档":"");
  return `${id}｜${x.title} [L${x.L} · ${status}｜${workloadLabel(x)}${branch}]`+(activeOnly&&!isActive(x)?"（保留路径）":"");
 };
 function walk(id,prefix,last,level){lines.push((level?prefix+(last?"└─ ":"├─ "):"")+label(id));if(level>=maxDepth)return;const ids=(id==="WORKSPACE"?index.roots:m[id].children).filter(visible);ids.forEach((c,i)=>walk(c,level?prefix+(last?"   ":"│  "):"",i===ids.length-1,level+1))}
 walk(origin,"",true,0);return lines.join("\n");
}
if(process.argv[1]&&resolve(process.argv[1])===fileURLToPath(import.meta.url)){
 const index=JSON.parse(fs.readFileSync(new URL("./工单视野索引.json",import.meta.url),"utf8"));
 const registryPath=resolve(dirname(fileURLToPath(import.meta.url)),"../../../00-中枢索引/LINEAR_ISSUE_REGISTRY.json");
 const registry=JSON.parse(fs.readFileSync(registryPath,"utf8"));
 const [origin="WORKSPACE",mode="tree",amount="3"]=process.argv.slice(2);
 const ref=parseIssueReference(origin,registry);
 const namedRouteInput=/^[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)*-\d{2,}$/.test(String(origin).trim().toUpperCase());
 if(namedRouteInput&&ref.status!=="ROUTE_RESOLVED") throw Error(`${ref.status}: ${origin}`);
 if(ref.status==="UNKNOWN_ALIAS") throw Error("UNKNOWN_ALIAS: "+ref.alias+" (mother issue "+ref.nativeIssue+" exists; internal alias is not registered)");
 if(ref.status==="INVALID_REFERENCE") throw Error("INVALID_REFERENCE: "+origin);
 let id=ref.status==="ALIAS_RESOLVED"?ref.nativeIssue:(/^\d+$/.test(origin)?"674-"+origin:origin);const n=Number(amount);
 if(ref.status==="ROUTE_RESOLVED") id=ref.nativeIssue;
 if(ref.status==="ALIAS_RESOLVED") console.error(JSON.stringify({alias:ref.alias,title:ref.title,nativeIssue:ref.nativeIssue,parentAlias:ref.parent_alias,note:"Internal alias resolved to its canonical Linear mother issue; no child issue is fabricated."}));
 if(ref.status==="ROUTE_RESOLVED") console.error(JSON.stringify({routeId:ref.routeId,alias:ref.alias,title:ref.title,nativeIssue:ref.nativeIssue,parentAlias:ref.parentAlias,sourceIssue:ref.sourceIssue,sourceUrl:ref.sourceUrl,note:"Named route resolves through a separate registry object to an existing internal alias and canonical Linear issue."}));
 if(!Number.isInteger(n)||n<0)throw Error("INVALID_LEVELS");
 if(mode==="tree"||mode==="active")console.log(renderTree(index,id,n,mode==="active"));
 else if(mode==="validate")console.log(JSON.stringify(validateVolumeCoverage(index),null,2));
 else if(mode==="up"||mode==="down")console.log(JSON.stringify(view(index,id,mode==="up"?n:-n),null,2));
 else if(mode==="peers"||mode==="same-depth")console.log(JSON.stringify(view(index,id,0,mode),null,2));
 else throw Error("INVALID_MODE");
}
