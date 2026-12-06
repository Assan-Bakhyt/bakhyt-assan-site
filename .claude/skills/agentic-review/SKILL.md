---
name: agentic-review
description: Run the TSIS agentic code review (Task 7) — an independent reviewer agent checks the code against requirements, security, accessibility and maintainability; the student verifies each finding and records ≥3 accepted, ≥1 corrected and ≥1 rejected suggestions with reasons and evidence. Use when the site is feature-complete, before final deployment.
---

# Agentic review (Task 7)

## 1. Run the reviewer in a fresh context

Spawn a sub-agent (Task/Agent tool) so the reviewer has not seen the
implementation conversation. Give it context, not a vague prompt:

- `docs/requirements.md` (FR/NFR/AC), `AGENTS.md`, `docs/design-direction.md`
- repository map (`git ls-files`) and the relevant files
- the instruction below

Reviewer instruction (log it verbatim in `docs/ai-log.md` as a "review" entry):

> Review this static personal website against four axes:
> 1) Requirements — is every FR/NFR/AC actually met? cite the AC ID.
> 2) Security & privacy — HTTPS assumptions, input validation, secrets,
>    third-party scripts, private data exposure.
> 3) Accessibility — semantics, headings, alt, contrast, keyboard, focus,
>    reduced motion, lang attributes.
> 4) Maintainability — duplication, dead code, naming, CSS organisation,
>    unused dependencies, placeholder or fabricated content.
> For each finding give: ID (R-NN), axis, severity, file:line, evidence,
> concrete suggested fix. Do not fix anything yourself. At least 10 findings
> if they genuinely exist; do not invent problems.

The `code-review` skill from mattpocock/skills (if installed) and the
`web-design-guidelines` skill can be used as additional reviewers; log them too.

## 2. Verify every important finding yourself (with the student)

Reproduce each finding (open the file, run the validator, test in browser).
Classify:

- **Accepted** — correct, implemented as suggested (need ≥ 3)
- **Corrected** — the problem is real but the suggested fix was wrong/incomplete;
  a different fix was applied (need ≥ 1)
- **Rejected** — the finding is wrong or not worth it in this scope (need ≥ 1),
  e.g. "add a backend form" rejected because InfinityFree free plan + privacy scope

## 3. Record in `docs/agentic-review.md`

| R-ID | Axis | Finding | Decision | Reason | Evidence (test/screenshot) | Commit |
|---|---|---|---|---|---|---|

Each accepted/corrected item → its own commit `review: R-03 add focus styles`.
Re-run the affected tests and update `docs/tests.md` / `docs/defects.md`.

## Never

Do not fabricate decisions the student didn't make; do not mark a finding
"verified" without actually reproducing it.
