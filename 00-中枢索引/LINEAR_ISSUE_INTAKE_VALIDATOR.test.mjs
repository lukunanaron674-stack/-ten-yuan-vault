import test from 'node:test';
import assert from 'node:assert/strict';
import { selfTest, validateIntakeRecord } from './LINEAR_ISSUE_INTAKE_VALIDATOR.mjs';

test('R12 intake gate regression cases', () => {
  const results = selfTest();
  assert.equal(results.length, 11);
  assert.deepEqual(results.filter(x => !x.pass), []);
});

test('candidate root does not become dispatchable', () => {
  const result = validateIntakeRecord({
    schema_version:'linear-issue-intake/1.2', intake_id:'draft:candidate', issue_id:null,
    record_type:'CANDIDATE_ROOT', problem_status:'CANDIDATE', intake_state:'PENDING_USER_DECISION',
    dispatch_allowed:false, parent_issue:null, independent_root_reason:'这是一个独立根问题，尚无合适父问题。',
    goal:'建立独立问题登记', problem_statement:'候选问题需要先由用户确认。', source_refs:['source:chat'],
    recover_before_create:'PASS', duplicate_check:'CLEAR'
  });
  assert.equal(result.verdict, 'ALLOW_CREATE');
  assert.equal(result.dispatchAllowed, false);
});

const baseExecution={schema_version:'linear-issue-intake/1.2',intake_id:'isolated:294',record_type:'EXECUTION_TASK',problem_status:null,intake_state:'READY',execution_state:'READY',primary_problem_id:'Q-294',parent_issue:'674-294',goal:'run test',source_refs:['fixture:294'],acceptance:['readback'],ready_gate:'PASS',recover_before_create:'PASS',duplicate_check:'CLEAR',dispatch_allowed:true};
const cases=[['ready',{},'ALLOW_CREATE'],['wait',{execution_state:'WAIT'},'HOLD'],['no-run',{execution_state:'START'},'HOLD'],['duplicate',{duplicate_check:'MATCH'},'HOLD'],['existing',{issue_id:'674-294'},'EXISTING_EXECUTION_TASK'],['verified',{execution_state:'VERIFY',run_id:'run:test'},'ALLOW_CREATE'],['bad-state',{intake_state:'NONSENSE'},'HOLD'],['blank',{acceptance:[' ']},'HOLD']];

for (const [id,delta,expected] of cases) test(`intake gate: ${id}`,()=>{ const got=validateIntakeRecord({...baseExecution,...delta});assert.equal(got.verdict,expected);assert.equal(got.dispatchAllowed,expected==='ALLOW_CREATE');});
