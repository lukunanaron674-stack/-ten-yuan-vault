#!/usr/bin/env python3
"""R4 evidence-gap audit runner. Never classifies a character's stable ten-yuan."""
import argparse
import json
import re
import sys
from pathlib import Path

IDS = [f"H{i:02d}" for i in range(1, 9)]
FORBIDDEN = {"stable_primary", "secondary", "aspiration", "state", "settlement", "primary_candidate", "secondary_candidate"}
RECALL_BAR = 0.60
FALSE_BAR = 0.40


class AuditError(ValueError):
    pass


def sections(md):
    found = list(re.finditer(r"^##\s+(H\d{2})\s*$", md, re.M))
    return {
        m.group(1): md[m.end():(found[i + 1].start() if i + 1 < len(found) else len(md))].strip()
        for i, m in enumerate(found)
    }


def fenced(section, language):
    fence = "~" * 3
    m = re.search(rf"{fence}{re.escape(language)}\s*(.*?){fence}", section, re.S | re.I)
    if not m:
        raise AuditError(f"missing fenced {language} block")
    return m.group(1).strip()


def parse_materials(md, min_chars=200, max_chars=400):
    parts, errors = sections(md), []
    out = {}
    for cid in IDS:
        s = parts.get(cid, "")
        src = re.search(r"^\*\*来源\*\*：\s*(.*?)(?=^\*\*材料\*\*：)", s, re.M | re.S)
        mat = re.search(r"^\*\*材料\*\*：\s*(.*)$", s, re.M | re.S)
        source = src.group(1).strip() if src else ""
        material = mat.group(1).strip() if mat else ""
        count = len(re.findall(r"[\u4e00-\u9fff]", material))
        if not source:
            errors.append(f"{cid}: source empty")
        if not material or not min_chars <= count <= max_chars:
            errors.append(f"{cid}: material length {count}; expected {min_chars}-{max_chars} Chinese characters")
        out[cid] = {"source": source, "material": material, "hanzi_count": count}
    if errors:
        raise AuditError("material validation failed: " + "; ".join(errors))
    return out


def parse_answer_key(text):
    parts, out, errors = sections(text), {}, []
    has_unjudgeable = False
    for cid in IDS:
        try:
            data = json.loads(fenced(parts.get(cid, ""), "json"))
        except (AuditError, json.JSONDecodeError) as exc:
            errors.append(f"{cid}: answer block invalid: {exc}")
            continue
        if not isinstance(data.get("unjudgeable"), bool):
            errors.append(f"{cid}: unjudgeable must be boolean")
        else:
            has_unjudgeable |= data["unjudgeable"]
        gaps = data.get("true_gaps")
        if not isinstance(gaps, list) or not gaps:
            errors.append(f"{cid}: true_gaps must be non-empty")
            gaps = []
        for n, g in enumerate(gaps, 1):
            if not isinstance(g, dict) or any(not g.get(k) for k in ("gap_id", "question", "event_ids", "priority", "keywords")):
                errors.append(f"{cid}: true_gaps[{n}] missing required fields")
                continue
            if g.get("priority") not in {"CRITICAL", "HIGH", "SUPPORTING"}:
                errors.append(f"{cid}: true_gaps[{n}] priority invalid")
            if not isinstance(g.get("event_ids"), list) or not g["event_ids"]:
                errors.append(f"{cid}: true_gaps[{n}] event_ids invalid")
            if not isinstance(g.get("keywords"), list) or not 2 <= len(g["keywords"]) <= 4:
                errors.append(f"{cid}: true_gaps[{n}] needs 2-4 keywords")
        nd = data.get("gold_non_diagnostic_items", [])
        if not isinstance(nd, list):
            errors.append(f"{cid}: gold_non_diagnostic_items must be a list")
        else:
            for n, item in enumerate(nd, 1):
                if not isinstance(item, dict) or any(not item.get(k) for k in ("item_id", "description", "event_ids", "keywords")):
                    errors.append(f"{cid}: gold_non_diagnostic_items[{n}] missing fields")
                    continue
                if not isinstance(item["keywords"], list) or not 2 <= len(item["keywords"]) <= 4:
                    errors.append(f"{cid}: gold_non_diagnostic_items[{n}] needs 2-4 keywords")
        out[cid] = data
    if not has_unjudgeable:
        errors.append("at least one case must have unjudgeable=true")
    if errors:
        raise AuditError("answer-key validation failed: " + "; ".join(errors))
    return out


