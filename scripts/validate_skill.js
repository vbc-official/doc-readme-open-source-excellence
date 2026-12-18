#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
