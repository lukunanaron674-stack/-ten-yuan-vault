'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');

const {
  normalizeConversationSnapshot,
  upsertConversationSnapshot,
  listPendingLinear,
  classifyConversation,
  linkConversationToLinear
} = require('./conversation-ledger');

const ID = '11111111-1111-4111-8111-111111111111';
const URL = 'https://chatgpt.com/c/' + ID;

function snapshot(messages, extra = {}) {
  return {
    conversationId: ID,
    url: URL,
    title: '对话归档测试',
    source: 'chatgpt-web',
    capturedAt: '2026-12-10T00:00:00.000Z',
    messages,
    ...extra
  };
}

function tempArchive() {
  return fs.mkdtempSync(path.join(os.tmpdir(), 'conversation-ledger-'));
}

test('normalizes a ChatGPT conversation with stable identity', () => {
  const value = normalizeConversationSnapshot(snapshot([
    { id: 'u1', role: 'user', text: '请登记这项研究', domIndex: 0 },
    { id: 'a1', role: 'assistant', text: '已识别目标', domIndex: 1 }
  ]));
  assert.equal(value.conversationId, ID);
  assert.equal(value.url, URL);
  assert.equal(value.messages.length, 2);
  assert.equal(value.messages[0].id, 'user:u1');
  assert.equal(value.coverage, 'rendered_dom_not_verified_complete');
});

test('rejects foreign origins and mismatched conversation URLs', () => {
  assert.throws(() => normalizeConversationSnapshot(snapshot([], {
    url: 'https://example.com/c/' + ID
  })), /UNTRUSTED_CONVERSATION_ORIGIN/);
  assert.throws(() => normalizeConversationSnapshot(snapshot([], {
    url: 'https://chatgpt.com/c/22222222-2222-4222-8222-222222222222'
  })), /CONVERSATION_URL_ID_MISMATCH/);
});

test('creates one stable archive and duplicate snapshots are idempotent', () => {
  const archiveRoot = tempArchive();
  const input = snapshot([
    { id: 'u1', role: 'user', text: '第一条', domIndex: 0 },
    { id: 'a1', role: 'assistant', text: '第二条', domIndex: 1 }
  ]);
  const first = upsertConversationSnapshot({ archiveRoot, body: input });
  const second = upsertConversationSnapshot({ archiveRoot, body: input });

  assert.equal(first.changed, true);
  assert.equal(second.changed, false);
  assert.equal(first.archivePath, 'chat-' + ID + '.md');
  assert.equal(fs.existsSync(path.join(archiveRoot, first.archivePath)), true);
  assert.equal(fs.existsSync(path.join(archiveRoot, '_ledger', ID + '.json')), true);

  const markdown = fs.readFileSync(path.join(archiveRoot, first.archivePath), 'utf8');
  assert.match(markdown, /conversation_id:/);
  assert.match(markdown, /第一条/);
  assert.match(markdown, /第二条/);
});

test('incremental partial snapshots never discard earlier captured messages', () => {
  const archiveRoot = tempArchive();
  upsertConversationSnapshot({
    archiveRoot,
    body: snapshot([
      { id: 'u1', role: 'user', text: '历史消息', domIndex: 0 },
      { id: 'a1', role: 'assistant', text: '最新回复', domIndex: 1 }
    ])
  });

  const result = upsertConversationSnapshot({
    archiveRoot,
    body: snapshot([
      { id: 'a1', role: 'assistant', text: '最新回复', domIndex: 0 }
    ], { capturedAt: '2026-12-10T00:00:10.000Z' })
  });

  const ledger = JSON.parse(fs.readFileSync(path.join(archiveRoot, '_ledger', ID + '.json'), 'utf8'));
  assert.equal(result.messageCount, 2);
  assert.equal(Object.keys(ledger.messages).length, 2);
  assert.equal(ledger.messages['user:u1'].text, '历史消息');
  assert.equal(ledger.messages['assistant:a1'].text, '最新回复');
});

test('edited messages preserve the previous text as a revision', () => {
  const archiveRoot = tempArchive();
  upsertConversationSnapshot({
    archiveRoot,
    body: snapshot([{ id: 'u1', role: 'user', text: '旧版本', domIndex: 0 }])
  });
  upsertConversationSnapshot({
    archiveRoot,
    body: snapshot([{ id: 'u1', role: 'user', text: '新版本', domIndex: 0 }], {
      capturedAt: '2026-12-10T00:00:20.000Z'
    })
  });

  const ledger = JSON.parse(fs.readFileSync(path.join(archiveRoot, '_ledger', ID + '.json'), 'utf8'));
  const message = ledger.messages['user:u1'];
  assert.equal(message.text, '新版本');
  assert.equal(message.revisions.length, 1);
  assert.equal(message.revisions[0].text, '旧版本');
});

test('new conversations enter the Linear routing queue until verified', () => {
  const archiveRoot = tempArchive();
  upsertConversationSnapshot({
    archiveRoot,
    body: snapshot([{ id: 'u1', role: 'user', text: '需要归属的对话', domIndex: 0 }])
  });

  const pending = listPendingLinear({ archiveRoot });
  assert.equal(pending.length, 1);
  assert.equal(pending[0].conversationId, ID);
  assert.equal(pending[0].linearStatus, 'PENDING_TRIAGE');
});

