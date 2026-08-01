from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


PLUGIN = Path(__file__).resolve().parents[1]
SKILL = PLUGIN / "skills" / "causal-reasoning"
SCRIPT = SKILL / "scripts" / "validate_evidence_ledger.py"
TEMPLATE = SKILL / "assets" / "evidence-ledger-template.json"

SPEC = importlib.util.spec_from_file_location("validate_evidence_ledger", SCRIPT)
assert SPEC is not None and SPEC.loader is not None
VALIDATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATOR)


def valid_ledger() -> dict:
    return {
        "schema_version": "2.0",
        "question": {
            "causal_question": "What effect does X have on Y?",
            "decision": "Whether to change X",
            "exposure": "X",
            "outcome": "Y",
            "population": "Target population",
            "time_window": "2025-2026",
            "mode": "standard",
        },
        "sources": [
            {
                "id": "S1",
                "title": "Randomized evaluation",
                "url": "https://example.org/study",
                "publication_date": "2026-01-01",
                "data_or_event_date": "2025",
                "accessed_at": "2026-08-02",
                "source_type": "randomized trial",
                "language": "en",
                "provenance_cluster": "trial-1",
                "notes": "Primary report",
            }
        ],
        "arrows": [
            {
                "id": "A1",
                "from": "X",
                "to": "Y",
                "mechanism": "Changing X changes Y through M",
                "role": "load-bearing",
                "claim_type": "causal",
                "prior": "plausible",
                "status": "supported",
                "causal_rung": "intervention",
                "confidence": "moderate",
                "estimand": "Average treatment effect",
                "population": "Target population",
                "time_window": "12 months",
                "effect": "+3 percentage points",
                "uncertainty": "95% CI: +1 to +5 points",
                "design": "randomized trial",
                "identification_strategy": "random assignment",
                "assumptions": ["No material interference"],
                "threats": {
                    "confounding": "Addressed by randomization",
                    "selection": "Low attrition",
                    "measurement": "Pre-specified outcome",
                    "reverse_causality": "Ruled out by assignment timing",
                    "interference": "Assumed absent",
                },
                "source_ids": ["S1"],
                "disconfirming_source_ids": [],
                "next_evidence": "Independent replication",
            }
        ],
        "rivals": [
            {
                "id": "R1",
                "description": "The apparent effect is a measurement artifact",
                "status": "weakened",
                "reason": "Outcome measurement was pre-specified and blinded",
                "source_ids": ["S1"],
            }
        ],
        "conclusion": {
            "statement": "The identified estimate suggests X affects Y in the target population.",
            "confidence": "moderate",
            "binding_constraints": ["Single study"],
            "what_would_change_mind": ["A precise independent null replication"],
        },
    }


class EvidenceLedgerValidationTests(unittest.TestCase):
    def test_distributed_template_is_structurally_valid(self) -> None:
        data = json.loads(TEMPLATE.read_text(encoding="utf-8"))
        findings = VALIDATOR.validate(data, allow_template=True)
        self.assertEqual(findings.errors, [])
        self.assertEqual(findings.warnings, [])

    def test_complete_identified_ledger_passes_without_warnings(self) -> None:
        findings = VALIDATOR.validate(valid_ledger(), allow_template=False)
        self.assertEqual(findings.errors, [])
        self.assertEqual(findings.warnings, [])

    def test_intervention_requires_identification_strategy(self) -> None:
        ledger = valid_ledger()
        ledger["arrows"][0]["identification_strategy"] = ""
        findings = VALIDATOR.validate(ledger, allow_template=False)
        self.assertTrue(
            any("identification_strategy is required" in item for item in findings.errors)
        )

    def test_unknown_source_reference_is_rejected(self) -> None:
        ledger = valid_ledger()
        ledger["arrows"][0]["source_ids"] = ["S404"]
        findings = VALIDATOR.validate(ledger, allow_template=False)
        self.assertTrue(any("unknown source ID" in item for item in findings.errors))

    def test_unresolved_load_bearing_arrow_caps_conclusion(self) -> None:
        ledger = valid_ledger()
        arrow = ledger["arrows"][0]
        arrow["status"] = "contested"
        arrow["causal_rung"] = "association"
        ledger["conclusion"]["confidence"] = "high"
        findings = VALIDATOR.validate(ledger, allow_template=False)
        self.assertTrue(
            any("Conclusion confidence exceeds" in item for item in findings.warnings)
        )
        self.assertTrue(
            any("Unresolved load-bearing arrows cap" in item for item in findings.warnings)
        )

    def test_strict_cli_turns_warnings_into_failure(self) -> None:
        ledger = valid_ledger()
        ledger["rivals"] = []
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "ledger.json"
            path.write_text(json.dumps(ledger), encoding="utf-8")
            completed = subprocess.run(
                [sys.executable, str(SCRIPT), str(path), "--strict"],
                capture_output=True,
                text=True,
                check=False,
            )
        self.assertEqual(completed.returncode, 1)
        self.assertIn("rivals contains no explicit rival model", completed.stdout)


if __name__ == "__main__":
    unittest.main()
