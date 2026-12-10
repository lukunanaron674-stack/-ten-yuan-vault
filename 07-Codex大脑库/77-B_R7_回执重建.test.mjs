// R7: reconstruction from independently read Linear receipts and pinned Git blobs.
// This is NOT an archived multi-Chat transcript, automatic extraction or blind model test.
import assert from 'node:assert/strict';
import {resumeTask,assembleContext} from './77-B_恢复与装配候选.mjs';
const binding={workspace_id:"674",internal_alias:"77-B",native_issue_id:"674-77",project_id:"77-B",verified:true};
const oldId="68740016-f274-46c4-b6ac-f7e048b7e2d1",newId="941180a3-d498-41c7-87c1-ddb8a46c3700";
const oldHash="e0a37dd6b3ee294afe443d82527c6480597dd6dd",moduleHash="42d143b49e1a2c84828aff14986b1dc249498611",testHash="3211d1a4b99438f132650046ce74f1b3e9a8bbd1";
const refs=id=>[{source_type:"linear_comment",observed_at:"2026-12-10T04:32:50Z",locator:{linear_issue_id:"674-77",linear_comment_id:id,uri:"https://linear.app/674/issue/674-77#comment-"+id}}];
function cp(id,seq,parent,done,next,action,revisions){
 const record_id="RECON-"+id;
 const milestones=[4,5,6,7,8].map(n=>({milestone_id:"R"+n,title:"R"+n,status:n<=done?"DONE":"NOT_STARTED",depends_on:n===4?[]:["R"+(n-1)]}));
 return {binding,seq,parent_id:parent,source_revision:id,next_milestone_id:next,artifact_revisions:revisions,dependency_revisions:{},record:{schema_version:"77B/0.1",record_id,record_type:"task_checkpoint",status:"ACTIVE",created_at:"2026-12-10T04:32:50Z",updated_at:"2026-12-10T04:32:50Z",scope:{workspace_id:"674",project_id:"77-B",task_alias:"77-B",linear_issue_id:"674-77"},provenance:{producer:"ASSISTANT",source_refs:refs(id),derived_from_record_ids:[]},payload:{task_ref:{native_issue_id:"674-77",internal_alias:"77-B"},goal:"长期认知上下文系统",scope_summary:"设计与隔离候选；生产未验收",acceptance_criteria:["真实来源回读","不把候选测试当生产验收"],checkpoint_status:"IN_PROGRESS",milestones,dependencies:[],completed_artifacts:Object.keys(revisions),blockers:[],next_action:action,last_verified_at:"2026-12-10T04:32:50Z"}}};
}
const a=cp(oldId,1,null,4,"R5","R5 Task Checkpoint",{R4:oldHash});
const b=cp(newId,2,a.record.record_id,6,"R7","取得两个真实 Chat 原始锚点并回放；缺源保持 UNKNOWN",{R4:oldHash,MODULE:moduleHash,TEST:testHash});
const current={binding,verified:true,revision:newId,head_record_id:b.record.record_id};
const verifiedArtifacts=Object.fromEntries(Object.entries(b.artifact_revisions).map(([k,v])=>[k,{verified:true,revision:v}]));
const input={binding,snapshots:[a,b],current,verifiedArtifacts,dependencyStates:{}};
const resumed=resumeTask(input);
assert.equal(resumed.status,"RESUME");
assert.equal(resumed.next_milestone,"R7");
assert.match(resumed.scope,/生产未验收/);
assert.deepEqual(resumed.completed_artifacts,["R4","MODULE","TEST"]);
assert.equal(resumeTask({...input,snapshots:[a]}).status,"HOLD");
assert.equal(resumeTask({...input,verifiedArtifacts:{...verifiedArtifacts,MODULE:{verified:true,revision:"changed"}}}).reason,"ARTIFACT_RECHECK_REQUIRED");
assert.equal(resumeTask({...input,binding:{...binding,internal_alias:"77-A"}}).status,"HOLD");
const candidate=record=>({record,tier:"CTX-1",relevance:1,text:"placeholder",estimated_tokens:150,readback_verified:true});
const bundle=assembleContext({binding,focusId:"R7",query:"继续77-B",budget:6000,candidates:[candidate(a.record),candidate(b.record)],requiredIds:[b.record.record_id],resume:resumed,now:"2026-12-10T04:32:50Z"});
assert.equal(bundle.status,"ASSEMBLED_CANDIDATE");
assert.deepEqual(bundle.context.included_refs,[b.record.record_id]);
assert.equal(bundle.context.token_budget.actual_tokens,null);
console.log(JSON.stringify({status:"PASS_RECEIPT_RECONSTRUCTION",assertions:10,next:resumed.next_action,limitations:["manually reconstructed checkpoints","no real Chat archive or original message IDs","no independent model blind test","no tokenizer measurement"]},null,2));
