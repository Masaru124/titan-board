#!/usr/bin/env python3
"""Titan Board Scorecard Calculator.

Calculates stage-weighted viability index across the 6 core dimensions:
1. Moat / Durability
2. PMF Evidence
3. Distribution Advantage
4. Unit Economics
5. Founder-Market Fit
6. Timing

Can calculate directly from CLI arguments or parse scores from a markdown log.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

STAGE_WEIGHTS = {
    "ideation": {
        "moat": 0.10,
        "pmf": 0.25,
        "distribution": 0.15,
        "unit_economics": 0.05,
        "founder_fit": 0.25,
        "timing": 0.20,
    },
    "early": {
        "moat": 0.15,
        "pmf": 0.30,
        "distribution": 0.20,
        "unit_economics": 0.15,
        "founder_fit": 0.10,
        "timing": 0.10,
    },
    "growth": {
        "moat": 0.25,
        "pmf": 0.15,
        "distribution": 0.25,
        "unit_economics": 0.25,
        "founder_fit": 0.05,
        "timing": 0.05,
    },
}


def calculate_viability(scores: dict[str, float], stage: str) -> dict:
    weights = STAGE_WEIGHTS.get(stage.lower(), STAGE_WEIGHTS["early"])
    weighted_total = sum(scores[dim] * weights[dim] for dim in weights)

    if weighted_total >= 7.5:
        recommendation = "GO"
    elif weighted_total >= 6.0:
        recommendation = "GO WITH FIXES"
    elif weighted_total >= 4.5:
        recommendation = "PIVOT / FIX FIRST"
    else:
        recommendation = "KILL"

    return {
        "stage": stage,
        "raw_scores": scores,
        "weights": weights,
        "weighted_viability": round(weighted_total, 2),
        "recommendation": recommendation,
    }


def parse_scores_from_text(text: str) -> tuple[dict[str, float], str]:
    scores = {}
    stage = "early"

    stage_match = re.search(r"Stage:\s*([A-Za-z0-9\-]+)", text, re.IGNORECASE)
    if stage_match:
        val = stage_match.group(1).lower()
        if "idea" in val or "pre" in val:
            stage = "ideation"
        elif "growth" in val or "scale" in val:
            stage = "growth"
        else:
            stage = "early"

    patterns = {
        "moat": r"Moat(?:\s*/\s*Durability)?[:\s]+(\d+(?:\.\d+)?)",
        "pmf": r"PMF(?:\s*Evidence)?[:\s]+(\d+(?:\.\d+)?)",
        "distribution": r"Distribution(?:\s*Advantage)?[:\s]+(\d+(?:\.\d+)?)",
        "unit_economics": r"Unit\s*Econ(?:omics)?[:\s]+(\d+(?:\.\d+)?)",
        "founder_fit": r"Founder(?:-Market)?\s*Fit[:\s]+(\d+(?:\.\d+)?)",
        "timing": r"Timing[:\s]+(\d+(?:\.\d+)?)",
    }

    for dim, pattern in patterns.items():
        m = re.search(pattern, text, re.IGNORECASE)
        if m:
            scores[dim] = float(m.group(1))
        else:
            scores[dim] = 5.0

    return scores, stage


def main():
    parser = argparse.ArgumentParser(description="Titan Board Scorecard Calculator")
    parser.add_argument("--moat", type=float, help="Moat score 1-10")
    parser.add_argument("--pmf", type=float, help="PMF score 1-10")
    parser.add_argument("--dist", type=float, help="Distribution score 1-10")
    parser.add_argument("--econ", type=float, help="Unit Economics score 1-10")
    parser.add_argument("--fit", type=float, help="Founder-Market Fit score 1-10")
    parser.add_argument("--timing", type=float, help="Timing score 1-10")
    parser.add_argument("--stage", choices=["ideation", "early", "growth"], default=None, help="Company stage")
    parser.add_argument("--parse", type=str, help="Path to markdown file or raw text to parse scores from")
    parser.add_argument("--json", action="store_true", help="Output JSON format")
    args = parser.parse_args()

    if args.parse:
        parse_path = Path(args.parse)
        if parse_path.is_file():
            content = parse_path.read_text(encoding="utf-8")
        else:
            content = args.parse
        parsed_scores, parsed_stage = parse_scores_from_text(content)
        stage = args.stage or parsed_stage
        scores = parsed_scores
    else:
        if None in (args.moat, args.pmf, args.dist, args.econ, args.fit, args.timing):
            parser.error("Either --parse or all 6 score arguments (--moat, --pmf, --dist, --econ, --fit, --timing) are required.")
        scores = {
            "moat": args.moat,
            "pmf": args.pmf,
            "distribution": args.dist,
            "unit_economics": args.econ,
            "founder_fit": args.fit,
            "timing": args.timing,
        }
        stage = args.stage or "early"

    result = calculate_viability(scores, stage)

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("=== Titan Board Scorecard Result ===")
        print(f"Stage:               {result['stage'].upper()}")
        print(f"Weighted Viability:  {result['weighted_viability']} / 10.0")
        print(f"Board Verdict:       {result['recommendation']}")
        print("-" * 36)
        for dim, val in scores.items():
            print(f"  {dim.replace('_', ' ').capitalize():<20} {val:>4.1f}/10 (weight: {result['weights'][dim]*100:>2.0f}%)")


if __name__ == "__main__":
    main()
