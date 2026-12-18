#!/usr/bin/env python3
"""Python runner and input validator for doc-readme-open-source-excellence."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "401",
  "slug": "doc-readme-open-source-excellence",
  "title": "Writing Clear, High-Adoption Open-Source READMEs and Quickstarts",
  "description": "Authors high-adoption open-source README files and 5-minute quickstarts with clear value propositions, verified installation commands, minimal runnable examples, and contribution pathways.",
  "category": "Technical & Business Writing",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Project Name & One-Liner",
      "detail": "Exact package or repository name and a single-sentence statement of what problem it solves and for whom."
    },
    {
      "field": "Target Audience & Runtime",
      "detail": "Primary user persona (e.g., Node.js backend engineers) and supported OS, language, or runtime versions."
    },
    {
      "field": "Install & Quickstart Code",
      "detail": "Verified package manager commands and a minimal, self-contained runnable snippet with expected output."
    },
    {
      "field": "License & Community Links",
      "detail": "SPDX license identifier, issue tracker URL, and link to CONTRIBUTING.md or SECURITY.md if present."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Craft the Above-the-Fold Hero Block",
      "actions": [
        "Write a concise H1 title, a 1-sentence value proposition, and a clean badge row (build status, version, license, coverage) limited to 4-6 meaningful badges.",
        "Add a visual anchor (terminal GIF, architecture diagram, or 5-line code preview) immediately below the tagline so visitors see the tool in action."
      ]
    },
    {
      "stepTitle": "Author the Prerequisites and Installation Section",
      "actions": [
        "List exact minimum runtime versions, system dependencies, and OS compatibility constraints up front.",
        "Provide copy-pasteable install commands for each supported package manager (e.g., npm, pip, cargo, brew) with no ambiguous flags."
      ]
    },
    {
      "stepTitle": "Build a Copy-Pasteable Quickstart",
      "actions": [
        "Create a minimal end-to-end example using realistic but non-sensitive inputs that executes cleanly without external paid accounts.",
        "Include the exact expected stdout, return value, or screenshot so users can immediately verify their setup succeeded."
      ]
    },
    {
      "stepTitle": "Document Core Features, Configuration, and API Surface",
      "actions": [
        "Summarize 3-5 flagship capabilities in a scannable bullet list or comparison table.",
        "Document essential environment variables, CLI flags, or config options in a structured table with defaults and types, linking advanced options to `docs/`."
      ]
    },
    {
      "stepTitle": "Add Governance, Troubleshooting, and License Footer",
      "actions": [
        "Include a 3-item FAQ or common installation troubleshooting note for known platform quirks.",
        "Close with clear links to `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `CHANGELOG.md`, and the explicit SPDX license."
      ]
    }
  ],
  "rules": [
    "Above-the-Fold Rule: Name + 1-sentence pitch + install command + minimal example must fit within the first 80-100 lines of Markdown.",
    "Zero Dead Commands: Every code block in the README must be tested verbatim in a clean environment before merging.",
    "Badge Budget: Never exceed 6 badges; remove vanity badges that do not inform build health, version, or license."
  ],
  "pitfalls": [
    "Burying installation instructions below lengthy architecture essays or contributor lists.",
    "Using dummy tokens like `<your-key>` without explaining where to obtain the value or how to run locally without one.",
    "Duplicating full API reference tables inside the README instead of linking to versioned documentation."
  ],
  "checklist": [
    "Complete `README.md` with hero block, prerequisites, install commands, quickstart, config table, and footer.",
    "Verified that every shell and code snippet runs cleanly on a fresh environment.",
    "Confirmed all relative links (`docs/`, `CONTRIBUTING.md`, `LICENSE`) resolve to existing files.",
    "Checked Markdown rendering for clean headings, fenced language tags, and ASCII-only punctuation."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
