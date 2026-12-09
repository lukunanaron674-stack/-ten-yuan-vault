'use strict';

const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');

const CHATGPT_HOSTS = new Set(['chatgpt.com', 'chat.openai.com']);
const MAX_MESSAGES = 5000;
const MAX_MESSAGE_CHARS = 500000;
const MAX_TOTAL_CHARS = 20 * 1024 * 1024;
const MAX_SNAPSHOTS = 200;

function sha256(value) {
  return crypto.createHash('sha256').update(String(value), 'utf8').digest('hex');
}

function safeText(value, max = 2000) {
  return String(value == null ? '' : value).replace(/\u0000/g, '').slice(0, max);
}

function normalizeConversationSnapshot(input) {
  if (!input || typeof input !== 'object' || Array.isArray(input)) {
    throw new Error('INVALID_SNAPSHOT');
  }

  const conversationId = safeText(input.conversationId, 80).toLowerCase();
  if (!/^[a-f0-9]{8}-[a-f0-9]{4}-[1-8][a-f0-9]{3}-[89ab][a-f0-9]{3}-[a-f0-9]{12}$/.test(conversationId)) {
    throw new Error('INVALID_CONVERSATION_ID');
  }

  let parsedUrl;
  try {
    parsedUrl = new URL(String(input.url || ''));
  } catch {
    throw new Error('INVALID_CONVERSATION_URL');
  }
  if (parsedUrl.protocol !== 'https:' || !CHATGPT_HOSTS.has(parsedUrl.hostname.toLowerCase())) {
    throw new Error('UNTRUSTED_CONVERSATION_ORIGIN');
  }
  const urlMatch = parsedUrl.pathname.match(/^\/c\/([a-f0-9-]{36})(?:\/|$)/i);
  if (!urlMatch || urlMatch[1].toLowerCase() !== conversationId) {
    throw new Error('CONVERSATION_URL_ID_MISMATCH');
  }

  if (!Array.isArray(input.messages) || input.messages.length > MAX_MESSAGES) {
    throw new Error('INVALID_MESSAGES');
  }

  const seen = new Set();
  const messages = [];
  let totalChars = 0;
  for (let index = 0; index < input.messages.length; index += 1) {
    const raw = input.messages[index];
    if (!raw || typeof raw !== 'object' || Array.isArray(raw)) continue;
    const role = String(raw.role || '').toLowerCase();
    if (role !== 'user' && role !== 'assistant') continue;
    const text = safeText(raw.text, MAX_MESSAGE_CHARS).trim();
    if (!text) continue;
    totalChars += text.length;
    if (totalChars > MAX_TOTAL_CHARS) throw new Error('CONVERSATION_SNAPSHOT_TOO_LARGE');

    const rawId = safeText(raw.id, 240).trim();
    const id = role + ':' + (rawId || ('fallback-' + index + '-' + sha256(text).slice(0, 16)));
    if (seen.has(id)) continue;
    seen.add(id);

    const attachments = Array.isArray(raw.attachments)
      ? raw.attachments.map(item => safeText(item, 300).trim()).filter(Boolean).slice(0, 30)
      : [];
    messages.push({
      id,
      role,
      text,
      domIndex: Number.isInteger(raw.domIndex) && raw.domIndex >= 0 ? raw.domIndex : index,
      attachments,
      contentHash: sha256(text)
    });
  }

  if (!messages.length) throw new Error('EMPTY_CONVERSATION_SNAPSHOT');

  const capturedAtRaw = safeText(input.capturedAt, 80);
  const capturedAt = Number.isFinite(Date.parse(capturedAtRaw))
    ? new Date(capturedAtRaw).toISOString()
    : new Date().toISOString();

  const canonicalUrl = parsedUrl.origin + parsedUrl.pathname;
  const title = safeText(input.title || '未命名对话', 500).replace(/[\r\n]+/g, ' ').trim() || '未命名对话';
  const source = safeText(input.source || 'chatgpt-web', 80);
  const coverage = 'rendered_dom_not_verified_complete';
  const snapshotHash = sha256(JSON.stringify({
    conversationId,
    canonicalUrl,
    title,
    messages: messages.map(message => [message.id, message.contentHash, message.domIndex, message.attachments])
  }));

  return {
    conversationId,
    url: canonicalUrl,
    title,
    source,
    capturedAt,
    coverage,
    messages,
    snapshotHash
  };
}

