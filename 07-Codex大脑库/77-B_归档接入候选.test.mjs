import {ledgerAnchorGate} from './77-B_归档接入候选.mjs';
function gateTests(gate,entry){
 const id="12345678-1234-4234-8234-123456789abc", msg="user:fixture-id",head="a".repeat(64),mh="b".repeat(64);
 const ledger={schemaVersion:"1.0",conversationId:id,url:"https://chatgpt.com/c/"+id,coverage:"rendered_dom_not_verified_complete",linear:{status:"LINKED",issueId:entry.native_issue},snapshots:[{hash:head,messageIds:[msg],capturedAt:"2026-12-10T00:00:00Z"}],messages:{[msg]:{id:msg,role:"user",text:"synthetic private text",contentHash:mh}}};
 const input={ledger,registryEntries:[entry,{alias:"77-A",native_issue:"674-77"}],alias:entry.alias,receipt:{verified:true,alias:entry.alias,issueId:entry.native_issue,conversationId:id,snapshotHash:head,commentId:"fixture-comment",messageHashes:{[msg]:mh}},messageId:msg,expectedHead:head};
 const run=mut=>{const v=JSON.parse(JSON.stringify(input));mut?.(v);return gate(v)};
 const results=[],check=(n,v)=>{if(!v)throw Error(n);results.push(n)};
 check("valid linked rendered-only anchor",run().status==="ANCHOR_CANDIDATE"&&run().complete===false);
 check("no raw text exported",!JSON.stringify(run()).includes("synthetic private text"));
 check("unknown alias",run(v=>v.alias="NOPE").reason==="ALIAS_UNKNOWN_OR_AMBIGUOUS");
 check("same mother wrong alias",run(v=>v.alias="77-A").reason==="HOST_READBACK_RECEIPT_REQUIRED");
 check("duplicate alias",run(v=>v.registryEntries.push(entry)).reason==="ALIAS_UNKNOWN_OR_AMBIGUOUS");
 check("wrong Chat URL",run(v=>v.ledger.url="https://example.com/c/"+id).reason==="URL_ID_MISMATCH");
 check("pending triage",run(v=>v.ledger.linear.status="PENDING_TRIAGE").reason==="LINEAR_NOT_SYNCED_OR_WRONG_ISSUE");
 check("new messages need sync",run(v=>v.ledger.linear.status="NEEDS_SYNC").reason==="LINEAR_NOT_SYNCED_OR_WRONG_ISSUE");
 check("new snapshot",run(v=>v.expectedHead="c".repeat(64)).reason==="HEAD_CHANGED_OR_UNKNOWN");
 check("unverified host receipt",run(v=>v.receipt.verified=false).reason==="HOST_READBACK_RECEIPT_REQUIRED");
 check("old receipt",run(v=>v.receipt.snapshotHash="c".repeat(64)).reason==="HOST_READBACK_RECEIPT_REQUIRED");
 check("fallback message ID",run(v=>v.messageId="user:fallback-0").reason==="STABLE_MESSAGE_ID_REQUIRED");
 check("old message absent in current snapshot",run(v=>v.ledger.snapshots[0].messageIds=[]).reason==="MESSAGE_NOT_IN_CURRENT_SNAPSHOT");
 check("changed message",run(v=>v.ledger.messages[msg].contentHash="c".repeat(64)).reason==="MESSAGE_REVISION_NOT_VERIFIED");
 check("coverage not falsely complete",run(v=>v.ledger.coverage="COMPLETE").reason==="UNRECOGNIZED_COVERAGE");
 return results;
}
console.log(JSON.stringify({fixture_only:true,passed:gateTests(ledgerAnchorGate,{"alias":"77-B","title":"长期认知上下文、重心演化与知识边界","native_issue":"674-77","parent_alias":"77-A","source":"https://linear.app/674/issue/674-77"})},null,2));
