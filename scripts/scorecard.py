#!/usr/bin/env python3
"""Titan Board Scorecard Calculator.

Calculates stage-weighted viability index across the 6 core dimensions:
1. Moat / Durability
2. PMF Evidence
3. Distribution Advantage
4. Unit Economics
5. Founder-Market Fit
6. Timing
"""
from __future__ import annotations

import argparse
import json
import sys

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


def main():
    parser = argparse.ArgumentParser(description="Titan Board Scorecard Calculator")
    parser.add_argument("--moat", type=float, required=True, help="Moat score 1-10")
    parser.add_argument("--pmf", type=float, required=True, help="PMF score 1-10")
    parser.add_argument("--dist", type=float, required=True, help="Distribution score 1-10")
    parser.add_argument("--econ", type=float, required=True, help="Unit Economics score 1-10")
    parser.add_argument("--fit", type=float, required=True, help="Founder-Market Fit score 1-10")
    parser.add_argument("--timing", type=float, required=True, help="Timing score 1-10")
    parser.add_argument("--stage", choices=["ideation", "early", "growth"], default="early", help="Company stage")
    parser.add_argument("--json", action="store_true", help="Output JSON format")
    args = parser.parse_args()

    scores = {
        "moat": args.moat,
        "pmf": args.pmf,
        "distribution": args.dist,
        "unit_economics": args.econ,
        "founder_fit": args.fit,
        "timing": args.timing,
    }

    result = calculate_viability(scores, args.stage)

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
