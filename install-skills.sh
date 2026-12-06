#!/usr/bin/env bash
# Installs external skills from skills.sh into THIS project for Claude Code.
# Requires Node.js 22.20+ (check: node -v). Run from the project root.
# Works the same in PowerShell: copy the npx lines one by one.
set -e

# Design craft — main "not a template" skill (Anthropic)
npx skills add anthropics/skills --skill frontend-design -a claude-code -y
# Playwright testing + screenshots for Task 6 (Anthropic)
npx skills add anthropics/skills --skill webapp-testing -a claude-code -y

# UI / accessibility audit against Web Interface Guidelines (Vercel)
npx skills add vercel-labs/agent-skills --skill web-design-guidelines -a claude-code -y

# Motion: build, find and review animations; stress-test UI with long / non-Latin text (Emil Kowalski)
npx skills add emilkowalski/skills --skill animate --skill review-animations --skill find-animation-opportunities --skill break-ui -a claude-code -y

# Second independent code reviewer for Task 7 (Matt Pocock) — optional
npx skills add mattpocock/skills --skill code-review -a claude-code -y

echo "Done. Installed skills:"
npx skills list
