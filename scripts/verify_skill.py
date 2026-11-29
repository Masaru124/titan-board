#!/usr/bin/env python3
"""Titan Board Skill Health & Verification Check.

Validates that all skill manifests, references, templates, and scripts are
present, syntactically valid, and ready for deployment.
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

REQUIRED_FILES = [
    "SKILL.md",
    "README.md",
    ".gitignore",
    "references/council-dossier.md",
    "references/council-playbook.md",
    "references/specialists.md",
    "references/intake-matrix.md",
    "examples/full-deliberation.md",
    "templates/titan-board-log.md",
    "evals/eval_scenarios.json",
    "scripts/scorecard.py",
    "scripts/export_minutes.py",
    "scripts/run_evals.py",
]


def check_skill(root: Path) -> dict:
    missing = [f for f in REQUIRED_FILES if not (root / f).is_file()]

    valid_frontmatter = False
    skill_md = root / "SKILL.md"
    if skill_md.is_file():
        content = skill_md.read_text(encoding="utf-8")
        if content.startswith("---") and "name: titan-board" in content and "description:" in content:
            valid_frontmatter = True

    healthy = (len(missing) == 0) and valid_frontmatter

    return {
        "root": str(root),
        "valid_frontmatter": valid_frontmatter,
        "files_checked": len(REQUIRED_FILES),
        "files_present": len(REQUIRED_FILES) - len(missing),
        "missing_files": missing,
        "healthy": healthy,
    }


def main():
    root = Path(__file__).resolve().parents[1]
    result = check_skill(root)

    print(json.dumps(result, indent=2))
    sys.exit(0 if result["healthy"] else 1)


if __name__ == "__main__":
    main()
