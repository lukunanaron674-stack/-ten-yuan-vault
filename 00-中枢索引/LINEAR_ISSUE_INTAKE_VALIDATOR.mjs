import fs from 'node:fs';
import { resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const ISSUE_ID = /^674-\d+$/;
const PROBLEM_STATES = new Set(['CANDIDATE', 'OPEN', 'VERIFY', 'BLOCKED', 'DONE', 'REJECTED']);
const RECORD_TYPES = new Set([
  'CANDIDATE_ROOT', 'CANDIDATE_SUBPROBLEM', 'FORMAL_PROBLEM', 'SUBPROBLEM', 'EXECUTION_TASK',
  'SESSION_SNAPSHOT', 'DUPLICATE_ALIAS', 'EVIDENCE_ARTIFACT'
]);
const EXECUTION_STATES = new Set(['READY', 'START', 'PROGRESS', 'VERIFY', 'WAIT']);

const text = value => typeof value === 'string' && value.trim().length > 0;
const list = value => Array.isArray(value) && value.length > 0;
const issueRef = value => value === null || value === undefined || ISSUE_ID.test(String(value));

function hold(...reasons) {
  return { verdict: 'HOLD', createAllowed: false, dispatchAllowed: false, reasons };
}

function existing(verdict, ...reasons) {
  return { verdict, createAllowed: false, dispatchAllowed: false, reasons };
}

function canCreate(record, ...reasons) {
  return {
    verdict: 'ALLOW_CREATE',
    createAllowed: true,
    dispatchAllowed: record.dispatch_allowed === true,
    issueId: record.issue_id ?? null,
    recordType: record.record_type,
    problemStatus: record.problem_status ?? null,
    reasons
  };
}

function common(record) {
  const errors = [];
  if (!record || typeof record !== 'object' || Array.isArray(record)) return ['INVALID_RECORD'];
  if (record.schema_version !== 'linear-issue-intake/1.2') errors.push('SCHEMA_VERSION_MISMATCH');
  if (!text(record.intake_id)) errors.push('INTAKE_ID_REQUIRED');
  if (!RECORD_TYPES.has(record.record_type)) errors.push('INVALID_RECORD_TYPE');
  if (!issueRef(record.issue_id)) errors.push('INVALID_ISSUE_ID');
  if (record.problem_status !== null && record.problem_status !== undefined && !PROBLEM_STATES.has(record.problem_status)) errors.push('INVALID_PROBLEM_STATUS');
  if (!text(record.intake_state)) errors.push('INTAKE_STATE_REQUIRED');
  else if (!["PENDING_TRIAGE","PENDING_USER_DECISION","LINKED","READY","START","PROGRESS","VERIFY","WAIT","ARCHIVE_PENDING","ARCHIVED","DUPLICATE_RESOLVED"].includes(record.intake_state)) errors.push('INVALID_INTAKE_STATE');
  if (typeof record.dispatch_allowed !== 'boolean') errors.push('DISPATCH_FLAG_REQUIRED');
  if (!list(record.source_refs) || !record.source_refs.every(text)) errors.push('SOURCE_REFS_REQUIRED');
  if (record.parent_issue !== null && record.parent_issue !== undefined && !ISSUE_ID.test(String(record.parent_issue))) errors.push('INVALID_PARENT_ISSUE');
  if (record.canonical_target !== null && record.canonical_target !== undefined && !ISSUE_ID.test(String(record.canonical_target))) errors.push('INVALID_CANONICAL_TARGET');
  if (record.related_to !== undefined && (!Array.isArray(record.related_to) || !record.related_to.every(x => ISSUE_ID.test(String(x))))) errors.push('INVALID_RELATED_TO');
  return errors;
}

function recoverGate(record) {
  if (record.recover_before_create !== 'PASS') return 'RECOVER_BEFORE_CREATE_NOT_PASS';
  if (record.duplicate_check !== 'CLEAR') return 'DUPLICATE_CHECK_NOT_CLEAR';
  return null;
}

export function validateIntakeRecord(record) {
  const errors = common(record);
  if (errors.length) return hold(...errors);

  switch (record.record_type) {
    case 'CANDIDATE_ROOT': {
      if (record.problem_status !== 'CANDIDATE') return hold('CANDIDATE_ROOT_MUST_HAVE_CANDIDATE_STATUS');
      if (!['PENDING_TRIAGE', 'PENDING_USER_DECISION'].includes(record.intake_state)) return hold('CANDIDATE_ROOT_INTAKE_STATE_INVALID');
      if (record.dispatch_allowed !== false) return hold('CANDIDATE_ROOT_CANNOT_DISPATCH');
      if (!text(record.independent_root_reason) || record.independent_root_reason.trim().length < 12) return hold('INDEPENDENT_ROOT_REASON_REQUIRED');
      if (!text(record.goal) || !text(record.problem_statement)) return hold('GOAL_AND_PROBLEM_STATEMENT_REQUIRED');
      if (record.parent_issue && !text(record.parent_issue)) return hold('INVALID_PARENT_ISSUE');
      const gate = recoverGate(record);
      if (gate) return hold(gate);
      if (record.issue_id) return existing('EXISTING_CANDIDATE', 'CANDIDATE_REGISTERED_NO_DISPATCH');
      return canCreate(record, 'CANDIDATE_RECORD_ONLY', 'USER_DECISION_REQUIRED_BEFORE_PROMOTION_OR_DISPATCH');
    }
    case 'CANDIDATE_SUBPROBLEM': {
      if (!text(record.problem_id) || record.problem_status !== 'CANDIDATE') return hold('CANDIDATE_SUBPROBLEM_ID_OR_STATUS_REQUIRED');
      if (!['PENDING_TRIAGE', 'PENDING_USER_DECISION'].includes(record.intake_state) || record.dispatch_allowed !== false) return hold('CANDIDATE_SUBPROBLEM_MUST_REMAIN_PENDING');
      if (!text(record.goal) || !text(record.problem_statement)) return hold('CANDIDATE_SUBPROBLEM_CONTRACT_INCOMPLETE');
      if (record.issue_id) return existing('EXISTING_CANDIDATE_SUBPROBLEM', 'WAIT_FOR_PARENT_RESOLUTION_BEFORE_PROMOTION');
      return existing('NO_ISSUE_CANDIDATE_SUBPROBLEM', 'DO_NOT_CREATE_LINEAR_ISSUE_BEFORE_FORMAL_PARENT_MAPPING');
    }
    case 'FORMAL_PROBLEM': {
      if (!text(record.problem_id) || record.problem_status !== 'OPEN') return hold('FORMAL_PROBLEM_ID_OR_STATUS_REQUIRED');
      if (!text(record.goal) || !text(record.problem_statement) || !list(record.done_condition)) return hold('FORMAL_PROBLEM_CONTRACT_INCOMPLETE');
      if (!record.parent_issue && (!text(record.independent_root_reason) || record.independent_root_reason.trim().length < 12)) return hold('PARENT_OR_INDEPENDENT_ROOT_REASON_REQUIRED');
      const gate = recoverGate(record);
      if (gate) return hold(gate);
      if (record.issue_id) return existing('EXISTING_FORMAL_PROBLEM', 'NO_DUPLICATE_CREATE');
      return canCreate(record, 'FORMAL_PROBLEM_CONTRACT_VALID');
    }
    case 'SUBPROBLEM': {
      if (!text(record.problem_id) || !text(record.primary_problem_id) || !text(record.parent_issue)) return hold('SUBPROBLEM_PARENT_AND_PRIMARY_PROBLEM_REQUIRED');
      if (record.problem_status !== 'OPEN') return hold('SUBPROBLEM_STATUS_INVALID');
      if (!text(record.goal) || !text(record.problem_statement) || !list(record.done_condition)) return hold('SUBPROBLEM_CONTRACT_INCOMPLETE');
      const gate = recoverGate(record);
      if (gate) return hold(gate);
      if (record.issue_id) return existing('EXISTING_SUBPROBLEM', 'NO_DUPLICATE_CREATE');
      return canCreate(record, 'SUBPROBLEM_PARENT_AND_ACCEPTANCE_VALID');
    }
    case 'EXECUTION_TASK': {
      if (record.problem_status !== null) return hold('EXECUTION_TASK_HAS_NO_PROBLEM_STATUS');
      if (!text(record.primary_problem_id)) return hold('PRIMARY_PROBLEM_ID_REQUIRED');
      if (!EXECUTION_STATES.has(record.execution_state)) return hold('EXECUTION_STATE_INVALID');
      if (!text(record.goal) || (!list(record.acceptance) || !record.acceptance.every(text))) return hold('EXECUTION_GOAL_AND_ACCEPTANCE_REQUIRED');
      if (['START', 'PROGRESS', 'VERIFY'].includes(record.execution_state) && !text(record.run_id)) return hold('RUN_ID_REQUIRED_FOR_STARTED_EXECUTION');
      if (record.execution_state === 'WAIT') return hold('EXECUTION_WAIT_NO_DISPATCH');
      if (record.ready_gate !== 'PASS') return hold('READY_GATE_NOT_PASS');
      const gate = recoverGate(record);
      if (gate) return hold(gate);
      if (record.issue_id) return existing('EXISTING_EXECUTION_TASK', 'NO_DUPLICATE_CREATE');
      return canCreate(record, 'EXECUTION_TASK_READY');
    }
    case 'SESSION_SNAPSHOT':
      if (record.problem_status !== null || record.dispatch_allowed !== false || !['ARCHIVE_PENDING', 'ARCHIVED'].includes(record.intake_state)) return hold('SESSION_SNAPSHOT_MUST_REMAIN_ARCHIVE_ONLY');
      return existing('NO_ISSUE_ARCHIVE_ONLY', 'NOT_A_PROBLEM_OR_EXECUTION_TASK');
    case 'DUPLICATE_ALIAS':
      if (record.problem_status !== null || record.dispatch_allowed !== false || record.intake_state !== 'DUPLICATE_RESOLVED' || !ISSUE_ID.test(String(record.canonical_target || ''))) return hold('DUPLICATE_ALIAS_CANONICAL_TARGET_REQUIRED');
      return existing('NO_ISSUE_DUPLICATE_ALIAS', 'KEEP_HISTORY_DO_NOT_DISPATCH');
    case 'EVIDENCE_ARTIFACT':
      if (record.problem_status !== null || record.dispatch_allowed !== false || !text(record.source_problem_id) || !list(record.evidence_refs)) return hold('EVIDENCE_ARTIFACT_SOURCE_AND_EVIDENCE_REQUIRED');
      return existing('NO_ISSUE_EVIDENCE_ARTIFACT', 'ATTACH_TO_CANONICAL_PROBLEM');
    default:
      return hold('UNSUPPORTED_RECORD_TYPE');
  }
}

export function selfTest() {
  const validFormal = {
    schema_version: 'linear-issue-intake/1.2', intake_id: 'draft:formal:example-1', issue_id: null,
    record_type: 'FORMAL_PROBLEM', problem_id: 'Q-EXAMPLE-1', problem_status: 'OPEN',
    intake_state: 'READY', dispatch_allowed: false, parent_issue: '674-277',
    goal: '解决一个真实且独立的问题', problem_statement: '现有系统存在可复现的独立缺陷',
    done_condition: ['可重复复现并修复', '独立验收通过'], source_refs: ['source:example'],
    recover_before_create: 'PASS', duplicate_check: 'CLEAR'
  };
  const cases = [
    ['candidate root may be registered but not dispatched', {
      schema_version:'linear-issue-intake/1.2',intake_id:'linear:674-389',issue_id:'674-389',record_type:'CANDIDATE_ROOT',problem_status:'CANDIDATE',intake_state:'PENDING_USER_DECISION',dispatch_allowed:false,parent_issue:null,related_to:['674-77','674-276'],independent_root_reason:'四端上下文互不共享，目标独立于现有系统工单。',goal:'建立多平台消息总线',problem_statement:'跨端任务交接目前依赖人工复制粘贴。',source_refs:['https://linear.app/674/issue/674-389'],recover_before_create:'PASS',duplicate_check:'CLEAR'
    }, 'EXISTING_CANDIDATE'],
    ['candidate subproblem waits for formal parent mapping', {
      schema_version:'linear-issue-intake/1.2',intake_id:'candidate-sub:SUB-03-09',issue_id:null,record_type:'CANDIDATE_SUBPROBLEM',problem_id:'SUB-03-09',problem_status:'CANDIDATE',intake_state:'PENDING_TRIAGE',dispatch_allowed:false,parent_issue:null,candidate_parent_ids:[],goal:'补齐待归并子问题',problem_statement:'已有候选答案但正式父级尚未核定。',source_refs:['source:SUB-03-09']
    }, 'NO_ISSUE_CANDIDATE_SUBPROBLEM'],
    ['session snapshot never becomes a problem', {
      schema_version:'linear-issue-intake/1.2',intake_id:'linear:674-390',issue_id:'674-390',record_type:'SESSION_SNAPSHOT',problem_status:null,intake_state:'ARCHIVE_PENDING',dispatch_allowed:false,parent_issue:null,related_to:[],source_refs:['https://linear.app/674/issue/674-390']
    }, 'NO_ISSUE_ARCHIVE_ONLY'],
    ['duplicate alias points to canonical issue', {
      schema_version:'linear-issue-intake/1.2',intake_id:'linear:674-391',issue_id:'674-391',record_type:'DUPLICATE_ALIAS',problem_status:null,intake_state:'DUPLICATE_RESOLVED',dispatch_allowed:false,parent_issue:'674-4',canonical_target:'674-4',source_refs:['https://linear.app/674/issue/674-391','https://linear.app/674/issue/674-4']
    }, 'NO_ISSUE_DUPLICATE_ALIAS'],
    ['formal problem passes recover and duplicate gates', validFormal, 'ALLOW_CREATE'],
    ['orphan formal problem is held', {...validFormal, intake_id:'draft:orphan', parent_issue:null, independent_root_reason:''}, 'HOLD'],
    ['subproblem without parent is held', {...validFormal, intake_id:'draft:sub', record_type:'SUBPROBLEM', primary_problem_id:'Q-1', parent_issue:null}, 'HOLD'],
    ['execution task without run id after start is held', {...validFormal, intake_id:'draft:exec', record_type:'EXECUTION_TASK', problem_status:null, execution_state:'PROGRESS', ready_gate:'PASS', primary_problem_id:'Q-1', acceptance:['output'], run_id:null}, 'HOLD'],
    ['formal problem without duplicate check is held', {...validFormal, intake_id:'draft:no-dup', duplicate_check:'NOT_RUN'}, 'HOLD'],
    ['execution task cannot carry problem status', {...validFormal, intake_id:'draft:exec-state', record_type:'EXECUTION_TASK', problem_status:'OPEN', execution_state:'READY', ready_gate:'PASS', primary_problem_id:'Q-1', acceptance:['output']}, 'HOLD'],
    ['invalid problem status is held', {...validFormal, intake_id:'draft:bad-state', problem_status:'In Progress'}, 'HOLD']
  ];
  return cases.map(([name, input, expected]) => {
    const result = validateIntakeRecord(input);
    const pass = result.verdict === expected;
    return { name, expected, actual: result.verdict, pass, reasons: result.reasons || [] };
  });
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const input = process.argv[2];
  if (!input || input === '--self-test') {
    const results = selfTest();
    console.log(JSON.stringify({ total: results.length, passed: results.filter(x => x.pass).length, failed: results.filter(x => !x.pass).length, results }, null, 2));
    if (results.some(x => !x.pass)) process.exitCode = 1;
  } else {
    try {
      const record = JSON.parse(fs.readFileSync(resolve(input), 'utf8'));
      const result = validateIntakeRecord(record);
      console.log(JSON.stringify(result, null, 2));
      if (result.verdict === 'HOLD') process.exitCode = 2;
    } catch (error) {
      console.error(JSON.stringify({ verdict: 'HOLD', createAllowed: false, dispatchAllowed: false, reasons: ['INPUT_READ_OR_PARSE_FAILED', String(error.message || error)] }, null, 2));
      process.exitCode = 2;
    }
  }
}
