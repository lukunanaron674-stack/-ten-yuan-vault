// 674-148 — read-only issue view projection; no mutation or network.
// Run: node issue-vision.mjs <issue-id|WORKSPACE> [tree|active|up|down|peers|same-depth] [levels]
import fs from "node:fs";
import { fileURLToPath } from "node:url";
import { resolve } from "node:path";
export function view(index,origin,delta=0,mode="vertical"){
 const m=index.issues,n=origin==="WORKSPACE"?{L:0,ancestors:[],children:index.roots,parent:null,id:"WORKSPACE"}:m[origin];
 if(!n)throw Error("UNKNOWN_ORIGIN");
 if(!Number.isInteger(delta))throw Error("INVALID_DELTA");
 if(!["vertical","peers","same-depth"].includes(mode))throw Error("INVALID_MODE");
 if(mode!=="vertical"&&delta!==0)throw Error("HORIZONTAL_REQUIRES_V0");
 const node=id=>id==="WORKSPACE"?{id,title:"674 工单工作区（虚拟根）",L:0,V:n.L,scale:index.scale?.workspace??null,levels:index.scale?.levels??null}:({id,title:m[id].title,L:m[id].L,V:n.L-m[id].L,status:m[id].status,archived:!!m[id].archived_at,parent:m[id].parent,project:m[id].project,scale:m[id].scale??null});
 let ids=[];
 if(mode==="peers"){ids=origin==="WORKSPACE"?[]:(n.parent?m[n.parent].children:index.roots).filter(id=>id!==origin)}
 else if(mode==="same-depth"){ids=Object.values(m).filter(x=>x.L===n.L&&x.id!==origin).map(x=>x.id)}
 else if(delta===0)ids=[origin];
 else if(delta>0){const target=n.L-delta;if(target<0)return {status:"OUTSIDE_INTERNAL_FRAME",origin,delta,reason:"use external V exploration or redefine frame; do not invent parent"};ids=[target===0?"WORKSPACE":n.ancestors[target-1]]}
 else {let frontier=[origin];for(let i=0;i< -delta;i++){frontier=frontier.flatMap(id=>id==="WORKSPACE"?index.roots:m[id].children);if(!frontier.length)break}ids=frontier}
 return {status:ids.length?"OK":"NO_TARGET_IN_FRAME",origin,delta,mode,targets:ids.map(node)};
}
export function renderTree(index,origin="WORKSPACE",maxDepth=Infinity,activeOnly=false){
 const m=index.issues;if(origin!=="WORKSPACE"&&!m[origin])throw Error("UNKNOWN_ORIGIN");
 if(!(maxDepth===Infinity||Number.isInteger(maxDepth)&&maxDepth>=0))throw Error("INVALID_DEPTH");
 const active=x=>!x.archived_at&&["In Progress","Todo","Backlog","Triage","Blocked"].includes(x.status);
 function visible(id){return !activeOnly||active(m[id])||m[id].children.some(visible)}
 const lines=[];const label=id=>id==="WORKSPACE"?"674｜工单工作区（虚拟根 L0）"+(index.scale?.workspace?` [Z≈${index.scale.workspace.Z}（候选）]`:""):id+"｜"+m[id].title+" [L"+m[id].L+" · "+m[id].status+(m[id].archived_at?" · 归档":"")+"]"+(activeOnly&&!active(m[id])?"（保留路径）":"")+(m[id].scale?` [Z≈${m[id].scale.Z}${m[id].scale.confidence==="low"?"?":""} · W=${m[id].scale.W??"待核"} · D=${m[id].scale.D??"待核"}]`:"");
 function walk(id,prefix,last,level){lines.push((level?prefix+(last?"└─ ":"├─ "):"")+label(id));if(level>=maxDepth)return;const ids=(id==="WORKSPACE"?index.roots:m[id].children).filter(visible);ids.forEach((c,i)=>walk(c,level?prefix+(last?"   ":"│  "):"",i===ids.length-1,level+1))}
 walk(origin,"",true,0);return lines.join("\n");
}
if(process.argv[1] && resolve(process.argv[1])===fileURLToPath(import.meta.url)){
 const index=JSON.parse(fs.readFileSync(new URL("./工单视野索引.json",import.meta.url),"utf8"));
 const [origin="WORKSPACE",mode="tree",amount="3"]=process.argv.slice(2);
 const id=/^\d+$/.test(origin)?"674-"+origin:origin;
 const n=Number(amount);
 if(!Number.isInteger(n)||n<0)throw Error("INVALID_LEVELS");
 if(mode==="tree"||mode==="active")console.log(renderTree(index,id,n,mode==="active"));
 else if(mode==="up"||mode==="down")console.log(JSON.stringify(view(index,id,mode==="up"?n:-n),null,2));
 else if(mode==="peers"||mode==="same-depth")console.log(JSON.stringify(view(index,id,0,mode),null,2));
 else throw Error("INVALID_MODE");
}
