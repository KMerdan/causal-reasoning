#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "causal-reasoning"
SKILL = PLUGIN / "skills" / "causal-reasoning"
SEMVER = re.compile(
    r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
    r"(?:-[0-9A-Za-z.-]+)?(?:\+[0-9A-Za-z.-]+)?$"
)
FRONTMATTER_NAME = re.compile(
    r"^name:\s*['\"]?([a-z0-9-]+)['\"]?\s*$", re.MULTILINE
)
RESOURCE_REFERENCE = re.compile(
    r"`((?:references|assets|scripts)/[^`\s]+)`"
)
IGNORED_TREES = {".git", ".venv", "venv"}


def read_json(path: Path) -> dict:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"{path.relative_to(ROOT)} must contain a JSON object")
    return value


def repository_paths() -> list[Path]:
    """Return tracked paths when possible so ignored build caches do not fail checks."""
    if (ROOT / ".git").exists():
        completed = subprocess.run(
            ["git", "ls-files", "-z"],
            cwd=ROOT,
            capture_output=True,
            check=False,
        )
        if completed.returncode == 0 and completed.stdout:
            return [
                ROOT / item.decode("utf-8")
                for item in completed.stdout.split(b"\0")
                if item
            ]
    return [
        path
        for path in ROOT.rglob("*")
        if not IGNORED_TREES.intersection(path.relative_to(ROOT).parts)
    ]


def main() -> int:
    errors: list[str] = []
    manifest_path = PLUGIN / ".codex-plugin" / "plugin.json"
    marketplace_path = ROOT / ".agents" / "plugins" / "marketplace.json"
    skill_path = SKILL / "SKILL.md"
    agent_path = SKILL / "agents" / "openai.yaml"
    template_path = SKILL / "assets" / "evidence-ledger-template.json"
    validator_path = SKILL / "scripts" / "validate_evidence_ledger.py"

    try:
        manifest = read_json(manifest_path)
        if manifest.get("name") != "causal-reasoning":
            errors.append("plugin manifest name must be causal-reasoning")
        if not SEMVER.match(str(manifest.get("version", ""))):
            errors.append("plugin version must use semantic versioning")
        if manifest.get("skills") != "./skills/":
            errors.append("plugin manifest must expose ./skills/")
        if manifest.get("license") != "MIT":
            errors.append("plugin manifest license must be MIT")
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        errors.append(str(exc))

    try:
        marketplace = read_json(marketplace_path)
        if marketplace.get("name") != "kmerdan-causal-reasoning":
            errors.append("marketplace name must be kmerdan-causal-reasoning")
        entries = [
            item
            for item in marketplace.get("plugins", [])
            if item.get("name") == "causal-reasoning"
        ]
        if len(entries) != 1:
            errors.append("marketplace must contain exactly one causal-reasoning entry")
        elif entries[0].get("source", {}).get("path") != "./plugins/causal-reasoning":
            errors.append("marketplace plugin path must be ./plugins/causal-reasoning")
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        errors.append(str(exc))

    if not skill_path.exists():
        errors.append("causal-reasoning skill is missing SKILL.md")
    else:
        skill_text = skill_path.read_text(encoding="utf-8")
        name_match = FRONTMATTER_NAME.search(skill_text)
        if not name_match or name_match.group(1) != "causal-reasoning":
            errors.append("skill frontmatter name must be causal-reasoning")
        if "[TODO:" in skill_text:
            errors.append("skill contains an unresolved TODO placeholder")
        for reference in RESOURCE_REFERENCE.findall(skill_text):
            if not (SKILL / reference).exists():
                errors.append(f"skill references missing resource: {reference}")

    if not agent_path.exists():
        errors.append("skill is missing agents/openai.yaml")
    else:
        agent_text = agent_path.read_text(encoding="utf-8")
        if "$causal-reasoning" not in agent_text:
            errors.append("agent metadata default prompt must invoke $causal-reasoning")

    try:
        template = read_json(template_path)
        if template.get("schema_version") != "2.0":
            errors.append("evidence ledger template schema_version must equal 2.0")
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        errors.append(str(exc))

    if not validator_path.exists():
        errors.append("evidence ledger validator is missing")
    elif template_path.exists():
        completed = subprocess.run(
            [
                sys.executable,
                str(validator_path),
                str(template_path),
                "--allow-template",
                "--strict",
            ],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        if completed.returncode != 0:
            output = (completed.stdout + completed.stderr).strip()
            errors.append(f"distributed ledger template fails validation: {output}")

    required_files = [
        ROOT / "README.md",
        ROOT / "LICENSE",
        ROOT / "CONTRIBUTING.md",
        ROOT / "CODE_OF_CONDUCT.md",
        ROOT / "SECURITY.md",
        ROOT / ".github" / "workflows" / "ci.yml",
    ]
    for path in required_files:
        if not path.exists():
            errors.append(f"missing repository file: {path.relative_to(ROOT)}")

    forbidden = [
        path
        for path in repository_paths()
        if path.name in {"__pycache__", ".DS_Store"}
    ]
    errors.extend(
        f"forbidden generated path: {path.relative_to(ROOT)}" for path in forbidden
    )

    if errors:
        print("Repository validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    reference_count = len(list((SKILL / "references").glob("*.md")))
    print(
        "Repository validation passed: "
        f"1 skill, {reference_count} references, evidence ledger v2.0"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
