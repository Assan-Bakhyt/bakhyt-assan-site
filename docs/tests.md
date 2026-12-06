# Test plan and results — TSIS #01

- Runner: `python tests/run_tests.py --axe <path to axe.min.js>` (Playwright 1.62, Python).
  Add `--base https://<live-url>` to run the same tests on the deployed site.
- Environment (local): Windows 11, Python `http.server` serving `site/`;
  Chromium 151, Firefox 153, WebKit 26.5 (TC-22). Date: 2026-12-06.
- Latest automated run: `docs/evidence/test-results.md` — **26 passed, 0 failed, 3 skipped (live-only)**.
- Live run on https://bakhyt.infinityfreeapp.com: `docs/evidence/test-results-live.md` — **29 passed, 0 failed, 0 skipped**.
- Other automated checks: `docs/evidence/html-validate.txt`, `docs/evidence/i18n.txt`,
  `docs/evidence/privacy.txt`.
- Viewport for "mobile" tests: 360 × 740.

## Coverage of TSIS test categories

| Category | Tests |
|---|---|
| Navigation | TC-06 |
| Language switching | TC-01, TC-02, TC-03, `check_i18n.py` |
| Responsive | TC-04, TC-17 |
| Links | TC-18, TC-32 (re-upload safe asset links) |
| Forms | TC-09, TC-10, TC-11 |
| Accessibility | TC-05, TC-14, TC-15, TC-20, TC-21 (dark + light), TC-29, TC-31 |
| Browsers | TC-22 (Firefox, WebKit) + all others in Chromium |
| Error handling | TC-16, TC-20 |
| Deployed-site checks | TC-23 – TC-26, TC-28 (run after deployment; TC-23, TC-25, TC-28 automated) |
| Signature features | TC-01 (start menu), TC-05 (resume), TC-13 (toasts), TC-14 (timeline), TC-15 (reduced motion), TC-29 (theme), TC-30 (motion), TC-31 (menu drawer) |
| Manual test with another person | TC-27, see `docs/user-test.md` |

## Test cases

