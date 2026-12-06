# Traceability — requirement → design → code → test → result

Every acceptance criterion has at least one executed test. Evidence:
`docs/evidence/test-results.md` (automated run, 2026-12-06).

| AC | User story | FR / NFR | Design / code | Test(s) | Result |
|---|---|---|---|---|---|
| AC-01 | US-01 | FR-02 | `tools/build.py` `body_index`, `components.css` title screen, DEF-01 fix in `layout.css` | TC-04 | Pass (after DEF-01) |
| AC-02 | US-01 | FR-11 | `feature-resume.js`, `<dialog id="resume-dialog">` | TC-05, TC-22 | Pass |
| AC-03 | US-02 | FR-01, FR-10 | `feature-start-menu.js`, `site/index.html` | TC-01 | Pass |
| AC-04 | US-02 | FR-10 | DD-02, language switcher in `header()` | TC-02 | Pass |
| AC-05 | US-02 | FR-01, NFR-03 | plain links in `root_index()` | TC-03 | Pass |
| AC-06 | US-03 | FR-03 – FR-08, FR-10, FR-17, NFR-02 | HUD `<ol>` navigation (in the menu drawer), translated `<title>`/description | TC-06, `check_i18n.py` | Pass |
| AC-07 | US-03 | FR-03, NFR-04 | `body_education`, `content/*.json` | TC-07 | Pass |
| AC-08 | US-04 | FR-04, FR-05 | `body_portfolio` | TC-08 | Pass |
| AC-09 | US-05 | FR-08, FR-09 | `feature-contact-form.js` | TC-09 | Pass |
| AC-10 | US-05 | FR-09 | `feature-contact-form.js` `EMAIL_RE` | TC-10 | Pass |
| AC-11 | US-05 | FR-09, NFR-04 | DD-04 mailto | TC-11 | Pass (after DEF-02 test fix) |
| AC-12 | US-06 | FR-08, NFR-04 | `#privacy` section | TC-12 | Pass |
| AC-13 | US-07 | FR-12 | `feature-toasts.js`, `.toast-region` | TC-13 | Pass |
| AC-14 | US-07 | FR-13 | `feature-timeline.js`, `.timeline` (components.css), `timeline_items()` (build.py) | TC-14, TC-20 | Pass |
| AC-19 | US-07 | FR-16 | `.tech-sky__icon` / `.resume__sprite` animations, `@view-transition` (base.css) | TC-30, TC-15 | Pass |
| AC-18 | US-07 | FR-15 | `feature-theme.js`, `:root[data-theme="light"]` (tokens.css) | TC-29, TC-21 | Pass |
| AC-20 | US-03 | FR-17 | `header()` drawer (build.py), `feature-menu.js`, `.js .drawer` (layout.css) | TC-31, TC-20, TC-21 | Pass |
| AC-15 | US-07 | NFR-03 | `base.css` reduced-motion block, `feature-toasts.js` | TC-15 | Pass |
| AC-16 | US-08 | FR-14 | `site/404.html`, `.htaccess ErrorDocument` | TC-16 (local), TC-25 (live) | Pass locally · live pending |
| AC-17 | US-09 | NFR-01, NFR-08 | `layout.css` grids, `overflow-wrap` | TC-17 | Pass |

## NFR coverage

| NFR | Test(s) / check | Result |
|---|---|---|
| NFR-01 Responsiveness | TC-04, TC-17 | Pass |
| NFR-02 Usability | TC-06, TC-22, TC-27 (manual) | Pass · manual pending |
| NFR-03 Accessibility | TC-05, TC-14, TC-15, TC-20, TC-21; Lighthouse in TC-26 | Pass · Lighthouse pending |
| NFR-04 Privacy | TC-07, TC-11, TC-12, TC-19, `privacy_scan.py` 0 HIGH | Pass |
| NFR-05 Security | TC-19, `docs/security.md`, TC-23 (HTTPS live), TC-28 (headers live) | Pass · live pending |
| NFR-06 Performance | TC-26 (Lighthouse, live) | Partly met: LCP 2.2 s ✓, 291 KiB ✓, Performance 76 < 90 ✗ (DEF-11, open) |
| NFR-07 Maintainability | TC-18, TC-32, `html-validate` 0 errors, `check_i18n.py` 0 errors | Pass |
| NFR-08 Localisation | `check_i18n.py`, TC-24 (live Kazakh letters) | Pass · live pending |

## Signature features

| Feature | FR | Test |
|---|---|---|
| Floating resume | FR-11 | TC-05, TC-22 |
| Start-menu language select | FR-01 | TC-01, TC-03 |
| Achievement toasts | FR-12 | TC-13, TC-15 |
| Timeline | FR-13 | TC-14, TC-20 |
| Light / dark theme | FR-15 | TC-29, TC-21 |
| Living background | FR-16 | TC-30, TC-15 |
| Menu drawer | FR-17 | TC-31, TC-20 |
| GAME OVER page | FR-14 | TC-16, TC-25 |