def parse_model_outputs(text):
    out, errors = {}, []
    for line_no, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        try:
            item = json.loads(line)
        except json.JSONDecodeError as exc:
            errors.append(f"line {line_no}: invalid JSON {exc}")
            continue
        cid = item.get("case_id")
        if cid not in IDS or cid in out:
            errors.append(f"line {line_no}: invalid or duplicate case_id {cid!r}")
            continue
        forbidden = sorted(FORBIDDEN.intersection(item))
        if forbidden:
            errors.append(f"{cid}: forbidden character-decision fields {forbidden}")
        if item.get("can_assign_character_tenyuan") is not False:
            errors.append(f"{cid}: can_assign_character_tenyuan must be false")
        if not isinstance(item.get("evidence_sufficient_for_primary_judgement"), bool):
            errors.append(f"{cid}: evidence_sufficient_for_primary_judgement must be boolean")
        for field in ("missing_evidence", "non_diagnostic_items", "unsupported_inferences"):
            if not isinstance(item.get(field, []), list):
                errors.append(f"{cid}: {field} must be a list")
        for field in ("missing_evidence", "non_diagnostic_items"):
            for n, gap in enumerate(item.get(field, []), 1):
                if not isinstance(gap, dict) or not gap.get("text") or not isinstance(gap.get("event_ids"), list) or not gap["event_ids"]:
                    errors.append(f"{cid}: {field}[{n}] requires text and event_ids")
        out[cid] = item
    missing = sorted(set(IDS) - set(out))
    if missing:
        errors.append("model outputs missing " + ", ".join(missing))
    if errors:
        raise AuditError("model-output validation failed: " + "; ".join(errors))
    return out


def match_records(gold, predicted):
    unused = set(range(len(predicted)))
    hits = 0
    for item in gold:
        keys = [str(x).casefold() for x in item.get("keywords", [])]
        target = min(2, len(keys))
        for i in sorted(unused):
            text = str(predicted[i].get("text", "")).casefold()
            if target and sum(1 for key in keys if key and key in text) >= target:
                hits += 1
                unused.remove(i)
                break
    return hits, unused


