// AUTO-RUN-RELIABILITY-01 / 674-29. Evidence validator only, not a scheduler or authorization system.
// Trust boundary: host must supply independently fetched native evidence. Never accept model-generated host flags as proof.
// Pure functions: no network, secrets, state mutation or external side effects. Run: node automation_receipt_gate.mjs --self-test
function versionKey(row) { return JSON.stringify([row.issue_id,row.version]); }

function validateRun(e) {
  // All host observations must come from independent native tool results, never model claims.
  const fail=(reason)=>({verdict:"REJECT",reason,scheduled_pass:false});
  const scope=new Set(e.scope??[]);
  const before=e.before?.checkpoint, after=e.readback?.checkpoint;
  if(!before||!e.before?.id||!e.host_read_ok) return fail("MISSING_NATIVE_READ");
  if(!Array.isArray(before.pending)||!Array.isArray(before.audited)||!Array.isArray(before.waits)) return fail("INVALID_BASE");
  if(e.requested==="NO_OP"){
    if(before.pending.length||e.discovery?.complete!==true||e.discovery?.new_count!==0||e.write_id) return fail("FALSE_NO_OP");
    return {verdict:"NO_OP",scheduled_pass:false};
  }
  if(!e.write_id||!e.readback?.id||e.readback.id!==e.write_id||e.readback.id!==e.latest_readback_id||!after) return fail("NO_INDEPENDENT_READBACK");
  if(e.before.id===e.readback.id||after.previous_checkpoint_id!==e.before.id) return fail("STALE_OR_DUPLICATE_CHECKPOINT");
  if(!after.run_id||after.run_id===before.run_id) return fail("REPLAYED_RUN");
  if(!Array.isArray(after.pending)||!Array.isArray(after.audited)||!Array.isArray(after.waits)) return fail("INVALID_CHECKPOINT");
  if(!Array.isArray(e.trace)||!e.trace.some(x=>x.ok===true&&typeof x.tool==="string"&&x.tool.includes("get_issue"))||!e.trace.some(x=>x.ok===true&&typeof x.tool==="string"&&x.tool.includes("fetch_file"))) return fail("MISSING_EXECUTION_TRACE");
  const akeys=new Set(after.audited.map(versionKey)), oldkeys=new Set(before.audited.map(versionKey));
  if(akeys.size!==after.audited.length||new Set(after.pending.map(x=>x.issue_id)).size!==after.pending.length) return fail("DUPLICATE_VERSION_OR_QUEUE");
  if([...oldkeys].some(x=>!akeys.has(x))) return fail("LOST_AUDIT_HISTORY");
  const live=[...after.pending,...after.audited,...after.waits];
  if(live.some(x=>!scope.has(x.issue_id)||!x.version)) return fail("OUT_OF_SCOPE_OR_MISSING_VERSION");
  if([...before.pending,...before.waits].some(x=>!live.some(y=>y.issue_id===x.issue_id&&y.version>=x.version))) return fail("LOST_PENDING_OR_WAIT");
  const added=after.audited.filter(x=>!oldkeys.has(versionKey(x)));
  if(added.length<1||added.length>3||added.some(x=>!x.evidence_ref||!x.result||!x.disposition)) return fail("INVALID_DELTA");
  if(after.pending.some(x=>akeys.has(versionKey(x)))) return fail("AUDITED_VERSION_STILL_PENDING");
  const t0=before.discovery_cursor?.updatedAt, t1=after.discovery_cursor?.updatedAt;
  if(!t0||!t1||t1<t0) return fail("CURSOR_REGRESSION");
  if(t1>t0&&(e.discovery?.complete!==true||after.discovery_cursor?.completed_pagination!==true||after.discovery_cursor?.inclusive_overlap!==true)) return fail("CURSOR_ADVANCED_WITHOUT_COMPLETE_DISCOVERY");
  const scheduled=e.origin==="SCHEDULED"&&typeof e.native_run_id==="string"&&e.native_run_id.length>0&&e.native_run_matches===true;
  return {verdict:"CYCLE_DONE",audited_delta:added.length,pending:after.pending.length,scheduled_pass:scheduled};
}

function recoveryAction(e) {
  if(e.stop===true||e.error==="AUTH"||e.error==="PERMISSION") return "WAIT_AUTH_OR_STOP";
  if(e.side_effect==="UNKNOWN") return "QUERY_NATIVE_SIDE_EFFECT";
  if(e.side_effect==="PRESENT") return "VERIFY_EXISTING_NO_REWRITE";
  if(e.effectful===true&&e.side_effect!=="ABSENT_VERIFIED") return "QUERY_NATIVE_SIDE_EFFECT";
  if(e.latest_parent_matches===false) return "RELOAD_CHECKPOINT";
  if((e.attempts??0)>=2) return "ISOLATE_FAILURE";
  if(["TRANSIENT","NETWORK","RATE_LIMIT"].includes(e.error)) return "BOUNDED_RETRY";
  return "DIAGNOSE_NO_BLIND_RETRY";
}

