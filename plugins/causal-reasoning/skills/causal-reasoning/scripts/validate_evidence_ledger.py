#!/usr/bin/env python3
"""Validate a causal-reasoning evidence ledger using only the standard library."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any
from urllib.parse import urlparse


ROLES = {"load-bearing", "supporting"}
STATUSES = {"hypothesis", "supported", "contested", "rejected"}
RUNGS = {"association", "intervention", "counterfactual", "not-identified"}
CLAIM_TYPES = {"causal", "mechanistic", "predictive", "historical"}
CONFIDENCE = {"high", "moderate", "low", "very-low"}
CONCLUSION_CONFIDENCE = CONFIDENCE | {"unresolved"}
MODES = {"rapid", "standard", "deep"}
RIVAL_STATUSES = {"open", "weakened", "merged", "preferred", "rejected", "unresolved"}

QUESTION_FIELDS = {
    "causal_question",
    "decision",
    "exposure",
    "outcome",
    "population",
    "time_window",
    "mode",
}
SOURCE_FIELDS = {
    "id",
    "title",
    "url",
    "publication_date",
    "data_or_event_date",
    "accessed_at",
    "source_type",
    "language",
    "provenance_cluster",
    "notes",
}
ARROW_FIELDS = {
    "id",
    "from",
    "to",
    "mechanism",
    "role",
    "claim_type",
    "prior",
    "status",
    "causal_rung",
    "confidence",
    "estimand",
    "population",
    "time_window",
    "effect",
    "uncertainty",
    "design",
    "identification_strategy",
    "assumptions",
    "threats",
    "source_ids",
    "disconfirming_source_ids",
    "next_evidence",
}
THREAT_FIELDS = {
    "confounding",
    "selection",
    "measurement",
    "reverse_causality",
    "interference",
}
RIVAL_FIELDS = {"id", "description", "status", "reason", "source_ids"}
CONCLUSION_FIELDS = {
    "statement",
    "confidence",
    "binding_constraints",
    "what_would_change_mind",
}


class Findings:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, message: str) -> None:
        self.errors.append(message)

    def warn(self, message: str) -> None:
        self.warnings.append(message)


def require_mapping(value: Any, path: str, findings: Findings) -> dict[str, Any] | None:
    if not isinstance(value, dict):
        findings.error(f"{path} must be an object")
        return None
    return value


def require_list(value: Any, path: str, findings: Findings) -> list[Any] | None:
    if not isinstance(value, list):
        findings.error(f"{path} must be an array")
        return None
    return value


def require_fields(
    value: dict[str, Any], required: set[str], path: str, findings: Findings
) -> None:
    missing = sorted(required - set(value))
    if missing:
        findings.error(f"{path} is missing fields: {', '.join(missing)}")


def require_nonempty_string(
    value: dict[str, Any], field: str, path: str, findings: Findings, allow_empty: bool
) -> str:
    raw = value.get(field)
    if not isinstance(raw, str):
        findings.error(f"{path}.{field} must be a string")
        return ""
    cleaned = raw.strip()
    if not cleaned and not allow_empty:
        findings.error(f"{path}.{field} must not be empty")
    return cleaned


def check_enum(
    value: Any,
    allowed: set[str],
    path: str,
    findings: Findings,
    allow_empty: bool = False,
) -> str:
    if not isinstance(value, str):
        findings.error(f"{path} must be a string")
        return ""
    cleaned = value.strip()
    if not cleaned and allow_empty:
        return ""
    if cleaned not in allowed:
        findings.error(f"{path} must be one of: {', '.join(sorted(allowed))}")
    return cleaned


def valid_web_url(value: str) -> bool:
    parsed = urlparse(value)
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)


def check_reference_ids(
    ids: Any,
    known: set[str],
    path: str,
    findings: Findings,
) -> list[str]:
    values = require_list(ids, path, findings)
    if values is None:
        return []
    cleaned: list[str] = []
    for index, value in enumerate(values):
        if not isinstance(value, str) or not value.strip():
            findings.error(f"{path}[{index}] must be a non-empty string")
            continue
        source_id = value.strip()
        cleaned.append(source_id)
        if source_id not in known:
            findings.error(f"{path}[{index}] references unknown source ID {source_id!r}")
    return cleaned


def validate(data: Any, allow_template: bool) -> Findings:
    findings = Findings()
    root = require_mapping(data, "$", findings)
    if root is None:
        return findings

    required_top = {"schema_version", "question", "sources", "arrows", "rivals", "conclusion"}
    require_fields(root, required_top, "$", findings)
    if root.get("schema_version") != "2.0":
        findings.error("$.schema_version must equal \"2.0\"")

    question = require_mapping(root.get("question"), "$.question", findings)
    if question is not None:
        require_fields(question, QUESTION_FIELDS, "$.question", findings)
        for field in QUESTION_FIELDS - {"mode"}:
            require_nonempty_string(question, field, "$.question", findings, allow_template)
        check_enum(question.get("mode"), MODES, "$.question.mode", findings, allow_template)

    source_records = require_list(root.get("sources"), "$.sources", findings) or []
    source_ids: set[str] = set()
    for index, item in enumerate(source_records):
        path = f"$.sources[{index}]"
        source = require_mapping(item, path, findings)
        if source is None:
            continue
        require_fields(source, SOURCE_FIELDS, path, findings)
        source_id = require_nonempty_string(source, "id", path, findings, allow_template)
        title = require_nonempty_string(source, "title", path, findings, allow_template)
        url = require_nonempty_string(source, "url", path, findings, allow_template)
        if source_id:
            if source_id in source_ids:
                findings.error(f"{path}.id duplicates source ID {source_id!r}")
            source_ids.add(source_id)
        if url and not valid_web_url(url):
            findings.error(f"{path}.url must be an http(s) URL")

    arrow_records = require_list(root.get("arrows"), "$.arrows", findings) or []
    arrow_ids: set[str] = set()
    load_bearing_unresolved: list[str] = []
    for index, item in enumerate(arrow_records):
        path = f"$.arrows[{index}]"
        arrow = require_mapping(item, path, findings)
        if arrow is None:
            continue
        require_fields(arrow, ARROW_FIELDS, path, findings)
        arrow_id = require_nonempty_string(arrow, "id", path, findings, allow_template)
        require_nonempty_string(arrow, "from", path, findings, allow_template)
        require_nonempty_string(arrow, "to", path, findings, allow_template)
        require_nonempty_string(arrow, "mechanism", path, findings, allow_template)
        role = check_enum(arrow.get("role"), ROLES, f"{path}.role", findings, allow_template)
        claim_type = check_enum(
            arrow.get("claim_type"),
            CLAIM_TYPES,
            f"{path}.claim_type",
            findings,
            allow_template,
        )
        status = check_enum(
            arrow.get("status"), STATUSES, f"{path}.status", findings, allow_template
        )
        rung = check_enum(
            arrow.get("causal_rung"), RUNGS, f"{path}.causal_rung", findings, allow_template
        )
        check_enum(
            arrow.get("confidence"),
            CONFIDENCE,
            f"{path}.confidence",
            findings,
            allow_template,
        )
        if arrow_id:
            if arrow_id in arrow_ids:
                findings.error(f"{path}.id duplicates arrow ID {arrow_id!r}")
            arrow_ids.add(arrow_id)

        assumptions = require_list(arrow.get("assumptions"), f"{path}.assumptions", findings)
        if assumptions is not None:
            for assumption_index, assumption in enumerate(assumptions):
                if not isinstance(assumption, str) or not assumption.strip():
                    findings.error(
                        f"{path}.assumptions[{assumption_index}] must be a non-empty string"
                    )

        threats = require_mapping(arrow.get("threats"), f"{path}.threats", findings)
        if threats is not None:
            require_fields(threats, THREAT_FIELDS, f"{path}.threats", findings)

        supporting = check_reference_ids(
            arrow.get("source_ids"), source_ids, f"{path}.source_ids", findings
        )
        check_reference_ids(
            arrow.get("disconfirming_source_ids"),
            source_ids,
            f"{path}.disconfirming_source_ids",
            findings,
        )

        identification = arrow.get("identification_strategy")
        if not isinstance(identification, str):
            findings.error(f"{path}.identification_strategy must be a string")
            identification = ""
        if rung in {"intervention", "counterfactual"} and not identification.strip():
            findings.error(
                f"{path}.identification_strategy is required for causal rung {rung!r}"
            )
        if status == "supported" and not supporting and not allow_template:
            findings.error(f"{path} is supported but has no supporting source IDs")
        if role == "load-bearing" and (
            status != "supported"
            or rung == "not-identified"
            or (claim_type == "causal" and rung == "association")
        ):
            load_bearing_unresolved.append(arrow_id or path)

    rival_records = require_list(root.get("rivals"), "$.rivals", findings) or []
    rival_ids: set[str] = set()
    for index, item in enumerate(rival_records):
        path = f"$.rivals[{index}]"
        rival = require_mapping(item, path, findings)
        if rival is None:
            continue
        require_fields(rival, RIVAL_FIELDS, path, findings)
        rival_id = require_nonempty_string(rival, "id", path, findings, allow_template)
        require_nonempty_string(rival, "description", path, findings, allow_template)
        check_enum(
            rival.get("status"),
            RIVAL_STATUSES,
            f"{path}.status",
            findings,
            allow_template,
        )
        check_reference_ids(rival.get("source_ids"), source_ids, f"{path}.source_ids", findings)
        if rival_id:
            if rival_id in rival_ids:
                findings.error(f"{path}.id duplicates rival ID {rival_id!r}")
            rival_ids.add(rival_id)

    conclusion = require_mapping(root.get("conclusion"), "$.conclusion", findings)
    if conclusion is not None:
        require_fields(conclusion, CONCLUSION_FIELDS, "$.conclusion", findings)
        statement = require_nonempty_string(
            conclusion, "statement", "$.conclusion", findings, allow_template
        )
        conclusion_confidence = check_enum(
            conclusion.get("confidence"),
            CONCLUSION_CONFIDENCE,
            "$.conclusion.confidence",
            findings,
            allow_template,
        )
        require_list(
            conclusion.get("binding_constraints"),
            "$.conclusion.binding_constraints",
            findings,
        )
        require_list(
            conclusion.get("what_would_change_mind"),
            "$.conclusion.what_would_change_mind",
            findings,
        )
        if statement and load_bearing_unresolved and conclusion_confidence not in {
            "low",
            "very-low",
            "unresolved",
        }:
            findings.warn(
                "Conclusion confidence exceeds unresolved load-bearing arrows: "
                + ", ".join(load_bearing_unresolved)
            )

    if not allow_template:
        if not source_records:
            findings.error("$.sources must contain at least one source")
        if not arrow_records:
            findings.error("$.arrows must contain at least one arrow")
        if not rival_records:
            findings.warn("$.rivals contains no explicit rival model")
        if load_bearing_unresolved:
            findings.warn(
                "Unresolved load-bearing arrows cap the conclusion: "
                + ", ".join(load_bearing_unresolved)
            )

    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger", type=Path, help="Path to evidence-ledger JSON")
    parser.add_argument(
        "--strict", action="store_true", help="Treat warnings as validation failures"
    )
    parser.add_argument(
        "--allow-template",
        action="store_true",
        help="Allow blank template values while checking schema structure",
    )
    args = parser.parse_args()

    try:
        data = json.loads(args.ledger.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print(f"ERROR: ledger not found: {args.ledger}", file=sys.stderr)
        return 2
    except json.JSONDecodeError as exc:
        print(f"ERROR: invalid JSON: {exc}", file=sys.stderr)
        return 2

    findings = validate(data, allow_template=args.allow_template)
    for message in findings.errors:
        print(f"ERROR: {message}")
    for message in findings.warnings:
        print(f"WARNING: {message}")

    failed = bool(findings.errors or (args.strict and findings.warnings))
    if failed:
        print(
            f"FAIL: {len(findings.errors)} error(s), {len(findings.warnings)} warning(s)"
        )
        return 1

    print(
        f"OK: ledger valid with {len(findings.warnings)} warning(s)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