function clone(value) {
  return JSON.parse(JSON.stringify(value));
}

function mergeConversation(previous, snapshot) {
  const record = previous && typeof previous === 'object'
    ? clone(previous)
    : {
        schemaVersion: '1.0',
        conversationId: snapshot.conversationId,
        source: snapshot.source,
        url: snapshot.url,
        title: snapshot.title,
        firstSeenAt: snapshot.capturedAt,
        lastSeenAt: snapshot.capturedAt,
        coverage: snapshot.coverage,
        messages: {},
        snapshots: [],
        linear: { status: 'PENDING_TRIAGE', issueId: null, issueUrl: null }
      };

  record.source = snapshot.source || record.source;
  record.url = snapshot.url;
  record.title = snapshot.title || record.title;
  record.lastSeenAt = snapshot.capturedAt;
  record.coverage = snapshot.coverage;
  record.messages = record.messages || {};
  const previousLastHash = previous?.snapshots?.[previous.snapshots.length - 1]?.hash || null;
  const snapshotChanged = !previous || previousLastHash !== snapshot.snapshotHash;

  for (const message of snapshot.messages) {
    const existing = record.messages[message.id];
    if (!existing) {
      record.messages[message.id] = {
        ...message,
        firstSeenAt: snapshot.capturedAt,
        lastSeenAt: snapshot.capturedAt,
        revisions: []
      };
      continue;
    }

    const previousSeenAt = existing.lastSeenAt;
    existing.lastSeenAt = snapshot.capturedAt;
    existing.lastSeenIndex = message.domIndex;
    existing.attachments = message.attachments;
    if (existing.contentHash !== message.contentHash) {
      existing.revisions = Array.isArray(existing.revisions) ? existing.revisions : [];
      existing.revisions.push({
        text: existing.text,
        contentHash: existing.contentHash,
        capturedAt: previousSeenAt || snapshot.capturedAt
      });
      existing.text = message.text;
      existing.contentHash = message.contentHash;
      existing.revisionCount = Number(existing.revisionCount || 0) + 1;
    }
    existing.domIndex = message.domIndex;
  }

  record.snapshots = Array.isArray(record.snapshots) ? record.snapshots : [];
  const lastSnapshot = record.snapshots[record.snapshots.length - 1];
  if (!lastSnapshot || lastSnapshot.hash !== snapshot.snapshotHash) {
    record.snapshots.push({
      hash: snapshot.snapshotHash,
      capturedAt: snapshot.capturedAt,
      messageIds: snapshot.messages.map(message => message.id),
      renderedMessageCount: snapshot.messages.length,
      coverage: snapshot.coverage
    });
    if (record.snapshots.length > MAX_SNAPSHOTS) {
      record.snapshots = record.snapshots.slice(-MAX_SNAPSHOTS);
    }
  }

  if (previous && snapshotChanged) {
    const priorLinear = previous.linear || {};
    if (priorLinear.status === 'LINKED' || priorLinear.status === 'NEEDS_SYNC') {
      record.linear = {
        ...priorLinear,
        status: 'NEEDS_SYNC',
        reason: 'New conversation content captured after the previous Linear sync'
      };
    } else if (priorLinear.status === 'LOW_VALUE_ARCHIVE_ONLY') {
      record.linear = {
        status: 'PENDING_TRIAGE',
        issueId: null,
        issueUrl: null,
        reason: 'New content arrived after archive-only classification; triage reopened'
      };
    }
  }

  const best = record.snapshots.reduce((current, candidate) => {
    if (!current || candidate.renderedMessageCount > current.renderedMessageCount) return candidate;
    if (candidate.renderedMessageCount === current.renderedMessageCount &&
        Date.parse(candidate.capturedAt) >= Date.parse(current.capturedAt)) return candidate;
    return current;
  }, null);
  record.bestSnapshotHash = best ? best.hash : null;
  record.messageCount = Object.keys(record.messages).length;
  record.linear = record.linear || { status: 'PENDING_TRIAGE', issueId: null, issueUrl: null };
  record.updatedAt = snapshot.capturedAt;
  return record;
}

