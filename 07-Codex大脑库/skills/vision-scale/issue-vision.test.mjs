import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import { parseIssueReference, registerInternalAlias, resolveRegisteredRoute } from "./issue-vision.mjs";

const registry = {
 internal_alias_registry: { entries: [
  { alias:"4-Q", native_issue:"674-4", title:"Qwen4新模型研究", source:"https://linear.app/674/issue/674-4" },
  { alias:"4-QC", native_issue:"674-4", title:"上下文与缓存机制", source:"https://linear.app/674/issue/674-4" },
  { alias:"148-RAF", native_issue:"674-148", title:"日本图解思考与知识可视化书籍研究", source:"https://linear.app/674/issue/674-148" },
  { alias:"148-RAFG", native_issue:"674-148", title:"书籍转Canvas与AI知识解释", parent_alias:"148-RAF", source:"https://linear.app/674/issue/674-148" },
  { alias:"342-L", native_issue:"674-342", title:"Canvas排版知识及用途", source:"https://linear.app/674/issue/674-342" }
 ] }
};

const routeRegistry = {
 ...registry,
 internal_alias_registry: {
  ...registry.internal_alias_registry,
  entries: [...registry.internal_alias_registry.entries.map(x=>x.alias==="148-RAF"?{...x,parent_alias:"148-RA"}:x),
   {alias:"148-R",native_issue:"674-148",parent_alias:null,title:"148研究",source:"https://linear.app/674/issue/674-148"},
   {alias:"148-RA",native_issue:"674-148",parent_alias:"148-R",title:"方法字典",source:"https://linear.app/674/issue/674-148"},
   ...["148-RAFA","148-RAFB","148-RAFC","148-RAFD","148-RAFE","148-RAFF"].map((alias,i)=>({
    alias,native_issue:"674-148",parent_alias:"148-RAF",title:`R0${i+1}`,source:"https://linear.app/674/issue/674-148"
   }))]
 },
 linear_route_bindings: {
  schema_version: "1.0",
  authority: "674-294",
  entries: [{
   route_id: "BOOK-DIAGRAM-01",
   title: "日本图解思考与知识可视化书籍研究",
   source_section: "新立项路由（2026-12-10）",
   source: { issue_id: "674-294", url: "https://linear.app/674/issue/674-294", field:"description", updated_at:"2026-12-09T20:10:18.788Z" },
   target: { alias: "148-RAF", issue_id: "674-148", url: "https://linear.app/674/issue/674-148" },
   round_aliases: ["148-RAFA","148-RAFB","148-RAFC","148-RAFD","148-RAFE","148-RAFF"].map((alias,i)=>({alias,round_id:`R0${i+1}`}))
  }]
 }
};
const canonicalRegistryPath=process.env.ISSUE_VISION_REGISTRY_PATH??new URL("../../../00-中枢索引/LINEAR_ISSUE_REGISTRY.json",import.meta.url);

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
 assert.equal(registry.internal_alias_registry.entries.length, 5);
});
test("BOOK route resolves separately through the existing internal alias", () => {
 const before=JSON.stringify(routeRegistry.internal_alias_registry.entries);
 const result=parseIssueReference("BOOK-DIAGRAM-01",routeRegistry);
 assert.equal(result.status,"ROUTE_RESOLVED");
 assert.equal(result.routeId,"BOOK-DIAGRAM-01");
 assert.equal(result.alias,"148-RAF");
 assert.equal(result.nativeIssue,"674-148");
 assert.equal(result.parentAlias,"148-RA");
 assert.equal(result.sourceIssue,"674-294");
 assert.equal(result.sourceUrl,"https://linear.app/674/issue/674-294");
 assert.equal(result.targetUrl,"https://linear.app/674/issue/674-148");
 assert.deepEqual(result.roundAliases.map(x=>x.round_id),["R01","R02","R03","R04","R05","R06"]);
 assert.equal(JSON.stringify(routeRegistry.internal_alias_registry.entries),before);
});
test("unknown named routes fail closed",()=>{
 assert.equal(parseIssueReference("UNKNOWN-BOOK-99",routeRegistry).status,"UNKNOWN_ROUTE");
});
test("duplicate route ids and conflicting target mappings are rejected",()=>{
 const duplicate=structuredClone(routeRegistry);
 duplicate.linear_route_bindings.entries.push(structuredClone(duplicate.linear_route_bindings.entries[0]));
 assert.equal(resolveRegisteredRoute("BOOK-DIAGRAM-01",duplicate).status,"CONFLICTING_ROUTE");
 const mismatch=structuredClone(routeRegistry);
 mismatch.linear_route_bindings.entries[0].target.issue_id="674-149";
 assert.equal(resolveRegisteredRoute("BOOK-DIAGRAM-01",mismatch).status,"CONFLICTING_ROUTE");
 const sharedAlias=structuredClone(routeRegistry);
 sharedAlias.linear_route_bindings.entries.push({...structuredClone(sharedAlias.linear_route_bindings.entries[0]),route_id:"BOOK-DIAGRAM-02"});
 assert.equal(resolveRegisteredRoute("BOOK-DIAGRAM-01",sharedAlias).status,"CONFLICTING_ROUTE");
});
test("route alias must exist uniquely and match the target issue",()=>{
 const missing=structuredClone(routeRegistry);
 missing.internal_alias_registry.entries=missing.internal_alias_registry.entries.filter(x=>x.alias!=="148-RAF");
 assert.equal(resolveRegisteredRoute("BOOK-DIAGRAM-01",missing).status,"UNKNOWN_ALIAS");
 const duplicate=structuredClone(routeRegistry);
 duplicate.internal_alias_registry.entries.push(structuredClone(duplicate.internal_alias_registry.entries[2]));
 assert.equal(resolveRegisteredRoute("BOOK-DIAGRAM-01",duplicate).status,"AMBIGUOUS_ALIAS");
});
test("source URL and round aliases are validated against the exact binding",()=>{
 const wrongSource=structuredClone(routeRegistry);
 wrongSource.linear_route_bindings.entries[0].source.url="https://linear.app/674/issue/674-148";
 assert.equal(resolveRegisteredRoute("BOOK-DIAGRAM-01",wrongSource).status,"CONFLICTING_ROUTE");
 const wrongRound=structuredClone(routeRegistry);
 wrongRound.linear_route_bindings.entries[0].round_aliases[0].alias="148-RAFB";
 assert.equal(resolveRegisteredRoute("BOOK-DIAGRAM-01",wrongRound).status,"CONFLICTING_ROUTE");
});
test("current main registry resolves the authoritative BOOK route without changing alias identity",()=>{
 const canonical=JSON.parse(fs.readFileSync(canonicalRegistryPath,"utf8"));
 const aliasRows=canonical.internal_alias_registry.entries.filter(x=>x.alias==="148-RAF");
 assert.equal(aliasRows.length,1);
 assert.equal(aliasRows[0].native_issue,"674-148");
 assert.equal(aliasRows[0].parent_alias,"148-RA");
 const before=JSON.stringify(aliasRows[0]);
 const result=parseIssueReference("BOOK-DIAGRAM-01",canonical);
 assert.equal(result.status,"ROUTE_RESOLVED");
 assert.equal(result.routeId,"BOOK-DIAGRAM-01");
 assert.equal(result.alias,"148-RAF");
 assert.equal(result.nativeIssue,"674-148");
 assert.equal(result.parentAlias,"148-RA");
 assert.equal(result.sourceIssue,"674-294");
 assert.match(result.sourceUrl,/\/674-294(?:\/|$)/);
 assert.equal(result.targetIssue,"674-148");
 assert.match(result.targetUrl,/\/674-148(?:\/|$)/);
 assert.equal(JSON.stringify(aliasRows[0]),before);
});