| ID | Covers | Steps | Expected | Actual | Result |
|---|---|---|---|---|---|
| TC-01 | AC-03, FR-01 | Open `/index.html`, press ↓, press Enter | First item "Қазақша" focused; `/kk/index.html` opens with `lang="kk"` | As expected | Pass |
| TC-02 | AC-04, FR-10 | Open `/ru/education.html`, open MENU, click ENG | `/en/education.html` opens, ENG has `aria-current` | As expected | Pass |
| TC-03 | AC-05 | JS disabled; open `/index.html`; click РУС | Three links `kk/ ru/ en/index.html`; Russian home opens | As expected | Pass |
| TC-04 | AC-01, FR-02 | 360×740; open `/{kk,ru,en}/index.html`; measure name, role, intro | All three end above 740 px | First run: kk intro ended at 848 px → **DEF-01**; after fix `e63758e`: as expected | Pass (retest) |
| TC-05 | AC-02, FR-11 | Click resume; check focus; Esc; press Space; click Close | Dialog opens with focus inside; Esc closes, focus back on resume; Space opens; Close closes | As expected | Pass |
| TC-06 | AC-06, FR-17, NFR-02 | In each language open MENU and click each of the six sections | Each page opens from the menu, marked current; title differs per language; description present | As expected | Pass |
| TC-07 | AC-07, FR-03, NFR-04 | Read Education text; scan all 18 pages | School No. 12, Karaganda Region, 2024, IS, 3rd year present; no "GPA", "/4.0" anywhere | As expected | Pass |
| TC-08 | AC-08, FR-04, FR-05 | Open Inventory in 3 languages | 8 subjects, 6 projects each with name, role, stack; GitHub link; no percentages | As expected | Pass |
| TC-09 | AC-09, FR-09 | Submit empty form in kk, ru, en | 3 errors in page language, `aria-invalid`, focus on name | As expected | Pass |
| TC-10 | AC-10, FR-09 | ru form: name, email `abc@`, message; submit | Only the email error, with the "format" text | As expected | Pass |
| TC-11 | AC-11, FR-09, NFR-04 | en form with valid data; submit; record requests | No error, status "email app is opening", no POST/fetch/XHR/document request, localStorage empty | First run flagged a toast image request — test was too strict (**DEF-02**, test defect); fixed: as expected | Pass (retest) |
| TC-12 | AC-12, FR-08 | Open Save point in 3 languages | Privacy statement (> 200 chars, mentions cookies); no `tel:` link; Telegram link `t.me/Sandew` present | As expected | Pass |
| TC-13 | AC-13, FR-12 | Open `/en/portfolio.html`, wait; reload | Toast "Achievement unlocked: …" in `aria-live="polite"` region; not repeated after reload in the same tab | As expected | Pass |
| TC-14 | AC-14, FR-13 | `/kk/`, `/ru/`, `/en/index.html`: count events; focus `>`, Enter; focus `<`, Enter | 6 events, 1 marked planned; `<` disabled at start; Enter on `>` scrolls, Enter on `<` scrolls back | As expected | Pass |
| TC-15 | AC-15, NFR-03 | Reduced motion on; open title, inventory, start menu; scroll | `document.getAnimations()` is empty; no toast | As expected | Pass |
| TC-16 | AC-16, FR-14 | Open `/404.html` | "GAME OVER" heading; links to `/kk/`, `/ru/`, `/en/` home | As expected (local); real 404 status → TC-25 | Pass |
| TC-17 | AC-17, NFR-01 | All 20 pages at 360, 768, 1280, 1920 px | `scrollWidth` ≤ viewport width | As expected | Pass |
| TC-18 | NFR-07, DoD | Visit every page, collect internal links, request each | No response ≥ 400, no missing asset | As expected | Pass |
| TC-19 | NFR-04, NFR-05 | Open 4 pages; record request hosts and cookies | Only same-origin requests; no cookies set by the site | As expected | Pass |
| TC-20 | NFR-03 | JS disabled: title screen and inventory in 3 languages | Intro visible, 6 timeline events readable and scrollable, arrows and theme switch hidden, 6 projects listed | As expected | Pass |
| TC-21 | NFR-03, FR-15 | axe-core 4.14 on all 20 pages (reduced motion), dark and light theme | 0 serious / critical violations | As expected | Pass |
| TC-30 | AC-19, FR-16 | `/ru/index.html`: wait 2.5 s, count running animations; open again with reduced motion | ≥ 13 animations still running, no pause button, no console errors; with reduced motion 0 animations | As expected | Pass |
| TC-31 | AC-20, FR-17 | `/kk/plans.html` at 1280 and 360 px: check MENU; click it; Esc; open again, click the dimmed page | Sections and theme switch hidden at start, button says "Мәзір"; after the click `aria-expanded="true"`, focus on the current section, languages and theme switch visible, `main` inert, panel inside the screen; Esc closes and returns focus; click outside closes; no console errors | As expected (axe also run with the panel open: 0 violations) | Pass |
| TC-29 | AC-18, FR-15 | System light; `/en/index.html`: open MENU; check theme, label; Enter on switch; open `/ru/contact.html` | Light at start, label "Switch to dark theme"; dark after Enter; still dark on the next page, label in Russian; no console errors | As expected | Pass |
| TC-32 | DEF-08, NFR-07 | Read all 20 built pages; for every `src`/`href` to `assets/` compare `?v=` with the MD5 of the file | Every link carries `?v=` equal to the first 8 hex digits of the current file's hash | As expected (fails when a link has no version: checked by removing one) | Pass |
| TC-22 | NFR-02, browsers | Firefox 153 and WebKit 26.5: open `/en/index.html`, open resume, Esc | Dialog opens, no JS errors | As expected | Pass |
| TC-23 | NFR-05, deployed | Request `http://bakhyt.infinityfreeapp.com/en/index.html` without following redirects | 301 to `https://…`; valid certificate | 301, Location https:// (after DEF-10 test fix) | Pass |
| TC-24 | NFR-08, deployed | Open `/kk/index.html` and `/kk/life.html` on the live site, screenshot | Kazakh letters ә ғ қ ң ө ұ ү һ і render in the site fonts | All letters on the pages render in Press Start 2P / Tiny5 / IBM Plex Sans (`docs/evidence/deployed/`) | Pass |
| TC-25 | AC-16, deployed | Open `https://bakhyt.infinityfreeapp.com/no-such-page` | Status 404, GAME OVER page | 404 + GAME OVER | Pass |
| TC-26 | NFR-06, deployed | Lighthouse 12.8 mobile on `/ru/index.html` | Performance ≥ 90, Accessibility ≥ 90, LCP < 2.5 s, ≤ 600 KB | Performance 76, Accessibility 100, LCP 2.2 s, 291 KiB; main losses: host bot-check redirect ~770 ms, main-thread work 4.0 s, no HTTP/2 / compression | **Fail (Performance)** — DEF-11, open |
| TC-27 | NFR-02, manual | Another person does the tasks in `docs/user-test.md` | Finds contact page and language switch in < 30 s each | — | Pending (student) |
| TC-28 | NFR-05, deployed (R-04) | `python tests/run_tests.py --base https://bakhyt.infinityfreeapp.com` | `Content-Security-Policy`, `X-Content-Type-Options: nosniff`, `Referrer-Policy` present on `/en/index.html` | All three present | Pass |

`python tests/run_tests.py --base https://<live-url>` runs TC-01 – TC-22 on the live site
plus the live-only TC-23 (HTTP → HTTPS 301), TC-25 (status 404) and TC-28 (security headers),
added after agentic review R-04. Locally these three are skipped. TC-24, TC-26 and TC-27 stay manual.