function yaml(value) {
  return JSON.stringify(String(value == null ? '' : value));
}

function renderConversationMarkdown(record) {
  const messageMap = record.messages || {};
  const best = (record.snapshots || []).find(snapshot => snapshot.hash === record.bestSnapshotHash);
  const orderedIds = best ? best.messageIds.slice() : [];
  const seen = new Set(orderedIds);
  const extraIds = Object.keys(messageMap).filter(id => !seen.has(id));
  const linear = record.linear || { status: 'PENDING_TRIAGE' };

  const lines = [
    '---',
    'type: conversation-archive',
    'schema_version: "1.0"',
    'conversation_id: ' + yaml(record.conversationId),
    'date: ' + yaml(String(record.firstSeenAt || '').slice(0, 10)),
    'status: live',
    'capture_coverage: rendered_dom_not_verified_complete',
    'source: ' + yaml(record.source || 'chatgpt-web'),
    'source_url: ' + yaml(record.url),
    'linear_status: ' + yaml(linear.status || 'PENDING_TRIAGE'),
    'linear_issue: ' + yaml(linear.issueId || ''),
    'message_count: ' + Number(record.messageCount || 0),
    'first_seen_at: ' + yaml(record.firstSeenAt),
    'last_seen_at: ' + yaml(record.lastSeenAt),
    '---',
    '',
    '# ' + String(record.title || '未命名对话').replace(/[\r\n]+/g, ' '),
    '',
    '- 对话 ID：' + record.conversationId,
    '- 来源：' + (record.url || ''),
    '- Linear 归属：' + (linear.issueId ? '[' + linear.issueId + '](' + linear.issueUrl + ')' : '待路由，不代表已完成 Linear 归档'),
    '- 已捕获消息：' + Number(record.messageCount || 0),
    '- 覆盖声明：仅表示浏览器当前已渲染 DOM 的可见消息；不证明隐藏消息、未加载历史、图片/视频二进制已完整归档。',
    '',
    '## 对话正文',
    ''
  ];

  function appendMessage(id) {
    const message = messageMap[id];
    if (!message) return;
    const roleLabel = message.role === 'user' ? '用户' : '助手';
    lines.push('### ' + roleLabel + ' · ' + id);
    lines.push('');
    lines.push(message.text || '');
    if (Array.isArray(message.attachments) && message.attachments.length) {
      lines.push('');
      lines.push('附件提示：' + message.attachments.join('；'));
    }
    if (Array.isArray(message.revisions) && message.revisions.length) {
      lines.push('');
      lines.push('#### 历史修订版本');
      for (const revision of message.revisions) {
        lines.push('');
        lines.push('修订时间：' + (revision.capturedAt || 'UNKNOWN'));
        lines.push('');
        lines.push(revision.text || '');
      }
    }
    lines.push('');
  }

  for (const id of orderedIds) appendMessage(id);
  if (extraIds.length) {
    lines.push('## 其他加载片段（原始顺序未完全确认）');
    lines.push('');
    for (const id of extraIds) appendMessage(id);
  }

  lines.push('## 捕获记录');
  lines.push('');
  lines.push('- 快照次数：' + (record.snapshots || []).length);
  lines.push('- 最新捕获：' + (record.lastSeenAt || 'UNKNOWN'));
  lines.push('- 最完整单次 DOM 快照：' + (best ? best.renderedMessageCount : 0) + ' 条');
  lines.push('- 说明：本文件会随同一 conversation_id 增量更新；未验证完整性前不得标记为完整转录。');
  lines.push('');

  return lines.join('\n');
}

function atomicWrite(filePath, content) {
  fs.mkdirSync(path.dirname(filePath), { recursive: true });
  const tempPath = filePath + '.tmp-' + process.pid + '-' + crypto.randomBytes(4).toString('hex');
  fs.writeFileSync(tempPath, content, 'utf8');
  fs.renameSync(tempPath, filePath);
}

