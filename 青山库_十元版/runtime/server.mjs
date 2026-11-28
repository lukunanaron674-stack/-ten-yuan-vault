import http from "node:http";
import fs from "node:fs";
import path from "node:path";
import {randomUUID} from "node:crypto";
import {registry,match,makeWorld,enqueue,advance,extractStory,exportVisual,registerFeedback} from "./engine.mjs";
const read=p=>JSON.parse(fs.readFileSync(new URL(p,import.meta.url),"utf8"));
const data=read("../青山十元数据.json"),rules=read("./rules.json").rules,fixture=read("./fixture.json"),reg=registry(data);
const token=process.env.QS_AI_LOCAL_TOKEN;
const stateDir=process.env.QS_STATE_DIR;
if(!token||!stateDir)throw Error("Set QS_AI_LOCAL_TOKEN and QS_STATE_DIR (outside source Vault)");
fs.mkdirSync(stateDir,{recursive:true});
const branchPath=id=>{if(!/^[a-zA-Z0-9_-]{1,64}$/.test(id)||id==="canon")throw Error("BAD_BRANCH");return path.join(stateDir,id+".json")};
const load=id=>JSON.parse(fs.readFileSync(branchPath(id),"utf8"));
function save(w,create=false){const p=branchPath(w.branch_id);if(create&&fs.existsSync(p))throw Error("BRANCH_EXISTS");const tmp=p+"."+randomUUID()+".tmp";try{fs.writeFileSync(tmp,JSON.stringify(w,null,2),{flag:"wx"});fs.renameSync(tmp,p)}finally{if(fs.existsSync(tmp))fs.unlinkSync(tmp)}}
const known=id=>typeof id==="string"&&Object.hasOwn(reg,id);
const list=()=>Object.values(reg).map(e=>({id:e.id,name:e.name,kind:e.kind,tenyuan:e.ty_overlay||null}));
function validateContext(ctx,w){if(!ctx||!Array.isArray(ctx.source_ids)||!ctx.source_ids.length||!ctx.source_ids.every(id=>known(id)||w?.history.some(e=>e.id===id)))throw Error("BAD_SOURCE_IDS");return ctx}
const aiUrl="http://127.0.0.1:"+Number(process.env.QS_AI_PORT||8871)+"/v1/ai/run";
let busy=false;
const srv=http.createServer(async(req,res)=>{
const send=(code,obj)=>{res.writeHead(code,{"Content-Type":"application/json; charset=utf-8","Cache-Control":"no-store"});res.end(JSON.stringify(obj))};
if(req.headers.authorization!=="Bearer "+token)return send(401,{error:"UNAUTHORIZED"});
if(req.method==="GET"&&req.url==="/health")return send(200,{status:"READY",objects:Object.keys(reg).length,rules:rules.length,authority:"SANDBOX_ONLY"});
if(req.method==="GET"&&req.url==="/v1/entities")return send(200,list());
if(req.method==="GET"&&req.url==="/v1/branches")return send(200,fs.readdirSync(stateDir).filter(x=>/^[a-zA-Z0-9_-]{1,64}\.json$/.test(x)).map(x=>x.slice(0,-5)));
if(req.method!=="POST")return send(404,{error:"NOT_FOUND"});
if(busy)return send(429,{error:"BUSY"});busy=true;
try{
let chunks=[],size=0;for await(const c of req){size+=c.length;if(size>512000)return send(413,{error:"BODY_TOO_LARGE"});chunks.push(c)}
const b=JSON.parse(Buffer.concat(chunks).toString("utf8"));let out;
switch(req.url){
case "/v1/branch/create":{const w=makeWorld(reg,b.branch_id,b.initial||{});save(w,true);out=w;break}
case "/v1/branch/demo":{const w=makeWorld(reg,b.branch_id,fixture.initial);for(const e of fixture.events)enqueue(reg,rules,w,{...e,branch_id:b.branch_id});enqueue(reg,rules,w,{...fixture.events[2],branch_id:b.branch_id,id:"E4",requires_knowledge:["never"],deadline:4});save(w,true);out=w;break}
case "/v1/branch/read":out=load(b.branch_id);break;
case "/v1/relation/match":if(!known(b.source_id)||!known(b.target_id))throw Error("BAD_ENDPOINT");out=match(reg,rules,b.source_id,b.target_id,b.from,b.to);break;
case "/v1/event/enqueue":{const w=load(b.branch_id);if(b.confirm_sandbox!==true)throw Error("CONFIRM_SANDBOX_REQUIRED");if(!known(b.event?.source_id)||!known(b.event?.target_id)||!known(b.event?.place_id))throw Error("BAD_ENDPOINT");enqueue(reg,rules,w,b.event);save(w);out=w;break}
case "/v1/feedback/register":{const w=load(b.branch_id);if(b.confirm_sandbox!==true)throw Error("CONFIRM_SANDBOX_REQUIRED");registerFeedback(reg,rules,w,b.plan);save(w);out=w;break}
case "/v1/clock/advance":{const w=load(b.branch_id);advance(w,b.to,reg,rules);save(w);out=w;break}
case "/v1/story/extract":out=extractStory(load(b.branch_id),reg,b.query);break;
case "/v1/visual/export":{const w=load(b.branch_id);out=exportVisual(extractStory(w,reg,b.query),reg,w);const bindings=w.assets||{};out.assets=out.assets.map(a=>({...a,...(bindings[a.id]||{})}));break}
case "/v1/asset/bind":{const w=load(b.branch_id);if(!known(b.entity_id)||!["project_id","asset_id"].every(k=>typeof b[k]==="string"&&/^[a-zA-Z0-9_-]{1,128}$/.test(b[k])))throw Error("BAD_ASSET_BINDING");w.assets??={};w.assets[b.entity_id]={project_id:b.project_id,asset_id:b.asset_id,reference_status:"USER_BOUND_WAIT_NATIVE_VERIFY"};save(w);out=w.assets;break}
case "/v1/ai/run":{const w=b.branch_id?load(b.branch_id):null;const context=validateContext(b.context,w);const supplied={...context,relation_rules:rules,registry_revision:data.schema};const upstream=await fetch(aiUrl,{method:"POST",headers:{"Content-Type":"application/json",Authorization:"Bearer "+token},body:JSON.stringify({...b,context:supplied}),signal:AbortSignal.timeout(130000)});out=await upstream.json();if(!upstream.ok)return send(upstream.status,out);break}
default:return send(404,{error:"NOT_FOUND"});
}send(200,out);
}catch(e){const msg=String(e.message||"");send(400,{error:/^[A-Z0-9_]+$/.test(msg)?msg:"REQUEST_FAILED",commit_allowed:false})}finally{busy=false}
});
srv.listen(Number(process.env.QS_RUNTIME_PORT||8872),"127.0.0.1",()=>console.log("Qingshan sandbox runtime ready"));