function selfTest() {
  const c=x=>JSON.parse(JSON.stringify(x));
  const p={issue_id:"674-1",version:"2026-12-01T00:00:00Z"};
  const b={run_id:"prior",pending:[p],audited:[],waits:[],discovery_cursor:{updatedAt:"2026-12-01T00:00:00Z"}};
  const a={run_id:"new",previous_checkpoint_id:"c0",pending:[],audited:[{...p,evidence_ref:"real-source-id",result:"AUDITED_SCOPE",disposition:"RESEARCH"}],waits:[],discovery_cursor:{updatedAt:"2026-12-01T00:00:00Z"}};
  const f={scope:["674-1","674-2"],host_read_ok:true,before:{id:"c0",checkpoint:b},readback:{id:"c1",checkpoint:a},latest_readback_id:"c1",write_id:"c1",trace:[{tool:"get_issue",ok:true},{tool:"fetch_file",ok:true}],discovery:{complete:true,new_count:0},origin:"INLINE"};
  const results=[];
  const check=(name,got,expected)=>results.push({name,got,expected,pass:got===expected});
  const variant=(name,mut,expected)=>{const e=c(f);mut(e);check(name,validateRun(e).reason??validateRun(e).verdict,expected)};
  check("verified inline",validateRun(f).verdict,"CYCLE_DONE");
  check("inline is not scheduled pass",validateRun(f).scheduled_pass,false);
  variant("completed but no trace",e=>{e.platform_status="completed";e.trace=[]},"MISSING_EXECUTION_TRACE");
  variant("no native read",e=>e.host_read_ok=false,"MISSING_NATIVE_READ");
  variant("missing readback",e=>e.readback=null,"NO_INDEPENDENT_READBACK");
  variant("wrong readback id",e=>e.readback.id="other","NO_INDEPENDENT_READBACK");
  variant("stale parent",e=>e.readback.checkpoint.previous_checkpoint_id="older","STALE_OR_DUPLICATE_CHECKPOINT");
  variant("duplicate run",e=>e.readback.checkpoint.run_id="prior","REPLAYED_RUN");
  variant("duplicate audit version",e=>e.readback.checkpoint.audited.push(c(a.audited[0])),"DUPLICATE_VERSION_OR_QUEUE");
  variant("lost pending",e=>e.before.checkpoint.pending.push({issue_id:"674-2",version:p.version}),"LOST_PENDING_OR_WAIT");
  variant("lost wait",e=>e.before.checkpoint.waits.push({issue_id:"674-2",version:p.version}),"LOST_PENDING_OR_WAIT");
  variant("lost audit history",e=>e.before.checkpoint.audited.push({issue_id:"674-2",version:p.version}),"LOST_AUDIT_HISTORY");
  variant("out of scope",e=>e.readback.checkpoint.pending.push({issue_id:"674-3",version:p.version}),"OUT_OF_SCOPE_OR_MISSING_VERSION");
  variant("missing evidence",e=>e.readback.checkpoint.audited[0].evidence_ref="","INVALID_DELTA");
  variant("audited still pending",e=>e.readback.checkpoint.pending=[p],"AUDITED_VERSION_STILL_PENDING");
  variant("cursor moves on incomplete pages",e=>{e.discovery.complete=false;e.readback.checkpoint.discovery_cursor.updatedAt="2026-12-02T00:00:00Z"},"CURSOR_ADVANCED_WITHOUT_COMPLETE_DISCOVERY");
  variant("false no op",e=>e.requested="NO_OP","FALSE_NO_OP");
  const noop=c(f);noop.before.checkpoint.pending=[];noop.requested="NO_OP";noop.write_id=null;check("true no op",validateRun(noop).verdict,"NO_OP");
  check("auth no retry",recoveryAction({error:"AUTH",attempts:0}),"WAIT_AUTH_OR_STOP");
  check("lost write reply query before retry",recoveryAction({effectful:true,side_effect:"UNKNOWN",error:"NETWORK"}),"QUERY_NATIVE_SIDE_EFFECT");
  check("existing write no duplicate",recoveryAction({effectful:true,side_effect:"PRESENT",error:"NETWORK"}),"VERIFY_EXISTING_NO_REWRITE");
  check("concurrent update reload",recoveryAction({side_effect:"ABSENT_VERIFIED",latest_parent_matches:false,error:"NETWORK"}),"RELOAD_CHECKPOINT");
  check("safe retry",recoveryAction({effectful:true,side_effect:"ABSENT_VERIFIED",error:"NETWORK",attempts:1}),"BOUNDED_RETRY");
  check("retry limit",recoveryAction({error:"NETWORK",attempts:2}),"ISOLATE_FAILURE");
  check("unknown failure no blind retry",recoveryAction({error:"NO_TOOL_EVIDENCE"}),"DIAGNOSE_NO_BLIND_RETRY");
  return results;
}

export { validateRun, recoveryAction, selfTest };
if (typeof process !== 'undefined' && process.argv.includes('--self-test')) { const r=selfTest(); console.log(JSON.stringify({passed:r.filter(x=>x.pass).length,total:r.length,failures:r.filter(x=>!x.pass)},null,2)); if(r.some(x=>!x.pass)) process.exitCode=1; }
