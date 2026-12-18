# Writing Clear, High-Adoption Open-Source READMEs and Quickstarts (Viết README mã nguồn mở và Quickstart thu hút người dùng)

> **Category / Danh mục:** Technical & Business Writing | **Repository:** `vbc-official/doc-readme-open-source-excellence` | **License:** MIT

- **EN:** Authors high-adoption open-source README files and 5-minute quickstarts with clear value propositions, verified installation commands, minimal runnable examples, and contribution pathways.
- **VI:** **Viết README mã nguồn mở và Quickstart thu hút người dùng** - Hướng dẫn viết README mã nguồn mở và tài liệu quickstart 5 phút rõ ràng với đề xuất giá trị, lệnh cài đặt đã kiểm chứng, ví dụ chạy tối thiểu và lộ trình đóng góp.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Writing Clear, High-Adoption Open-Source READMEs and Quickstarts** (**Viết README mã nguồn mở và Quickstart thu hút người dùng**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Launching a new open-source library, CLI tool, or SDK that needs immediate developer comprehension.
- Overhauling a cluttered or outdated README where users struggle to install or run the project.
- Standardizing repository landing pages across an engineering organization or open-source collective.

**Sample Prompts (EN / VI):**
- *"Use `doc-readme-open-source-excellence` to execute Writing Clear, High-Adoption Open-Source READMEs and Quickstarts for my current project."*
- *"Áp dụng skill `doc-readme-open-source-excellence` (Viết README mã nguồn mở và Quickstart thu hút người dùng) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Writing Clear, High-Adoption Open-Source READMEs and Quickstarts."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Time-to-Hello-World under 5 minutes: a developer should understand what the tool does in 15 seconds and run a working example in under 5 minutes.
- Show, don't just tell: pair every core claim with a copy-pasteable command, expected output, or concise architecture snippet.
- Progressive disclosure: keep the README scannable by linking out to deep reference docs, changelogs, and contributing guides instead of dumping everything inline.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Project Name & One-Liner** | Exact package or repository name and a single-sentence statement of what problem it solves and for whom. |
| **Target Audience & Runtime** | Primary user persona (e.g., Node.js backend engineers) and supported OS, language, or runtime versions. |
| **Install & Quickstart Code** | Verified package manager commands and a minimal, self-contained runnable snippet with expected output. |
| **License & Community Links** | SPDX license identifier, issue tracker URL, and link to CONTRIBUTING.md or SECURITY.md if present. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Project Name & One-Liner": "<Exact package or repository name and a single-se>",
  "Target Audience & Runtime": "<Primary user persona (e.g., Node.js backend engi>",
  "Install & Quickstart Code": "<Verified package manager commands and a minimal,>",
  "License & Community Links": "<SPDX license identifier, issue tracker URL, and >"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Craft the Above-the-Fold Hero Block
  - Write a concise H1 title, a 1-sentence value proposition, and a clean badge row (build status, version, license, coverage) limited to 4-6 meaningful badges.
  - Add a visual anchor (terminal GIF, architecture diagram, or 5-line code preview) immediately below the tagline so visitors see the tool in action.

### Step 2: Author the Prerequisites and Installation Section
  - List exact minimum runtime versions, system dependencies, and OS compatibility constraints up front.
  - Provide copy-pasteable install commands for each supported package manager (e.g., npm, pip, cargo, brew) with no ambiguous flags.

### Step 3: Build a Copy-Pasteable Quickstart
  - Create a minimal end-to-end example using realistic but non-sensitive inputs that executes cleanly without external paid accounts.
  - Include the exact expected stdout, return value, or screenshot so users can immediately verify their setup succeeded.

### Step 4: Document Core Features, Configuration, and API Surface
  - Summarize 3-5 flagship capabilities in a scannable bullet list or comparison table.
  - Document essential environment variables, CLI flags, or config options in a structured table with defaults and types, linking advanced options to `docs/`.

### Step 5: Add Governance, Troubleshooting, and License Footer
  - Include a 3-item FAQ or common installation troubleshooting note for known platform quirks.
  - Close with clear links to `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `CHANGELOG.md`, and the explicit SPDX license.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Above-the-Fold Rule: Name + 1-sentence pitch + install command + minimal example must fit within the first 80-100 lines of Markdown.
- Zero Dead Commands: Every code block in the README must be tested verbatim in a clean environment before merging.
- Badge Budget: Never exceed 6 badges; remove vanity badges that do not inform build health, version, or license.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Burying installation instructions below lengthy architecture essays or contributor lists.
- [!] Using dummy tokens like `<your-key>` without explaining where to obtain the value or how to run locally without one.
- [!] Duplicating full API reference tables inside the README instead of linking to versioned documentation.

### Verification Checklist
- [ ] Complete `README.md` with hero block, prerequisites, install commands, quickstart, config table, and footer.
- [ ] Verified that every shell and code snippet runs cleanly on a fresh environment.
- [ ] Confirmed all relative links (`docs/`, `CONTRIBUTING.md`, `LICENSE`) resolve to existing files.
- [ ] Checked Markdown rendering for clean headings, fenced language tags, and ASCII-only punctuation.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/doc-readme-open-source-excellence.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\doc-readme-open-source-excellence` (Windows) or `~/.gemini/config/plugins/doc-readme-open-source-excellence` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/doc-readme-open-source-excellence/` into `.agents/skills/doc-readme-open-source-excellence` or `.claude/skills/doc-readme-open-source-excellence`.

### Repository Layout / Cấu trúc tệp
```text
doc-readme-open-source-excellence/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/doc-readme-open-source-excellence/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
