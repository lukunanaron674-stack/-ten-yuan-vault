import test from "node:test";
import assert from "node:assert/strict";
import { parseIssueReference, registerInternalAlias } from "./issue-vision.mjs";

const registry = {
 internal_alias_registry: { entries: [
  { alias:"4-Q", native_issue:"674-4", title:"Qwen4新模型研究", source:"https://linear.app/674/issue/674-4" },
  { alias:"4-QC", native_issue:"674-4", title:"上下文与缓存机制", source:"https://linear.app/674/issue/674-4" },
  { alias:"148-RAF", native_issue:"674-148", title:"日本图解思考与知识可视化书籍研究", source:"https://linear.app/674/issue/674-148" },
  { alias:"148-RAFG", native_issue:"674-148", title:"书籍转Canvas与AI知识解释", parent_alias:"148-RAF", source:"https://linear.app/674/issue/674-148" },
  { alias:"342-L", native_issue:"674-342", title:"Canvas排版知识及用途", source:"https://linear.app/674/issue/674-342" }
 ] }
};

test("native issue references remain compatible", () => {
 assert.equal(parseIssueReference("4", registry).nativeIssue, "674-4");
 assert.equal(parseIssueReference("674-4", registry).status, "NATIVE_ISSUE");
});
test("registered aliases resolve with and without explicit team prefix", () => {
 for (const ref of ["4-QC", "674-4-QC"]) assert.equal(parseIssueReference(ref, registry).alias, "4-QC");
 assert.equal(parseIssueReference("148-RAF", registry).nativeIssue, "674-148");
 assert.equal(parseIssueReference("148-RAFG", registry).parent_alias, "148-RAF");
 assert.equal(parseIssueReference("674-148-RAFG", registry).nativeIssue, "674-148");
 assert.equal(parseIssueReference("342-L", registry).nativeIssue, "674-342");
});
test("unknown aliases never fall back to mother issue success", () => {
 assert.equal(parseIssueReference("4-ZZ", registry).status, "UNKNOWN_ALIAS");
 assert.equal(parseIssueReference("342-LAFB", registry).status, "UNKNOWN_ALIAS");
});
test("malformed references are rejected", () => {
 assert.equal(parseIssueReference("not-a-ticket", registry).status, "INVALID_REFERENCE");
});
test("registration is idempotent for exact duplicate", () => {
 const entry=registry.internal_alias_registry.entries[1];
 assert.equal(registerInternalAlias(registry, entry).status, "ALREADY_REGISTERED");
});
test("registration rejects alias collisions and mother mismatch", () => {
 assert.throws(() => registerInternalAlias(registry, {alias:"4-QC",native_issue:"674-4",title:"wrong",source:"x"}), /ALIAS_CONFLICT/);
 assert.throws(() => registerInternalAlias(registry, {alias:"4-QX",native_issue:"674-5",title:"x",source:"x"}), /NATIVE_ISSUE_MISMATCH/);
});
test("new alias is returned as a pending-persistence registry delta", () => {
 const result=registerInternalAlias(registry, {alias:"4-QG",native_issue:"674-4",title:"业务并发",source:"https://linear.app/674/issue/674-4"});
 assert.equal(result.status, "REGISTERED_PENDING_PERSISTENCE");
 assert.equal(result.registry.internal_alias_registry.entries.length, 6);
 assert.equal(registry.internal_alias_registry.entries.length, 4);
});