test('Linear linkage requires an exact native issue and matching URL', () => {
  const archiveRoot = tempArchive();
  upsertConversationSnapshot({
    archiveRoot,
    body: snapshot([{ id: 'u1', role: 'user', text: '这段对话归入77', domIndex: 0 }])
  });

  assert.throws(() => linkConversationToLinear({
    archiveRoot,
    conversationId: ID,
    issueId: '674-77',
    issueUrl: 'https://linear.app/674/issue/674-78'
  }), /LINEAR_ISSUE_URL_MISMATCH/);

  const linked = linkConversationToLinear({
    archiveRoot,
    conversationId: ID,
    issueId: '674-77',
    issueUrl: 'https://linear.app/674/issue/674-77/conversation-ledger',
    method: 'reviewed',
    verifiedBy: 'Linear-connected-agent'
  });
  assert.equal(linked.linearStatus, 'LINKED');
  assert.equal(listPendingLinear({ archiveRoot }).length, 0);

  const markdown = fs.readFileSync(path.join(archiveRoot, linked.archivePath), 'utf8');
  assert.match(markdown, /linear_status: "LINKED"/);
  assert.match(markdown, /674-77/);
});

test('rejects empty snapshots instead of creating blank archive records', () => {
  assert.throws(() => normalizeConversationSnapshot(snapshot([])), /EMPTY_CONVERSATION_SNAPSHOT/);
});

test('low-value conversations stay archived but leave the Linear routing queue', () => {
  const archiveRoot = tempArchive();
  upsertConversationSnapshot({
    archiveRoot,
    body: snapshot([{ id: 'u1', role: 'user', text: '只是简单确认', domIndex: 0 }])
  });
  assert.equal(listPendingLinear({ archiveRoot }).length, 1);

  const result = classifyConversation({
    archiveRoot,
    conversationId: ID,
    disposition: 'LOW_VALUE_ARCHIVE_ONLY',
    reason: '只有简单确认，没有新问题、决策或成果',
    verifiedBy: 'conversation-triage-worker'
  });
  assert.equal(result.disposition, 'LOW_VALUE_ARCHIVE_ONLY');
  assert.equal(listPendingLinear({ archiveRoot }).length, 0);

  const markdown = fs.readFileSync(path.join(archiveRoot, result.archivePath), 'utf8');
  assert.match(markdown, /linear_status: "LOW_VALUE_ARCHIVE_ONLY"/);
  assert.match(markdown, /只是简单确认/);
});

test('new content after Linear linkage reopens sync without changing the primary issue', () => {
  const archiveRoot = tempArchive();
  upsertConversationSnapshot({
    archiveRoot,
    body: snapshot([{ id: 'u1', role: 'user', text: '原始问题', domIndex: 0 }])
  });
  linkConversationToLinear({
    archiveRoot,
    conversationId: ID,
    issueId: '674-77',
    issueUrl: 'https://linear.app/674/issue/674-77/conversation-ledger'
  });

  upsertConversationSnapshot({
    archiveRoot,
    body: snapshot([
      { id: 'u1', role: 'user', text: '原始问题', domIndex: 0 },
      { id: 'a1', role: 'assistant', text: '新增的有效结论', domIndex: 1 }
    ], { capturedAt: '2026-12-10T00:00:30.000Z' })
  });

  const pending = listPendingLinear({ archiveRoot });
  assert.equal(pending.length, 1);
  assert.equal(pending[0].linearStatus, 'NEEDS_SYNC');
  assert.equal(pending[0].linearIssueId, '674-77');
  assert.throws(() => linkConversationToLinear({
    archiveRoot,
    conversationId: ID,
    issueId: '674-78',
    issueUrl: 'https://linear.app/674/issue/674-78'
  }), /PRIMARY_ISSUE_CONFLICT/);

  const resynced = linkConversationToLinear({
    archiveRoot,
    conversationId: ID,
    issueId: '674-77',
    issueUrl: 'https://linear.app/674/issue/674-77/conversation-ledger'
  });
  assert.equal(resynced.linearStatus, 'LINKED');
  assert.equal(listPendingLinear({ archiveRoot }).length, 0);
});

test('new content after archive-only classification reopens triage', () => {
  const archiveRoot = tempArchive();
  upsertConversationSnapshot({
    archiveRoot,
    body: snapshot([{ id: 'u1', role: 'user', text: '简单确认', domIndex: 0 }])
  });
  classifyConversation({
    archiveRoot,
    conversationId: ID,
    disposition: 'LOW_VALUE_ARCHIVE_ONLY',
    reason: '没有新问题或成果'
  });
  upsertConversationSnapshot({
    archiveRoot,
    body: snapshot([
      { id: 'u1', role: 'user', text: '简单确认', domIndex: 0 },
      { id: 'a1', role: 'assistant', text: '新增的研究结论', domIndex: 1 }
    ], { capturedAt: '2026-12-10T00:00:40.000Z' })
  });
  const pending = listPendingLinear({ archiveRoot });
  assert.equal(pending.length, 1);
  assert.equal(pending[0].linearStatus, 'PENDING_TRIAGE');
});