function readJson(filePath, fallback) {
  try {
    return JSON.parse(fs.readFileSync(filePath, 'utf8'));
  } catch (error) {
    if (error && error.code === 'ENOENT') return fallback;
    throw error;
  }
}

function updateIndex(ledgerRoot, record, archiveRelativePath) {
  const indexPath = path.join(ledgerRoot, 'index.json');
  const index = readJson(indexPath, { schemaVersion: '1.0', conversations: {} });
  index.conversations = index.conversations || {};
  index.conversations[record.conversationId] = {
    conversationId: record.conversationId,
    title: record.title,
    sourceUrl: record.url,
    archivePath: archiveRelativePath,
    messageCount: record.messageCount,
    firstSeenAt: record.firstSeenAt,
    lastSeenAt: record.lastSeenAt,
    linearStatus: record.linear?.status || 'PENDING_TRIAGE',
    linearIssueId: record.linear?.issueId || null,
    updatedAt: record.updatedAt
  };
  index.updatedAt = record.updatedAt;
  atomicWrite(indexPath, JSON.stringify(index, null, 2) + '\n');
}

function upsertConversationSnapshot(options) {
  const archiveRoot = path.resolve(options.archiveRoot);
  const ledgerRoot = path.join(archiveRoot, '_ledger');
  const snapshot = normalizeConversationSnapshot(options.body);
  const ledgerPath = path.join(ledgerRoot, snapshot.conversationId + '.json');
  const archivePath = path.join(archiveRoot, 'chat-' + snapshot.conversationId + '.md');
  const previous = readJson(ledgerPath, null);
  const previousLastHash = previous?.snapshots?.[previous.snapshots.length - 1]?.hash || null;
  const record = mergeConversation(previous, snapshot);
  const changed = previousLastHash !== snapshot.snapshotHash;

  if (changed || !previous) {
    atomicWrite(ledgerPath, JSON.stringify(record, null, 2) + '\n');
    atomicWrite(archivePath, renderConversationMarkdown(record));
    updateIndex(ledgerRoot, record, path.relative(archiveRoot, archivePath).replace(/\\/g, '/'));
  }

  return {
    ok: true,
    changed,
    conversationId: snapshot.conversationId,
    title: record.title,
    messageCount: record.messageCount,
    renderedMessageCount: snapshot.messages.length,
    linearStatus: record.linear?.status || 'PENDING_TRIAGE',
    archivePath: path.relative(archiveRoot, archivePath).replace(/\\/g, '/'),
    ledgerPath: path.relative(archiveRoot, ledgerPath).replace(/\\/g, '/'),
    snapshotHash: snapshot.snapshotHash,
    coverage: snapshot.coverage
  };
}

function listPendingLinear(options) {
  const archiveRoot = path.resolve(options.archiveRoot);
  const ledgerRoot = path.join(archiveRoot, '_ledger');
  const index = readJson(path.join(ledgerRoot, 'index.json'), { conversations: {} });
  return Object.values(index.conversations || {})
    .filter(item => item.linearStatus === 'PENDING_TRIAGE' || item.linearStatus === 'NEEDS_SYNC')
    .sort((a, b) => String(a.firstSeenAt).localeCompare(String(b.firstSeenAt)))
    .slice(0, Number(options.limit || 100));
}

