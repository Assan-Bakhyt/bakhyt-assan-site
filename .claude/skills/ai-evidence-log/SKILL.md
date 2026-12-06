---
name: ai-evidence-log
description: Keep the AI-use record required by the TSIS (03_AI_Evidence.pdf and Task 7) — log every meaningful AI exchange with tool, model, date, exact prompt, response, problems found, changes made and verification. Use automatically after finishing any planning, implementation, testing, debugging, refactoring or review task, and when the student asks to prepare AI evidence.
---

# AI evidence log

The TSIS needs **at least 6 meaningful exchanges** covering: planning,
implementation, testing, debugging, refactoring, review — with exact prompts and
complete responses plus the student's evaluation. Evidence that is not recorded
during the work is almost impossible to reconstruct later.

## After each meaningful task, append to `docs/ai-log.md`

```markdown
## AI-NN · <category: planning | implementation | testing | debugging | refactoring | review>
- Date/time: 2026-12-06 18:40 (Asia/Almaty)
- Tool / model: Claude Code · <model name as shown by /status or /model>
- Context given: requirements IDs, files, constraints (context engineering)
- Exact prompt: (verbatim, in a fenced block)
- Response summary: 3-5 lines; full response → docs/ai-transcripts/AI-NN.md
- Output used: which files/commits (commit hash)
- Problems found: what was wrong, missing, fabricated or insecure
- Changes made by the student: …
- Verification: how it was checked (test ID, validator, browser, person)
- Student evaluation: useful / partly / not useful — why
```

Also keep the first ever prompt verbatim in `docs/initial-prompt.md` together
with a screenshot path of the first usable output (Task 4 requirement).

## Rules

- Copy prompts **verbatim**; never "clean up" or rewrite them afterwards.
- Remind the student to save full transcripts: Claude Code's `/export` command
  can write the conversation to a file; store them in `docs/ai-transcripts/`.
- Exchanges from other tools (Bolt, ChatGPT, Claude.ai chat) are logged the
  same way with their tool/model names.
- "Student evaluation" and "Changes made" must reflect what the student actually
  did — ask if unsure; never invent it.
- Keep a running counter at the top of `docs/ai-log.md`:
  `Coverage: planning ✓ · implementation ✓ · testing ☐ · debugging ☐ · refactoring ☐ · review ☐`

## Done when

≥ 6 entries, all six categories ticked, each linked to a full transcript.
