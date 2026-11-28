async function pushHandoff(h,projectId,adapter){
  const fail=(ok,msg)=>{if(!ok)throw Error(msg)};
  fail(h?.schema==="QS_LIBTV_HANDOFF_V1"&&h.authority==="HANDOFF_NOT_NATIVE_LIBTV_SCHEMA","BAD_HANDOFF");
  fail(typeof projectId==="string"&&/^[a-zA-Z0-9_-]{1,128}$/.test(projectId),"EXPLICIT_PROJECT_REQUIRED");
  fail(typeof h.branch_id==="string"&&/^[a-zA-Z0-9_-]{1,64}$/.test(h.branch_id),"BAD_BRANCH");
  for(const method of ["getProject","ensureAsset","ensureNode","ensureEdge","readback"])fail(typeof adapter?.[method]==="function","NATIVE_ADAPTER_REQUIRED");
  const project=await adapter.getProject(projectId);
  fail(project?.id===projectId&&project.isolated===true,"ISOLATED_PROJECT_REQUIRED");
  fail(Array.isArray(h.assets)&&Array.isArray(h.nodes)&&Array.isArray(h.edges)&&h.assets.length<=500&&h.nodes.length<=1500&&h.edges.length<=3000,"BAD_HANDOFF_SIZE");
  const assetIds=new Set(),nodeIds=new Set();
  for(const a of h.assets){fail(typeof a.id==="string"&&a.id.length>0&&!assetIds.has(a.id)&&["person","social","place"].includes(a.kind),"BAD_ASSET");assetIds.add(a.id)}
  for(const n of h.nodes){fail(typeof n.id==="string"&&n.id.length>0&&!nodeIds.has(n.id)&&["text","image","video"].includes(n.kind)&&Number.isFinite(n.x)&&Number.isFinite(n.y)&&typeof n.source_event==="string"&&typeof n.text==="string","BAD_NODE");nodeIds.add(n.id)}
  const edgeIds=new Set();
  for(const e of h.edges){const key=JSON.stringify([e.from,e.to]);fail(nodeIds.has(e.from)&&nodeIds.has(e.to)&&e.from!==e.to&&!edgeIds.has(key),"BAD_EDGE");edgeIds.add(key)}
  const nativeAssets=[],nativeNodes=[],nativeEdges=[];
  // The local adapter alone resolves entity IDs to approved source files and imports them.
  // No cross-project URLs, absolute paths, guessed API fields or automatic rendering.
  for(const a of h.assets){
    const key=JSON.stringify(["qs",h.branch_id,"asset",a.id]);
    const got=await adapter.ensureAsset({project_id:projectId,key,entity_id:a.id,kind:a.kind,reference:a.asset_id?{project_id:a.project_id,asset_id:a.asset_id}:null});
    fail(got?.project_id===projectId&&typeof got.asset_id==="string"&&got.asset_id.length>0&&got.key===key,"ASSET_READBACK_MISMATCH");
    nativeAssets.push({entity_id:a.id,asset_id:got.asset_id,key});
  }
  for(const n of h.nodes){
    const key=JSON.stringify(["qs",h.branch_id,"node",n.id]);
    const got=await adapter.ensureNode({project_id:projectId,key,kind:n.kind,x:n.x,y:n.y,text:n.text,source_event:n.source_event,asset_ids:n.kind==="image"?nativeAssets.map(a=>a.asset_id):[],generate:false});
    fail(got?.project_id===projectId&&got.key===key&&got.kind===n.kind&&typeof got.node_id==="string"&&got.node_id.length>0,"NODE_READBACK_MISMATCH");
    nativeNodes.push({source_id:n.id,node_id:got.node_id,kind:n.kind,key});
  }
  for(const e of h.edges){
    const from=nativeNodes.find(n=>n.source_id===e.from).node_id,to=nativeNodes.find(n=>n.source_id===e.to).node_id;
    const key=JSON.stringify(["qs",h.branch_id,"edge",e.from,e.to]);
    const got=await adapter.ensureEdge({project_id:projectId,key,from,to});
    fail(got?.project_id===projectId&&got.key===key&&got.from===from&&got.to===to&&typeof got.edge_id==="string","EDGE_READBACK_MISMATCH");
    nativeEdges.push({key,edge_id:got.edge_id,from,to});
  }
  const rb=await adapter.readback({project_id:projectId});
  fail(rb?.project_id===projectId&&Array.isArray(rb.assets)&&Array.isArray(rb.nodes)&&Array.isArray(rb.edges),"BAD_PROJECT_READBACK");
  for(const a of nativeAssets)fail(rb.assets.some(x=>x.key===a.key&&x.asset_id===a.asset_id),"ASSET_MISSING");
  for(const n of nativeNodes)fail(rb.nodes.some(x=>x.key===n.key&&x.node_id===n.node_id&&x.kind===n.kind),"NODE_MISSING");
  for(const e of nativeEdges)fail(rb.edges.some(x=>x.key===e.key&&x.edge_id===e.edge_id&&x.from===e.from&&x.to===e.to),"EDGE_MISSING");
  return {project_id:projectId,branch_id:h.branch_id,assets:nativeAssets,nodes:nativeNodes,edges:nativeEdges,status:"ADAPTER_READBACK_MATCH",generated:false};
}
export {pushHandoff};
