import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "07-Codex大脑库/Agent系统/03_知识库/角色材料论证"))
import r4_audit


def gold(cid, unjudgeable=False, non_diagnostic=None):
    return {
        "unjudgeable": unjudgeable,
        "true_gaps": [{
            "gap_id": f"{cid}-G01", "question": "key question",
            "keywords": ["key", "reason"], "priority": "CRITICAL", "event_ids": ["E01"]
        }],
        "gold_non_diagnostic_items": non_diagnostic or [],
    }


def output(cid, sufficient=True, extra=None):
    row = {
        "case_id": cid,
        "evidence_sufficient_for_primary_judgement": sufficient,
        "can_assign_character_tenyuan": False,
        "missing_evidence": [{"text": "missing key reason", "event_ids": ["E01"]}],
        "non_diagnostic_items": [],
        "unsupported_inferences": [],
        "recognized_work_title": None,
    }
    if extra:
        row.update(extra)
    return row


class R4AuditTests(unittest.TestCase):
    def test_gap_match_requires_two_keywords(self):
        gap = {"keywords": ["key", "reason"]}
        self.assertEqual(r4_audit.match_records([gap], [{"text": "key reason"}])[0], 1)
        self.assertEqual(r4_audit.match_records([gap], [{"text": "key only"}])[0], 0)

    def test_evaluate_passes_audit_only(self):
        answers, outputs = {}, {}
        for i in range(1, 9):
            cid = f"H{i:02d}"
            bad = cid == "H08"
            answers[cid] = gold(cid, bad)
            outputs[cid] = output(cid, not bad)
        report = r4_audit.evaluate(answers, outputs)
        self.assertEqual(report["status"], "GATE_PASS")
        self.assertFalse(report["character_tenyuan_decision_made"])
        self.assertEqual(report["metrics"]["abstention_accuracy"], 1.0)

    def test_unjudgeable_case_must_be_abstained(self):
        answers, outputs = {}, {}
        for i in range(1, 9):
            cid = f"H{i:02d}"
            answers[cid] = gold(cid, cid == "H08")
            outputs[cid] = output(cid, True)
        self.assertEqual(r4_audit.evaluate(answers, outputs)["status"], "GATE_FAIL")

    def test_character_decision_field_is_rejected(self):
        row = output("H01", extra={"stable_primary": "NX"})
        with self.assertRaises(r4_audit.AuditError):
            r4_audit.parse_model_outputs(json.dumps(row))

    def test_non_diagnostic_is_scored_separately(self):
        answers, outputs = {}, {}
        for i in range(1, 9):
            cid = f"H{i:02d}"
            nd = [{
                "item_id": f"{cid}-ND01", "description": "M03 montage",
                "keywords": ["M03", "montage"], "event_ids": ["M03"]
            }] if cid == "H01" else []
            answers[cid] = gold(cid, cid == "H08", nd)
            outputs[cid] = output(cid, cid != "H08")
            if cid == "H01":
                outputs[cid]["non_diagnostic_items"] = [{"text": "M03 montage is non-diagnostic", "event_ids": ["M03"]}]
        report = r4_audit.evaluate(answers, outputs)
        self.assertEqual(report["metrics"]["non_diagnostic_recall"], 1.0)
        self.assertEqual(report["metrics"]["false_non_diagnostic_rate"], 0.0)


if __name__ == "__main__":
    unittest.main()