function classifyConversation(options) {
  const archiveRoot = path.resolve(options.archiveRoot);
  const ledgerRoot = path.join(archiveRoot, '_ledger');
  const conversationId = safeText(options.conversationId, 80).toLowerCase();
  if (!/^[a-f0-9]{8}-[a-f0-9]{4}-[1-8][a-f0-9]{3}-[89ab][a-f0-9]{3}-[a-f0-9]{12}$/.test(conversationId)) {
    throw new Error('INVALID_CONVERSATION_ID');
  }
  const disposition = safeText(options.disposition, 40).toUpperCase();
  if (!['PENDING_TRIAGE', 'LOW_VALUE_ARCHIVE_ONLY'].includes(disposition)) {
    throw new Error('INVALID_CONVERSATION_DISPOSITION');
  }
  const ledgerPath = path.join(ledgerRoot, conversationId + '.json');
  const record = readJson(ledgerPath, null);
  if (!record) throw new Error('CONVERSATION_NOT_FOUND');
  if (record.linear?.issueId || record.linear?.status === 'LINKED' || record.linear?.status === 'NEEDS_SYNC') throw new Error('ALREADY_LINKED');
  const reason = safeText(options.reason || '', 1000).trim();
  if (disposition === 'LOW_VALUE_ARCHIVE_ONLY' && !reason) throw new Error('CLASSIFICATION_REASON_REQUIRED');
  const classifiedAt = new Date().toISOString();
  record.linear = {
    status: disposition,
    issueId: null,
    issueUrl: null,
    reason,
    verifiedBy: safeText(options.verifiedBy || 'conversation-triage-worker', 100),
    classifiedAt
  };
  record.updatedAt = classifiedAt;
  const archivePath = path.join(archiveRoot, 'chat-' + conversationId + '.md');
  atomicWrite(ledgerPath, JSON.stringify(record, null, 2) + '\n');
  atomicWrite(archivePath, renderConversationMarkdown(record));
  updateIndex(ledgerRoot, record, path.relative(archiveRoot, archivePath).replace(/\\/g, '/'));
  return {
    ok: true,
    conversationId,
    disposition,
    archivePath: path.relative(archiveRoot, archivePath).replace(/\\/g, '/')
  };
}

function linkConversationToLinear(options) {
  const archiveRoot = path.resolve(options.archiveRoot);
  const ledgerRoot = path.join(archiveRoot, '_ledger');
  const conversationId = safeText(options.conversationId, 80).toLowerCase();
  if (!/^[a-f0-9]{8}-[a-f0-9]{4}-[1-8][a-f0-9]{3}-[89ab][a-f0-9]{3}-[a-f0-9]{12}$/.test(conversationId)) {
    throw new Error('INVALID_CONVERSATION_ID');
  }
  const issueId = safeText(options.issueId, 40).toUpperCase();
  if (!/^674-\d+$/.test(issueId)) throw new Error('INVALID_LINEAR_ISSUE_ID');
  let issueUrl;
  try {
    issueUrl = new URL(String(options.issueUrl || ''));
  } catch {
    throw new Error('INVALID_LINEAR_ISSUE_URL');
  }
  if (issueUrl.protocol !== 'https:' || issueUrl.hostname !== 'linear.app' ||
      !issueUrl.pathname.includes('/issue/' + issueId)) {
    throw new Error('LINEAR_ISSUE_URL_MISMATCH');
  }

  const ledgerPath = path.join(ledgerRoot, conversationId + '.json');
  const record = readJson(ledgerPath, null);
  if (!record) throw new Error('CONVERSATION_NOT_FOUND');
  if (record.linear?.issueId && record.linear.issueId !== issueId) throw new Error('PRIMARY_ISSUE_CONFLICT');

  record.linear = {
    status: 'LINKED',
    issueId,
    issueUrl: issueUrl.origin + issueUrl.pathname,
    method: safeText(options.method || 'reviewed', 40),
    verifiedBy: safeText(options.verifiedBy || 'authorized-linear-worker', 100),
    linkedAt: new Date().toISOString()
  };
  record.updatedAt = record.linear.linkedAt;

  const archivePath = path.join(archiveRoot, 'chat-' + conversationId + '.md');
  atomicWrite(ledgerPath, JSON.stringify(record, null, 2) + '\n');
  atomicWrite(archivePath, renderConversationMarkdown(record));
  updateIndex(ledgerRoot, record, path.relative(archiveRoot, archivePath).replace(/\\/g, '/'));

  return {
    ok: true,
    conversationId,
    issueId,
    issueUrl: record.linear.issueUrl,
    archivePath: path.relative(archiveRoot, archivePath).replace(/\\/g, '/'),
    linearStatus: 'LINKED'
  };
}

module.exports = {
  normalizeConversationSnapshot,
  mergeConversation,
  renderConversationMarkdown,
  upsertConversationSnapshot,
  listPendingLinear,
  classifyConversation,
  linkConversationToLinear
};
