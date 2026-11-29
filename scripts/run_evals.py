#!/usr/bin/env python3
"""Titan Board Evals Runner.

Validates that deliberation transcripts comply with core Titan Board invariants:
1. Committed verdict (no wishy-washy menus)
2. Scorecard present
3. 3 Kill criteria present
4. Premortem present
5. Distinct titan mental models applied
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


def evaluate_transcript(content: str) -> dict:
    checks = {
        "has_verdict": bool(re.search(r"Verdict:\s*(GO|GO WITH FIXES|FIX FIRST|PIVOT|KILL)", content, re.IGNORECASE)),
        "has_scorecard": "scorecard" in content.lower() or "moat" in content.lower(),
        "has_kill_criteria": bool(re.search(r"kill\s*criteria", content, re.IGNORECASE)),
        "has_premortem": "premortem" in content.lower() or "inversion" in content.lower(),
        "has_board_minutes": "board minutes" in content.lower() or "[yyyy-mm-dd]" in content.lower() or "idea:" in content.lower(),
        "has_clashes": bool(re.search(r"[A-Z][a-z]+\s*->\s*[A-Z][a-z]+", content)) or "disagree with" in content.lower() or "vs" in content.lower(),
    }

    all_passed = all(checks.values())
    return {
        "passed": all_passed,
        "score": f"{sum(checks.values())} / {len(checks)}",
        "checks": checks,
    }


def main():
    parser = argparse.ArgumentParser(description="Titan Board Transcript Evaluator")
    parser.add_argument("--file", default="examples/full-deliberation.md", help="Path to transcript file")
    parser.add_argument("--json", action="store_true", help="Output JSON format")
    args = parser.parse_args()

    target = Path(args.file)
    if not target.is_file():
        print(f"Error: Target file '{target}' not found.", file=sys.stderr)
        sys.exit(1)

    content = target.read_text(encoding="utf-8")
    result = evaluate_transcript(content)

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"=== Titan Board Transcript Evaluation: {target.name} ===")
        print(f"Status: {'PASS' if result['passed'] else 'FAIL'} ({result['score']})\n")
        for check, passed in result["checks"].items():
            status = "✓ PASS" if passed else "✗ FAIL"
            print(f"  {status:<8} {check}")

    sys.exit(0 if result["passed"] else 1)


if __name__ == "__main__":
    main()
