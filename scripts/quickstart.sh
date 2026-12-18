#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="401"
SKILL_SLUG="doc-readme-open-source-excellence"
REPO_URL="https://github.com/vbc-official/doc-readme-open-source-excellence.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Project Name & One-Liner" "Exact package or repository name and a single-sentence statement of what problem it solves and for whom."
  printf '  - %s: %s\n' "Target Audience & Runtime" "Primary user persona (e.g., Node.js backend engineers) and supported OS, language, or runtime versions."
  printf '  - %s: %s\n' "Install & Quickstart Code" "Verified package manager commands and a minimal, self-contained runnable snippet with expected output."
  printf '  - %s: %s\n' "License & Community Links" "SPDX license identifier, issue tracker URL, and link to CONTRIBUTING.md or SECURITY.md if present."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Complete `README.md` with hero block, prerequisites, install commands, quickstart, config table, and footer."
  printf '%s\n' "2. [ ] Verified that every shell and code snippet runs cleanly on a fresh environment."
  printf '%s\n' "3. [ ] Confirmed all relative links (`docs/`, `CONTRIBUTING.md`, `LICENSE`) resolve to existing files."
  printf '%s\n' "4. [ ] Checked Markdown rendering for clean headings, fenced language tags, and ASCII-only punctuation."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
