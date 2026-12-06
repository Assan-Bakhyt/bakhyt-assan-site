# Automated test results — 2026-12-06 22:00 (Asia/Almaty)

Target: `http://localhost:8790` · Runner: `python tests/run_tests.py` · Chromium (TC-22: Firefox, WebKit)

**26 passed · 0 failed · 3 skipped**

| Test | Title | Covers | Result | Note |
|---|---|---|---|---|
| TC-01 | Start menu: ↓ + Enter opens the Kazakh home page | AC-03, FR-01 | PASS |  |
| TC-02 | Language switcher keeps the current page (ru/education → en/education) | AC-04, FR-10 | PASS |  |
| TC-03 | Without JavaScript the start menu is three working links | AC-05, NFR-03 | PASS |  |
| TC-04 | Title screen at 360×740: name, role and goal visible without scrolling (all languages) | AC-01, FR-02 | PASS |  |
| TC-05 | Floating resume: click/Space opens the dialog, Esc closes and returns focus | AC-02, FR-11 | PASS |  |
| TC-06 | Navigation: all six pages open from the menu (two clicks); titles and descriptions translated | AC-06, FR-10, FR-17, NFR-02 | PASS |  |
| TC-07 | Education shows school No. 12 (2024) and KBTU IS 3rd year; no grades anywhere | AC-07, FR-03, NFR-04 | PASS |  |
| TC-08 | Inventory: 6 projects, each with name, description, stack and role; GitHub link present | AC-08, FR-04, FR-05 | PASS |  |
| TC-09 | Form: empty submit shows three errors in the page language, focus on the name field | AC-09, FR-09 | PASS |  |
| TC-10 | Form: email 'abc@' gives an email error only | AC-10, FR-09 | PASS |  |
| TC-11 | Form: valid data opens mailto, makes no network request, stores nothing | AC-11, FR-09, NFR-04 | PASS |  |
| TC-12 | Privacy statement on the Save point page in all three languages | AC-12, FR-08 | PASS |  |
| TC-13 | Achievement toast: appears on scroll, is announced politely, not repeated | AC-13, FR-12 | PASS |  |
| TC-14 | Timeline: 6 events in each language; > and < scroll it with the keyboard | AC-14, FR-13 | PASS |  |
| TC-15 | Reduced motion: nothing animates and no toasts appear | AC-15, NFR-03 | PASS |  |
| TC-16 | GAME OVER page links to the home page in KK, RU and EN | AC-16, FR-14 | PASS |  |
| TC-17 | No horizontal scrolling at 360, 768, 1280, 1920 px on all 20 pages | AC-17, NFR-01 | PASS |  |
| TC-18 | No broken internal links or missing assets | NFR-07, DoD | PASS |  |
| TC-19 | Privacy: no third-party requests and no cookies set by the site | NFR-04, NFR-05 | PASS |  |
| TC-20 | Without JavaScript all content is readable; timeline scrolls, JS-only buttons hidden | NFR-03 | PASS |  |
| TC-21 | Accessibility: axe-core finds no serious or critical violations (dark and light theme) | NFR-03, FR-15 | PASS |  |
| TC-29 | Theme: follows the system, the switch toggles it, the choice is kept on other pages | AC-18, FR-15 | PASS |  |
| TC-30 | Motion: background icons and resume keep moving after 2.5 s; reduced motion stops them | AC-19, FR-16 | PASS |  |
| TC-31 | Menu drawer: sections, languages and theme hidden until MENU; focus, Esc, backdrop, inert page | AC-20, FR-17 | PASS |  |
| TC-32 | Re-upload safe: every link to our CSS, JS and images carries ?v=<hash> of the current file | DEF-08, NFR-07 | PASS |  |
| TC-22 | Browsers: title screen and resume dialog work in Firefox and WebKit | NFR-02, browsers | PASS |  |
| TC-23 | Live: http:// redirects to https:// (301) | NFR-05 | SKIP | live-only: run with --base https://<live-url> |
| TC-25 | Live: unknown URL answers 404 with the GAME OVER page | AC-16, FR-14 | SKIP | live-only: run with --base https://<live-url> |
| TC-28 | Live: security headers present (CSP, nosniff, Referrer-Policy) | NFR-05 | SKIP | live-only: run with --base https://<live-url> |
