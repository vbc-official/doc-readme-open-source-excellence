---
name: doc-readme-open-source-excellence
description: >-
  Use when: Launching a new open-source library, CLI tool, or SDK that needs immediate developer comprehension. Authors high-adoption open-source README files and 5-minute quickstarts with clear value propositions, verified installation commands, minimal runnable examples, and contribution pathways. Produces: Complete `README.md` with hero block, prerequisites, install commands, quickstart, config table, and footer. | Kích hoạt khi cần: Viết README mã nguồn mở và Quickstart thu hút người dùng - Hướng dẫn viết README mã nguồn mở và tài liệu quickstart 5 phút rõ ràng với đề xuất giá trị, lệnh cài đặt đã kiểm chứng, ví dụ chạy tối thiểu và lộ trình đóng góp..
---

# Writing Clear, High-Adoption Open-Source READMEs and Quickstarts (Viết README mã nguồn mở và Quickstart thu hút người dùng)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Technical & Business Writing | **Repository:** `vbc-official/doc-readme-open-source-excellence`
> **VI Summary:** Hướng dẫn viết README mã nguồn mở và tài liệu quickstart 5 phút rõ ràng với đề xuất giá trị, lệnh cài đặt đã kiểm chứng, ví dụ chạy tối thiểu và lộ trình đóng góp.

## 1. When to Use / Khi nào kích hoạt
- Launching a new open-source library, CLI tool, or SDK that needs immediate developer comprehension.
- Overhauling a cluttered or outdated README where users struggle to install or run the project.
- Standardizing repository landing pages across an engineering organization or open-source collective.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Time-to-Hello-World under 5 minutes: a developer should understand what the tool does in 15 seconds and run a working example in under 5 minutes.
- Show, don't just tell: pair every core claim with a copy-pasteable command, expected output, or concise architecture snippet.
- Progressive disclosure: keep the README scannable by linking out to deep reference docs, changelogs, and contributing guides instead of dumping everything inline.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Project Name & One-Liner** | Exact package or repository name and a single-sentence statement of what problem it solves and for whom. |
| **Target Audience & Runtime** | Primary user persona (e.g., Node.js backend engineers) and supported OS, language, or runtime versions. |
| **Install & Quickstart Code** | Verified package manager commands and a minimal, self-contained runnable snippet with expected output. |
| **License & Community Links** | SPDX license identifier, issue tracker URL, and link to CONTRIBUTING.md or SECURITY.md if present. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Above-the-Fold Rule: Name + 1-sentence pitch + install command + minimal example must fit within the first 80-100 lines of Markdown.
- Zero Dead Commands: Every code block in the README must be tested verbatim in a clean environment before merging.
- Badge Budget: Never exceed 6 badges; remove vanity badges that do not inform build health, version, or license.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Burying installation instructions below lengthy architecture essays or contributor lists.
- [!] Using dummy tokens like `<your-key>` without explaining where to obtain the value or how to run locally without one.
- [!] Duplicating full API reference tables inside the README instead of linking to versioned documentation.

### Verification Checklist
- [ ] Complete `README.md` with hero block, prerequisites, install commands, quickstart, config table, and footer.
- [ ] Verified that every shell and code snippet runs cleanly on a fresh environment.
- [ ] Confirmed all relative links (`docs/`, `CONTRIBUTING.md`, `LICENSE`) resolve to existing files.
- [ ] Checked Markdown rendering for clean headings, fenced language tags, and ASCII-only punctuation.
