#!/usr/bin/env python3
"""Merge individual persona markdown reports in a run directory into SUMMARY.md."""

import argparse
import re
from pathlib import Path


def parse_report(content: str, fallback_name: str) -> dict[str, object]:
    persona_match = re.search(r"\*\*Persona\*\*:\s*(.+)", content)
    status_match = re.search(r"\*\*Goal Status\*\*:\s*`?([^`\n]+)`?", content)
    blockers = len(re.findall(r"\[SEVERITY:\s*Blocker\]", content, re.IGNORECASE))
    majors = len(re.findall(r"\[SEVERITY:\s*Major\]", content, re.IGNORECASE))
    minors = len(re.findall(r"\[SEVERITY:\s*Minor\]", content, re.IGNORECASE))
    return {
        "persona": persona_match.group(1).strip() if persona_match else fallback_name,
        "status": status_match.group(1).strip() if status_match else "Unknown",
        "blocker": blockers,
        "major": majors,
        "minor": minors,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Summarize persona test reports.")
    parser.add_argument("run_dir", help="Path to the run directory containing <persona>.md files")
    args = parser.parse_args()

    run_path = Path(args.run_dir)
    if not run_path.is_dir():
        raise SystemExit(f"Run directory not found: {run_path}")

    reports = sorted(p for p in run_path.glob("*.md") if p.name != "SUMMARY.md")
    if not reports:
        raise SystemExit(f"No persona reports found in {run_path}")

    parsed = []
    contents = []
    for report in reports:
        text = report.read_text(encoding="utf-8").strip()
        contents.append(text)
        parsed.append(parse_report(text, report.stem))

    lines = [
        f"# Test Run Summary ({run_path.name})",
        "",
        f"Total personas run: **{len(reports)}**",
        "",
        "| Persona | Goal Status | Blocker | Major | Minor |",
        "| --- | --- | :---: | :---: | :---: |",
    ]
    for item in parsed:
        lines.append(
            f"| {item['persona']} | {item['status']} | {item['blocker']} | {item['major']} | {item['minor']} |"
        )
    lines.append("")

    for text in contents:
        lines.append("---")
        lines.append(text)
        lines.append("")

    summary_path = run_path / "SUMMARY.md"
    summary_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"Summary written to {summary_path}")


if __name__ == "__main__":
    main()
