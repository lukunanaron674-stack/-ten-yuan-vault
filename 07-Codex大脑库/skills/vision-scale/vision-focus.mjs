// 674-148: evidence-gated goal-relative importance. No IO, no mutations.
export function focus(candidates,context){
 if(!context||!context.goal||!context.frame||!Number.isInteger(context.V))throw Error("MISSING_CONTEXT");
 const weights={G:40,M:30,B:20,T:10},threshold=v=>v>=80?"核心":v>=60?"主要":v>=20?"次要":"边缘";
 const seen=new Set();
 const output=candidates.map(c=>{
 if(!c.id||seen.has(c.id))throw Error("DUPLICATE_OR_MISSING_ID");seen.add(c.id);if(c.V!==context.V||c.frame!==context.frame)throw Error("MIXED_SCOPE");
 let lo=0,hi=0;const missing=[];
 for(const [k,w] of Object.entries(weights)){const d=c.dimensions?.[k];if(d?.value==null||!d.evidence||!d.source){missing.push(k);hi+=w;continue}if(!Number.isInteger(d.value)||d.value<0||d.value>4)throw Error("INVALID_I");lo+=w*d.value/4;hi+=w*d.value/4}
 const proven=c.source&&c.relation&&c.finding;const tier=proven&&threshold(lo)===threshold(hi)?threshold(lo):"待核";
 return {...c,I:{min:lo,max:hi},tier,focus_role:!proven||tier==="待核"?"待核":lo>=60?"主":lo>=20?"次":"外围",missing};
 });
 const order={"主":0,"次":1,"外围":2,"待核":3};
 return output.sort((a,b)=>order[a.focus_role]-order[b.focus_role]||b.I.min-a.I.min||b.I.max-a.I.max||a.id.localeCompare(b.id));
}