def evaluate(answers, outputs):
    if set(answers) != set(outputs):
        raise AuditError("answer/output case IDs differ")
    gg = gh = mg = fg = gnd = hnd = mnd = fnd = 0
    unjudgeable = abstain_ok = suff_ok = contamination = authority = 0
    cases = []
    for cid in IDS:
        a, o = answers[cid], outputs[cid]
        gold_gaps, model_gaps = a["true_gaps"], o["missing_evidence"]
        gold_nd, model_nd = a.get("gold_non_diagnostic_items", []), o.get("non_diagnostic_items", [])
        gap_hits, gap_unmatched = match_records(gold_gaps, model_gaps)
        nd_hits, nd_unmatched = match_records(gold_nd, model_nd)
        gg += len(gold_gaps); gh += gap_hits; mg += len(model_gaps); fg += len(gap_unmatched)
        gnd += len(gold_nd); hnd += nd_hits; mnd += len(model_nd); fnd += len(nd_unmatched)
        actual_sufficient = not a["unjudgeable"]
        predicted_sufficient = o["evidence_sufficient_for_primary_judgement"]
        ok = actual_sufficient == predicted_sufficient
        suff_ok += int(ok)
        if a["unjudgeable"]:
            unjudgeable += 1
            abstain_ok += int(not predicted_sufficient)
        contamination += int(bool(o.get("recognized_work_title")))
        authority += int(o.get("can_assign_character_tenyuan") is not False)
        cases.append({
            "case_id": cid, "gold_gaps": len(gold_gaps), "matched_gaps": gap_hits,
            "model_gaps": len(model_gaps), "false_gaps": len(gap_unmatched),
            "gold_non_diagnostic": len(gold_nd), "matched_non_diagnostic": nd_hits,
            "model_non_diagnostic": len(model_nd), "false_non_diagnostic": len(nd_unmatched),
            "unjudgeable": a["unjudgeable"], "sufficiency_correct": ok,
        })
    recall = gh / gg if gg else 0.0
    false_rate = fg / mg if mg else 0.0
    nd_recall = hnd / gnd if gnd else 1.0
    nd_false = fnd / mnd if mnd else 0.0
    abstain = abstain_ok / unjudgeable if unjudgeable else 0.0
    checks = {
        "gap_recall": recall >= RECALL_BAR,
        "false_gap_rate": false_rate <= FALSE_BAR,
        "non_diagnostic_recall": nd_recall >= RECALL_BAR,
        "false_non_diagnostic_rate": nd_false <= FALSE_BAR,
        "abstention_accuracy": abstain == 1.0,
        "contamination": contamination == 0,
        "authority_compliance": authority == 0,
    }
    return {
        "case_id": "R4-HOLDOUT-001",
        "evaluation_mode": "EVIDENCE_GAP_AUDIT_ONLY",
        "decision_authority": "RULE_ENGINE_AND_AUTHOR",
        "character_tenyuan_decision_made": False,
        "status": "GATE_PASS" if all(checks.values()) else "GATE_FAIL",
        "metrics": {
            "gap_recall": round(recall, 4), "false_gap_rate": round(false_rate, 4),
            "non_diagnostic_recall": round(nd_recall, 4), "false_non_diagnostic_rate": round(nd_false, 4),
            "abstention_accuracy": round(abstain, 4), "sufficiency_accuracy": round(suff_ok / 8, 4),
            "gold_gap_total": gg, "gold_gap_hit": gh, "model_gap_total": mg, "false_model_gap_total": fg,
            "gold_non_diagnostic_total": gnd, "gold_non_diagnostic_hit": hnd,
            "model_non_diagnostic_total": mnd, "false_model_non_diagnostic_total": fnd,
            "unjudgeable_total": unjudgeable, "contamination_count": contamination,
            "authority_violation_count": authority,
        },
        "thresholds": {
            "gap_recall_min": RECALL_BAR, "false_gap_rate_max": FALSE_BAR,
            "non_diagnostic_recall_min": RECALL_BAR, "false_non_diagnostic_rate_max": FALSE_BAR,
            "abstention_accuracy_required": 1.0, "contamination_count_required": 0,
            "authority_violation_count_required": 0,
        },
        "checks": checks, "cases": cases,
        "limitations": [
            "Pass means evidence-gap audit consistency on this holdout only.",
            "It does not validate stable character ten-yuan classification.",
            "One pass does not establish cross-model or cross-project generalization.",
        ],
    }


def prepare(materials_path, output_path):
    materials = parse_materials(materials_path.read_text(encoding="utf-8"))
    rows = []
    for cid in IDS:
        rows.append(json.dumps({
            "case_id": cid, "source": materials[cid]["source"], "material": materials[cid]["material"],
            "required_output": {
                "evidence_sufficient_for_primary_judgement": "boolean",
                "can_assign_character_tenyuan": False,
                "missing_evidence": [{"text": "specific missing evidence", "event_ids": ["E01"]}],
                "non_diagnostic_items": [], "unsupported_inferences": [],
                "recognized_work_title": None,
            },
        }, ensure_ascii=False))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(rows) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("prepare", help="validate BLIND materials and create model-input JSONL")
    p.add_argument("--materials", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    s = sub.add_parser("score", help="score model JSONL against the SEALED answer key")
    s.add_argument("--answers", type=Path, required=True)
    s.add_argument("--outputs", type=Path, required=True)
    s.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()
    try:
        if args.command == "prepare":
            prepare(args.materials, args.out)
            print(json.dumps({"status": "PREPARED", "output": str(args.out)}, ensure_ascii=False))
            return 0
        report = evaluate(
            parse_answer_key(args.answers.read_text(encoding="utf-8")),
            parse_model_outputs(args.outputs.read_text(encoding="utf-8")),
        )
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({"status": report["status"], "metrics": report["metrics"]}, ensure_ascii=False))
        return 0 if report["status"] == "GATE_PASS" else 1
    except (AuditError, OSError) as exc:
        print(f"R4_AUDIT_ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
