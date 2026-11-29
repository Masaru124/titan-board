#!/usr/bin/env python3
"""Titan Board Minutes Exporter.

Parses titan-board-log.md and exports historical sessions into structured JSON
or concise summary reports.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


def parse_sessions(log_path: Path) -> list[dict]:
    if not log_path.exists():
        return []

    content = log_path.read_text(encoding="utf-8")
    pattern = re.compile(r"<!-- TITAN-BOARD-SESSION-START -->(.*?)<!-- TITAN-BOARD-SESSION-END -->", re.DOTALL)
    matches = pattern.findall(content)

    sessions = []
    for raw in matches:
        raw = raw.strip()
        lines = [line.strip() for line in raw.split("\n") if line.strip()]

        session = {"raw": raw}
        for line in lines:
            if line.startswith("## "):
                session["header"] = line[3:]
            elif line.startswith("- **Verdict:**") or line.startswith("- Verdict:"):
                session["verdict"] = line.split(":", 1)[1].strip()
            elif line.startswith("- **Deadline:**") or line.startswith("- Deadline:"):
                session["deadline"] = line.split(":", 1)[1].strip()
        sessions.append(session)

    return sessions


def main():
    parser = argparse.ArgumentParser(description="Titan Board Minutes Exporter")
    parser.add_argument("--log", default="titan-board-log.md", help="Path to log file")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    log_path = Path(args.log)
    if not log_path.exists():
        fallback = Path(__file__).resolve().parents[1] / "templates" / "titan-board-log.md"
        if fallback.exists():
            log_path = fallback

    sessions = parse_sessions(log_path)

    if args.json:
        print(json.dumps(sessions, indent=2))
    else:
        print(f"=== Titan Board Sessions ({len(sessions)} recorded) ===")
        print(f"Source file: {log_path}\n")
        for i, s in enumerate(sessions, 1):
            print(f"Session {i}: {s.get('header', 'Unknown')}")
            print(f"  Verdict:  {s.get('verdict', 'N/A')}")
            print(f"  Deadline: {s.get('deadline', 'N/A')}")
            print("-" * 50)


if __name__ == "__main__":
    main()
