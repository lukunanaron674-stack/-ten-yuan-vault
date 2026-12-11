import test from 'node:test';
import assert from 'node:assert/strict';
import { selfTest, validateIntakeRecord } from './LINEAR_ISSUE_INTAKE_VALIDATOR.mjs';

test('R12 intake gate regression cases', () => {
  const results = selfTest();
  assert.equal(results.length, 10);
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
