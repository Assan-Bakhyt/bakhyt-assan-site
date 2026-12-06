# Defect log

| ID | Found by | Severity | Description | Fix (commit) | Retest |
|---|---|---|---|---|---|
| DEF-01 | TC-04 (automated) | Medium | On a 360 × 740 phone the Kazakh title screen intro ended at 848 px, below the first screen: the HUD (2-column navigation, 290 px) and the ×8 avatar used too much height. AC-01 failed for kk (ru/en were borderline). | `e63758e` — on ≤ 520 px the HUD uses 3 columns with smaller labels; avatar ×6, resume ×4, smaller name and intro | TC-04 Pass for kk, ru, en (`docs/evidence/test-results.md`) |
| DEF-02 | TC-11 (automated) | Low (test defect) | TC-11 counted every request after submitting the form; an achievement toast loaded `trophy.svg`, so the test failed although the form sent nothing. | `f44104f` — the test now counts only requests that can carry data (non-GET, fetch, XHR, document) | TC-11 Pass |
| DEF-03 | Screenshot review (AI) | Low | Desktop Inventory: in narrow subject slots the value "Программирование" did not fit next to its label and was clipped. | `a6e05fc` — label and value flow on one line and wrap by words | Visual check at 1280 px; TC-17 Pass |
| DEF-04 | Screenshot review (AI) | Low | 360 px: the fifth bug in the QA zone moved partly outside the field. | `a6e05fc` — bugs spread over 62 % of the width, shorter wander path | Visual check at 360 px |
| DEF-05 | `check_i18n.py` | Low | The project list in the resume dialog was identical in en, ru and kk (flagged as untranslated). | `a6e05fc` — joined with the language's own "and / и / және" | `check_i18n.py` 0 errors |
| DEF-06 | Re-test after the agentic review (automated) | Low (test defect) | TC-22 (Firefox/WebKit) crashed at random with "Target closed": the runner opened a new browser context for every page and never closed them, so later tests ran out of resources. The site was not affected. | `187b98c` — every context is closed after each test | Full suite: 22 passed, 0 failed, 3 skipped (live-only) |
| DEF-07 | Re-test after iteration 4 (automated) | Low (test defect) | TC-29 reported "switch did not change the theme": since iteration 4 the theme changes inside a View Transition, one frame after the click, but the test read it at once. The site was not affected (screenshot of the theme circle shows the switch working). | `33c3d11` — TC-29 waits for `data-theme` to change and for the 0.7 s circle to end | Full suite: 24 passed, 0 failed, 3 skipped (live-only) |

Agentic-review findings that led to changes are recorded in `docs/agentic-review.md`
with their own commits.
