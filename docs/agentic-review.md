# Agentic review — TSIS #01 (Task 7)

- **Date:** 2026-12-06, ~19:10 – 19:40 (Asia/Almaty)
- **Reviewer:** an independent Claude Code sub-agent (Claude Opus 5.5), started in a fresh
  context. It had not seen the implementation conversation. It could only read files and
  run checks; it changed nothing.
- **Context given to it:** `AGENTS.md`, `docs/requirements.md`, `.claude/skills/pixel-art-ui/SKILL.md`,
  `docs/privacy-ethics.md`, `git ls-files`, and the list of implementation files.
  The prompt is in `docs/ai-log.md` (AI-03), word for word.
- **Checks the reviewer ran itself:** rebuild from `tools/build.py` (byte-identical to the
  committed HTML), `html-validate` 0 errors, `check_i18n.py` 0 errors / 1 accepted warning,
  `privacy_scan.py` 0 HIGH, contrast ratios computed from `tokens.css`.
- **Result:** 20 findings (R-01 – R-20).
  - **Accepted:** 14
  - **Corrected:** 3 (R-01, R-07, R-09)
  - **Rejected:** 2 (R-08, R-17)
  - **Already fixed before the review report arrived:** 1 (R-18)
- **Who decided:** the student delegated implementation to the AI ("сам скопируй и все сам
  сделай"). The AI proposed the decisions below and applied them. **The student must read
  this table and confirm or change each decision.** See "Student confirmation" at the end.

Every finding below was reproduced before a decision was made. For each one, the AI opened
the cited file and line, then ran the relevant test or check. Each accepted or corrected
item has its own commit `review: R-NN …`. After all changes the full suite was run again:
**22 passed, 0 failed, 3 skipped**. The 3 skipped tests are live-only and run after deployment
(`docs/evidence/test-results.md`).

## Decisions

| R-ID | Axis | Finding (short) | Decision | Reason | Evidence | Commit |
|---|---|---|---|---|---|---|
| R-01 | Requirements | AC-08: three projects (Quat Gym, Gradecast, Pension Fund Evaluator) show no status. TC-08 only checked "≥ 2 values", so it could not notice. | **Corrected** | The finding is real. The suggested fix was to "add a status for each". That would need facts the student never gave, and inventing them is forbidden (CON-02, PE-05). Instead: AC-08 now says a status is shown only where the student confirmed one, and the change is logged in requirements §12. TC-08 was made stricter: it checks that the Role and Stack labels are present and that every value is non-empty. | TC-08 Pass; `docs/requirements.md` §12 | `9430bea` |
| R-02 | Requirements | FR-04 still asked for "one line per subject", which the student had dropped. | **Accepted** | The text was out of date. FR-04 was reworded to code, name, area and semester, and the change was logged in §12. Content inventory C-09 – C-16 were updated. | TC-08 Pass | `d1733c2` |
| R-03 | Requirements | `sitemap.xml` is in scope (B-13) but missing; robots.txt has no Sitemap line. | **Accepted** | A sitemap needs absolute URLs, and the live domain is not known yet. So `build.py --base-url https://<live>` now writes `sitemap.xml` (18 pages + start menu, with hreflang alternates) and adds the `Sitemap:` line. It runs once after deployment. | `python tools/build.py --base-url https://example.invalid` generates a valid file (checked, then discarded) | `d5e056b` |
| R-04 | Requirements | AC-16 (real 404 status) and NFR-05 (redirect, headers) cannot be tested on the local server. | **Accepted** | Added live-only tests: TC-23 (http → https 301), TC-25 (unknown URL → status 404 + GAME OVER) and TC-28 (CSP, nosniff, Referrer-Policy headers). They are skipped locally and run with `--base https://<live>`. | 3 tests skipped locally, as designed | `e5af8fb` |
| R-05 | Requirements / Privacy | The host's bot-protection cookie conflicts with "the site sets no cookies" and may need JS on the live host. | **Accepted** | NFR-04 was reworded to "the site's own code sets no cookies" and the host cookie is listed as a hosting limitation (§12, PE-07). A no-JS check on the live site is part of the post-deploy steps (`docs/launch.md`). | TC-19 Pass locally; live check pending | `9430bea` |
| R-06 | Requirements (originality) | The Russian contact heading and hint copied the wording of reference ref-01. | **Accepted** | Rewritten in our own words in all three languages: "Where to find me / Где меня найти / Мені қайдан табуға болады", plus a new form hint. Field labels such as "Имя" and "Email" are standard words and were kept. | `check_i18n.py` 0 errors; TC-09, TC-12 Pass | `bff39a5` |
| R-07 | Privacy | `docs/inspiration/ref-01.png` shows another student's full name and GitHub/LinkedIn handles. | **Corrected** | The name and handles were blurred in the current file, and PE-02 was updated. The original image is still inside earlier commits (`5fbc014` onward). Removing it from history means rewriting git history, which needs the student's permission. **Nothing has been pushed yet**, so the history can still be cleaned before the first push. | Visual check of the redacted PNG  **Done 2026-12-06 (student OK):** before the first push, `git filter-branch --index-filter` replaced the original image with the blurred one in every earlier commit; a scan of all 35 commits found no copy of the original blob. Commit ids from `5fbc014` onward changed and were updated in these docs.| `77233a5`; history cleaned 2026-12-06 before the first push (student OK) |
| R-08 | Security | No HSTS header; headers sit inside `<IfModule mod_headers.c>` and could silently disappear. | **Rejected** | HSTS on a free subdomain is risky. Browsers remember it for the whole `max-age`, so if the host's free SSL lapses or is re-issued late, visitors are locked out with no way to click through. The redirect in `.htaccess` already sends everyone to HTTPS. The `IfModule` wrapper stays because without it a missing module causes a 500 error on every page, which is worse than a missing header. The real risk, headers disappearing unnoticed, is covered by TC-28 on the live site. | TC-28 (live) | — |
| R-09 | Accessibility | Endless decorative motion with no in-page way to stop it (WCAG 2.2.2). | **Corrected** | Problem confirmed (`infinite` on twinkle, float, blink, wander). Instead of the suggested HUD toggle, which adds UI, state and three more translated strings, the reviewer's alternative was used and taken further. Twinkle runs once, the resume float twice, and the cursor blinks 5 times, all within 5 s. The bugs are paused and move only while the visitor hovers or focuses the QA zone. Reduced motion still turns everything off. | TC-14, TC-15 Pass | `5659d0f` |
| R-10 | Accessibility | Form field borders were 1.77:1 against the panel (WCAG 1.4.11 needs ≥ 3:1). | **Accepted** | New token `--field-line #8b8fc4` used for the borders, 5.09:1 against the panel. Red is kept for errors and gold for focus. | Ratio computed; TC-21 axe Pass | `5035d28` |
| R-11 | Accessibility | Some text is below 16 px (`--fs-small` 15 px, navigation sub-labels 13–14 px). | **Accepted** | `--fs-small` raised to 1rem; `.nav__plain` raised to 15 px, and 14 px on phones so the 3-column HUD still fits at 360 px (AC-01). | TC-04, TC-17 Pass | `c50d16f` |
| R-12 | Accessibility / FR-01 | The start-menu cursor showed on the first item, but Enter did nothing; arrow keys were blocked on the whole page. | **Accepted** | Enter with nothing focused now opens the highlighted item. Arrow keys are captured only when focus is on the page body or inside the menu. | TC-01, TC-03 Pass | `196ae43` |
| R-13 | Accessibility | The resume link announced a popup (`aria-haspopup`, `title`) even without JS, where it is a plain link. | **Accepted** | Both attributes were removed from the HTML. `feature-resume.js` adds them only when the dialog actually works. | TC-05, TC-20 Pass | `d1fecab` |
| R-14 | Requirements (AC-13) | A toast dropped from a full queue was still marked as seen and never shown. | **Accepted** | An achievement is now marked as seen only when its toast is queued. | TC-13 Pass | `29c5934` |
| R-15 | Requirements (FR-13) | FR-13 said "page margins"; the bugs live in a separate QA zone. | **Accepted** | FR-13 was reworded to match the better design, because the separate zone guarantees the bugs never cover content. The change is logged in §12. | TC-14 Pass | `9430bea` |
| R-16 | Maintainability | Hard-coded colours outside `tokens.css`; unused tokens. | **Accepted** | Added `--gold-hover` and `--backdrop`, removed the unused `--step-fast` and `--toast-time`. The toast duration stays in JS, where it is used. | `grep "#[0-9a-f]\{6\}"` finds colours only in tokens.css; TC-13 Pass | `19adb93` |
| R-17 | Maintainability | `root_index()` and `not_found()` repeat head markup; the email is repeated in three JSON strings. | **Rejected (for this iteration)** | The finding is correct, but the duplication is small (about 15 lines). It is covered by TC-18 (no broken links or assets) and does not affect visitors. Changing the generator two hours before the deadline risks breaking all 20 pages for no visible gain. It is left for the planned *refactoring* AI exchange, which will prove "no behaviour change" with the test suite before and after. The email in the "sent" message is the public contact address (PE-04), so repeating it leaks nothing. | — | — |
| R-18 | Maintainability | README, glossary, traceability, design-direction and tests docs referenced but missing. | **Accepted (already fixed)** | The reviewer read an older snapshot. These files were committed in `d1733c2` while the review was running. | `git ls-files docs README.md` | `d1733c2` |
| R-19 | Maintainability | The content inventory and backlog were out of date (facts marked "to confirm" that the student had confirmed). | **Accepted** | Each item was updated with its confirmed value and its source (AI-02, `docs/initial-prompt.md`), and the backlog statuses were set to Done. The proofreading boxes stay ☐ until the student proofreads. | `docs/content-inventory.md` | `d1733c2` |
| R-20 | Maintainability | A duplicate `.agents/skills/frontend-design` folder was committed. | **Accepted** | Removed from the index and added to `.gitignore`. | `git ls-files .agents` is empty | `7fedf3f` |

Also found while re-testing the review changes: **DEF-06**. TC-22 crashed with "Target closed"
because the test runner never closed its browser contexts. Fixed in `187b98c` (see
`docs/defects.md`).

## Checked by the reviewer, not counted as defects

- Gradecast role, football since 2017, Cisco as certificate issuer, Django + SQLite: all
  confirmed by the student in `docs/initial-prompt.md`.
- Identical kk/ru certificate titles (i18n warning): proper names.
- No personal photo: none was received; the pixel avatar is allowed by FR-02.

## Student confirmation

*To be filled in by the student:* for each row, "agree" or the change you want.
R-07 history cleanup: done with the student's OK on 2026-12-06. Still to decide: R-17
(do the refactoring exchange or leave as is?).

## Later change to R-09 (iteration 4, 2026-12-06)

The student asked for the background icons and the resume to move all the time. The R-09
correction ("every decorative motion stops within 5 s") is therefore replaced: motion now
runs continuously, and WCAG 2.2.2 (Pause, Stop, Hide) is met by a pause/play button in the
HUD that is remembered across pages (FR-16, AC-19, TC-30). "Reduce motion" still turns all
motion off (TC-15).

**Iteration 5 (same day):** the student removed the pause button. Continuous motion now has
no on-page pause, which does not meet WCAG 2.2.2; this is recorded as a known limitation
accepted by the student. The system "reduce motion" setting still stops every animation
(TC-15, TC-30).
