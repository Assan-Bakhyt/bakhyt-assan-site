---
name: qa-traceability
description: Plan, run and document TSIS testing (Task 6) — ≥12 tests across all required categories, automated checks (HTML validator, accessibility, Lighthouse, Playwright screenshots), manual test with another person, defect log, security review and the requirements traceability table AC → test → result. Use after implementation, after deployment, and before submission.
---

# Testing, security and quality (Task 6)

If the `webapp-testing` skill is installed, use it for Playwright runs and
screenshots. Store all evidence in `docs/evidence/` and link it from the tables.

## 1. Test cases — `docs/tests.md` (≥ 12, cover EVERY category)

| Category (TSIS) | Example test |
|---|---|
| Navigation | TC-01 every menu item opens the correct page in each language |
| Language switching | TC-02 switching on an inner page keeps the same page; TC-03 all 3 languages complete (check_i18n.py passes) |
| Responsive | TC-04 no horizontal scroll at 360 / 768 / 1440 px (screenshots) |
| Links | TC-05 no broken internal/external links, no missing assets |
| Forms | TC-06 contact form: empty/invalid email shows message in the page language; valid input opens mail client |
| Accessibility | TC-07 keyboard-only navigation + visible focus; TC-08 automated a11y scan 0 critical issues; alt on all images |
| Browser compatibility | TC-09 Chrome + Firefox (or Safari/Edge) desktop and one mobile browser |
| Error handling | TC-10 unknown URL shows the 404 page with links back; JS disabled → content still readable |
| Deployed-site | TC-11 HTTPS works and http redirects; TC-12 Kazakh letters render correctly on the hosted site |
| Signature features | TC-13+ one per feature, incl. reduced-motion behaviour |

Each test: ID · linked AC/FR/NFR · steps · expected · actual · result (Pass/Fail) ·
evidence (screenshot/log path) · date · environment (local / deployed).

## 2. Automated checks (run, save output to `docs/evidence/`)

```bash
npx -y html-validate "site/**/*.html"            > docs/evidence/html-validate.txt
npx -y pa11y-ci --sitemap <url>/sitemap.xml       # or: npx -y pa11y <url>/kk/
npx -y lighthouse <url>/ru/ --form-factor=mobile --output html --output-path docs/evidence/lighthouse-ru-mobile.html
python3 .claude/skills/trilingual-i18n/scripts/check_i18n.py site > docs/evidence/i18n.txt
python3 .claude/skills/privacy-guard/scripts/privacy_scan.py .    > docs/evidence/privacy.txt
```
Playwright: screenshot every page × 3 languages × (360, 1440) px.

## 3. Manual user testing (with at least one other person)

Give the tester 3-4 tasks ("find where the student studied before KBTU, in Kazakh",
"send a message", "switch to English on the projects page"). Record: tester role
(no private data), tasks, observations, problems, quotes, fixes made →
`docs/user-test.md`.

## 4. Defect log — `docs/defects.md`

DEF-NN · found by (test ID / tester / agent) · severity · description · fix commit ·
retest result.

## 5. Security & dependability review — `docs/security.md`

HTTPS + redirect, input validation (client-side, no server processing), no secrets
in repo, authentication (state "not implemented — out of scope" if none), graceful
failure (404, no-JS, fonts fallback), backup of source (Git remote + release zip),
third-party scripts (prefer none).

## 6. Traceability table — `docs/traceability.md`

| AC | User story | FR/NFR | Test(s) | Result | Evidence |
|---|---|---|---|---|---|

EVERY AC must appear with at least one executed test. Flag any AC without a
test as an error and add the missing test.

## Done when

≥ 12 executed tests, all categories covered, every AC traced, defects logged with
fixes, security review written, evidence files saved.
