// R8 pending-absorb. Read-only host boundary; verified receipt must be established independently by authorized Worker. No IO, no extractor, no permission grant.
export function ledgerAnchorGate({ledger,registryEntries,alias,receipt,messageId,expectedHead}){
 const hold=reason=>({status:"HOLD",reason,anchor:null});
 if(!Array.isArray(registryEntries)||typeof alias!=="string"||!alias)return hold("TASK_ALIAS_REQUIRED");
 const matches=registryEntries.filter(x=>x.alias===alias);
 if(matches.length!==1||!/^674-\d+$/.test(matches[0].native_issue||""))return hold("ALIAS_UNKNOWN_OR_AMBIGUOUS");
 const issue=matches[0].native_issue;
 if(ledger?.schemaVersion!=="1.0"||!/^([a-f0-9]{8}-[a-f0-9]{4}-[1-8][a-f0-9]{3}-[89ab][a-f0-9]{3}-[a-f0-9]{12})$/i.test(ledger.conversationId||""))return hold("INVALID_LEDGER");
 const url=String(ledger.url||"");
 const urlMatch=url.match(/^https:\/\/(?:chatgpt\.com|chat\.openai\.com)\/c\/([a-f0-9-]{36})\/?$/i);
 if(!urlMatch||urlMatch[1].toLowerCase()!==ledger.conversationId.toLowerCase())return hold("URL_ID_MISMATCH");
 if(ledger.coverage!=="rendered_dom_not_verified_complete")return hold("UNRECOGNIZED_COVERAGE");
 if(ledger.linear?.status!=="LINKED"||ledger.linear.issueId!==issue)return hold("LINEAR_NOT_SYNCED_OR_WRONG_ISSUE");
 const last=ledger.snapshots?.at(-1);
 const hash=s=>typeof s==="string"&&/^[0-9a-f]{64}$/i.test(s);
 if(!last||!hash(last.hash)||last.hash!==expectedHead)return hold("HEAD_CHANGED_OR_UNKNOWN");
 if(receipt?.verified!==true||receipt.alias!==alias||receipt.issueId!==issue||receipt.conversationId!==ledger.conversationId||receipt.snapshotHash!==last.hash||typeof receipt.commentId!=="string"||!receipt.commentId)return hold("HOST_READBACK_RECEIPT_REQUIRED");
 if(typeof messageId!=="string"||!/^(user|assistant):[^:]+/.test(messageId)||/^(user|assistant):fallback-/.test(messageId))return hold("STABLE_MESSAGE_ID_REQUIRED");
 if(!Array.isArray(last.messageIds)||!last.messageIds.includes(messageId))return hold("MESSAGE_NOT_IN_CURRENT_SNAPSHOT");
 if(!Object.hasOwn(ledger.messages||{},messageId))return hold("MESSAGE_MISSING");
 const m=ledger.messages[messageId];
 if(m.id!==messageId||!hash(m.contentHash)||m.role!==messageId.split(":")[0]||receipt.messageHashes?.[messageId]!==m.contentHash)return hold("MESSAGE_REVISION_NOT_VERIFIED");
 if(!Number.isFinite(Date.parse(last.capturedAt)))return hold("INVALID_TIMESTAMP");
 return {status:"ANCHOR_CANDIDATE",coverage:ledger.coverage,complete:false,task:{workspace_id:"674",task_alias:alias,linear_issue_id:issue},anchor:{source_type:"chat_turn",observed_at:last.capturedAt,source_revision:m.contentHash,content_sha256:m.contentHash,locator:{conversation_id:ledger.conversationId,message_id:messageId,local_archive_path:"03-对话归档/_ledger/"+ledger.conversationId+".json"}},receipt:{commentId:receipt.commentId,snapshotHash:last.hash},next:"authorized extraction and R1 validation only"};
}
