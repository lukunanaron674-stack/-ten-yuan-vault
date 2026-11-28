import {pushHandoff} from './libtv-bridge.mjs';
const h={"schema":"QS_LIBTV_HANDOFF_V1","authority":"HANDOFF_NOT_NATIVE_LIBTV_SCHEMA","branch_id":"trial","assets":[{"id":"QSP-0001","kind":"person","asset_id":null},{"id":"QSPLACE-CAND-0001","kind":"place","asset_id":null}],"nodes":[{"id":"E1-text","kind":"text","x":0,"y":0,"text":"沙盒故事","source_event":"E1"},{"id":"E1-image","kind":"image","x":0,"y":270,"text":"","source_event":"E1"},{"id":"E1-video","kind":"video","x":0,"y":540,"text":"","source_event":"E1"}],"edges":[{"from":"E1-text","to":"E1-image"},{"from":"E1-image","to":"E1-video"}]};
function mockAdapter(){
const store={assets:[],nodes:[],edges:[]};let count=0;const ensure=(kind,idKey,extra)=>async x=>{let r=store[kind].find(y=>y.key===x.key);if(!r){r={project_id:x.project_id,key:x.key,[idKey]:"mock-"+(++count),...extra(x)};store[kind].push(r)}return r};return{store,getProject:async id=>({id,isolated:id==="qs-demo"}),ensureAsset:ensure("assets","asset_id",()=>({})),ensureNode:ensure("nodes","node_id",x=>({kind:x.kind,generate:x.generate,asset_ids:x.asset_ids})),ensureEdge:ensure("edges","edge_id",x=>({from:x.from,to:x.to})),readback:async({project_id})=>({project_id,...store})}}
async function tests(){
const a=mockAdapter(),checks=[];const ck=(name,b)=>{checks.push({name,pass:!!b});if(!b)throw Error(name)};const reject=async(name,f,msg)=>{let ok=false;try{await f()}catch(e){ok=e.message===msg}ck(name,ok)};
await reject("reject missing adapter",()=>pushHandoff(h,"qs-demo",{}),"NATIVE_ADAPTER_REQUIRED");
await reject("reject wrong project",()=>pushHandoff(h,"other",a),"ISOLATED_PROJECT_REQUIRED");
await reject("reject dangling edge",()=>pushHandoff({...h,edges:[{from:"fake",to:"E1-image"}]},"qs-demo",a),"BAD_EDGE");
const r=await pushHandoff(h,"qs-demo",a);
ck("two asset references",r.assets.length===2);ck("three node types",r.nodes.map(n=>n.kind).join(",")==="text,image,video");ck("two verified edges",r.edges.length===2);ck("generation disabled",a.store.nodes.every(n=>n.generate===false)&&r.generated===false);ck("asset IDs supplied to image node",a.store.nodes.find(n=>n.kind==="image").asset_ids.length===2);
const r2=await pushHandoff(h,"qs-demo",a);ck("idempotent repeat",JSON.stringify(r)===JSON.stringify(r2)&&a.store.nodes.length===3);
const b=mockAdapter();b.ensureAsset=async x=>({project_id:"other",key:x.key,asset_id:"bad"});await reject("cross-project asset rejected",()=>pushHandoff(h,"qs-demo",b),"ASSET_READBACK_MISMATCH");
const c=mockAdapter();c.readback=async({project_id})=>({project_id,assets:[],nodes:[],edges:[]});await reject("missing readback rejected",()=>pushHandoff(h,"qs-demo",c),"ASSET_MISSING");
return checks;
}
console.log(await tests());
