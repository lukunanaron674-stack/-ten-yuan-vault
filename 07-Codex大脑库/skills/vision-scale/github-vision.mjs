// 674-148: pinned GitHub path hierarchy; no network/write. Use updated Git tree for live queries.
import fs from "node:fs";
import {fileURLToPath} from "node:url";
import {resolve} from "node:path";
export function hydrate(index){
 const nodes=[],byPath=new Map();
 for(let i=0;i<index.rows.length;i++){const [p,name,type]=index.rows[i];if(i===0?(p!==-1||name!==""||type!=="tree"):(p<0||p>=i||nodes[p].type!=="tree"||!name||name.includes("/")))throw Error("INVALID_ROW");
 const path=i?(nodes[p].path?nodes[p].path+"/":"")+name:"";if(byPath.has(path))throw Error("DUPLICATE_PATH");const n={id:i,parent:p,path,name,type,L:i?nodes[p].L+1:0,children:[]};nodes.push(n);byPath.set(path,n);if(i)nodes[p].children.push(i)}
 return {nodes,byPath};
}
export function gitView(index,path="",delta=0,mode="vertical"){
 const {nodes,byPath}=hydrate(index),n=byPath.get(path);if(!n)throw Error("UNKNOWN_PATH");if(!Number.isInteger(delta))throw Error("INVALID_DELTA");if(!["vertical","peers"].includes(mode)||mode==="peers"&&delta!==0)throw Error("INVALID_MODE");
 let ids=[n.id];if(mode==="peers")ids=n.parent<0?[]:nodes[n.parent].children.filter(i=>i!==n.id);else if(delta>0){for(let i=0;i<delta;i++){if(nodes[ids[0]].parent<0)return {status:"OUTSIDE_INTERNAL_FRAME",path,delta,targets:[]};ids=[nodes[ids[0]].parent]}}else if(delta<0){for(let i=0;i< -delta;i++){ids=ids.flatMap(i=>nodes[i].children);if(!ids.length)break}}
 return {status:ids.length?"OK":"NO_TARGET_IN_FRAME",repository:index.repository,commit:index.commit,path,delta,targets:ids.map(i=>{const a=nodes[i];return {path:a.path,type:a.type,L:a.L,V:n.L-a.L,child_count:a.children.length,relation:mode==="peers"?"same-parent":delta>0?"ancestor":delta<0?"descendant":"origin"}})};
}
export function textTree(index,path="",maxDepth=2,budget=80){
 const {nodes,byPath}=hydrate(index),n=byPath.get(path);if(!n)throw Error("UNKNOWN_PATH");if(!Number.isInteger(maxDepth)||maxDepth<0||!Number.isInteger(budget)||budget<1)throw Error("INVALID_LIMIT");
 const lines=[],shown=new Set();function walk(i,prefix,last,level){if(shown.size>=budget)return;const a=nodes[i];shown.add(i);lines.push((level?prefix+(last?"└─ ":"├─ "):"")+(a.name||index.repository)+" [L"+a.L+(a.type==="tree"?" · 目录":" · "+a.type)+"]");if(level>=maxDepth)return;const cs=a.children;cs.forEach((c,j)=>walk(c,level?prefix+(last?"   ":"│  "):"",j===cs.length-1,level+1))}
 walk(n.id,"",true,0);return {text:lines.join("\n"),shown:shown.size,budget_exhausted:shown.size===budget,depth_limit:maxDepth};
}
if(process.argv[1]&&resolve(process.argv[1])===fileURLToPath(import.meta.url)){
const index=JSON.parse(fs.readFileSync(new URL("./GitHub视野索引.json",import.meta.url),"utf8"));
const [path="",mode="tree",amount="1"]=process.argv.slice(2);const n=Number(amount);
if(!Number.isInteger(n)||n<0)throw Error("INVALID_AMOUNT");
if(mode==="tree")console.log(textTree(index,path,n,200).text);else if(mode==="up"||mode==="down"||mode==="peers")console.log(JSON.stringify(gitView(index,path,mode==="up"?n:mode==="down"?-n:0,mode==="peers"?"peers":"vertical"),null,2));else throw Error("INVALID_MODE");
}
