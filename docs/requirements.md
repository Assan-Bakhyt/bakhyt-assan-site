# Requirements baseline — TSIS #01 personal website of Bakhyt Assan

CSCI2208 Software Engineering, KBTU · Baseline v1.0 · 2026-12-06
Stable IDs: FR-NN, NFR-NN, US-NN, AC-NN. IDs are never renumbered; removed items are
marked *withdrawn* and logged in "Changes after checkpoints".

## 1. Product in one sentence

A static, trilingual (Kazakh / Russian / English) personal website that presents
Bakhyt Assan — 3rd-year Information Systems student at KBTU — as a small original
pixel-art retro game: title screen, levels, inventory, achievements, quest log,
save point and GAME OVER page.

## 2. Target audience

| Audience | Who | Priority |
|---|---|---|
| A1 Recruiters | People hiring interns for QA, Java/Spring backend and AI engineering roles (summer 2027) | Primary |
| A2 Teacher / assessors | CSCI2208 teacher checking TSIS #01 content and quality | Primary |
| A3 Peers | KBTU students, hackathon teammates, student-council contacts | Secondary |
| A4 Kazakh- and Russian-speaking visitors | Any of the above reading in kk or ru | Cross-cutting |

## 3. User goals

- **A1:** in under a minute, understand who Bakhyt is, what Bakhyt can do (projects,
  role, stack) and how to get in touch.
- **A2:** find every required section in all three languages and check that the
  content is real, complete and private data is protected.
- **A3:** look at the projects and activities and send a message.
- **A4:** read the whole site in their own language without switching back.

## 4. Scope

In scope:
- Root `index.html`: title screen with start-menu language select.
- The same six pages in `kk/`, `ru/`, `en/`: `index` (title screen), `education`
  (levels), `portfolio` (inventory: subjects and projects), `life` (achievements
  and side quests: hobbies, achievements, extracurricular), `plans` (quest log),
  `contact` (save point: links, form, privacy statement).
- `404.html` (GAME OVER), `.htaccess`, `robots.txt`, `sitemap.xml`.
- Signature features: floating resume dialog, start-menu language select,
  achievement toasts, timeline, light/dark theme.
- Desktop and mobile layouts (from 360 px).
- Deployment to an InfinityFree free subdomain over HTTPS.

## 5. Constraints

| ID | Constraint |
|---|---|
| CON-01 | Static hosting on InfinityFree free plan: no build step on the server; outgoing mail from PHP is not reliable on the free plan, so no server-side form handling. |
| CON-02 | Free tools only: vanilla HTML, CSS, JS; Python scripts for checks; no paid services. |
| CON-03 | Deadline: **2026-12-06 22:00 (Asia/Almaty)** — iterations are planned inside this day. |
| CON-04 | One developer (the student) using AI assistance; every line must be explainable by the student. |
| CON-05 | TSIS privacy rules: no phone, home address, grades/GPA, IIN, student ID, documents, other people's names or photos without permission. |
| CON-06 | Visual concept locked to original pixel-art (DD-01); fonts Press Start 2P, Tiny5, IBM Plex Mono, self-hosted (OFL 1.1). |
| CON-07 | Content must be true: only facts confirmed by the student (see `docs/content-inventory.md`). |

## 6. Risks

| ID | Risk | Likelihood / impact | Mitigation |
|---|---|---|---|
| RSK-01 | Deadline the same day: not all features finished | High / High | MoSCoW backlog; Iteration 1 delivers a complete deployable site with Must items only; signature features in Iteration 2. |
| RSK-02 | Kazakh text has spelling or grammar mistakes | Medium / Medium | Student proofreads every Kazakh string; glossary of fixed terms; `check_i18n.py` for completeness. |
| RSK-03 | Press Start 2P is wide: long Kazakh/Russian words overflow at 360 px | High / Medium | Pixel font only for short headings; body in IBM Plex Mono; `overflow-wrap`; test longest strings at 360 px (AC-17). |
| RSK-04 | Site looks similar to a template, a reference or another student's site (TSIS fails both authors) | Medium / High | Original sprites and layout; references used for mood only (`docs/inspiration/README.md`); review against DD-01. |
| RSK-05 | Game motion harms accessibility (vestibular issues, distraction, flashing) | Medium / Medium | `prefers-reduced-motion`, ≤ 1 blink per second, bug hunt never covers content (AC-15). |
| RSK-06 | InfinityFree problems: SSL certificate delay, account suspension, `.htaccess` limits | Medium / High | Deploy Iteration 1 early; keep a local zip; test HTTPS right after deploy. |
| RSK-07 | Oversharing or false claims through AI-generated text | Medium / High | `privacy_scan.py` before every commit; student approves every fact; see `docs/privacy-ethics.md`. |
| RSK-08 | Student's personal photo not supplied in time | Medium / Low | Pixel avatar sprite is the fallback; layout works with either. |

## 7. Exclusions (out of scope)

Login or accounts, backend, database, CMS, blog, comments, analytics, cookies,
tracking pixels, third-party embeds (maps, social widgets), external CDNs,
payments, sound effects (excluded for this release), pause menu (see backlog,
Won't), grades/GPA, teacher names, phone number, home address, IIN or
student ID, scans of certificates or other documents, teammates' names.

## 8. Functional requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-01 | **Start-menu language select (signature).** The root `index.html` shows a title screen with the name and a start menu `▶ ҚАЗАҚША / РУССКИЙ / ENGLISH`. The menu is operable with ↑/↓ and Enter, by mouse/touch, and works as three plain links when JS is off. | Must |
| FR-02 | **Title screen (home) in each language.** Shows the student's photo or pixel avatar, name, a one-line intro (Information Systems, KBTU, 3rd year; goal: QA engineer; confident in AI-assisted development) and a `PRESS START` link to the Education page, plus navigation to all sections. | Must |
| FR-03 | **Education — Levels.** LEVEL 01: Secondary school No. 12, Karaganda Region, graduated 2024. LEVEL 02: KBTU, Information Systems, 2024 – present, 3rd year. LEVEL 03: next level — internship, summer 2027. No grades. | Must |
| FR-04 | **Inventory — subjects.** 5–8 completed subjects, each with course code, official name, area tag and the semester it was completed; current-semester subjects (incl. Introduction to Machine Learning) are shown separately and labelled "in progress". No grades, no teacher names. *(changed 2026-12-06, see §12)* | Must |
| FR-05 | **Inventory — projects.** Each project (Smart Campus Room Availability Checker, ReqCheck, OneStep, Gradecast, Quat Gym, Pension Fund Evaluator) shows name, one-line description, stack, the student's role or "solo", status only when the student confirmed it. Instead of per-project links, one card says that all projects are on GitHub and links to github.com/Assan-Bakhyt. No invented metrics. *(changed 2026-12-06, see §12)* | Must |
| FR-06 | **Achievements & side quests.** Shows hobbies (football/futsal, reading, anime), achievements (3rd place, Winter Futsal Championship of the Republic of Kazakhstan 2019 with MFK SDYUSSHOR Saran; BCC-HUB x MNU FinTech Hackathon, Nov 2026 — participant; certificates by title only) and extracurricular activity (vice-president, KBTU dormitory student council). | Must |
| FR-07 | **Quest log — future plans.** Lists goals with a status label (active / planned): grow into a QA engineer; internship in QA, Java & Spring backend or AI engineering in summer 2027. Status is shown as text, not only colour. | Must |
| FR-08 | **Save point — contact.** Shows public email, LinkedIn and GitHub links, a privacy statement and a contact form with three required fields: name, email, message. No phone number. | Must |
| FR-09 | **Contact form validation.** On submit the form checks: name not empty; email in a valid format; message at least 10 characters. Errors appear next to each field in the page language and are linked with `aria-describedby`; focus moves to the first invalid field. A valid form opens the visitor's mail client (`mailto:`) with recipient, subject and message pre-filled; nothing is sent to or stored on any server. | Must |
| FR-10 | **Language switcher on every page.** A switcher (KK / RU / EN) on every page opens the *same* page in the chosen language; the current language is marked with `aria-current`. Every page has `<html lang>` set to `kk`, `ru` or `en`. | Must |
| FR-11 | **Floating resume (signature).** On the title screen a resume sprite floats (stepped animation). Click, Enter or Space opens a pixel dialog with a short CV summary (study, skills, projects, links to sections; no phone, address or grades). `Esc` and a close button close it and return focus to the sprite. Without JS the sprite is a link to the Inventory page. | Should |
| FR-12 | **Achievement unlocked toasts (signature).** The first time each main section scrolls into view, a toast "Achievement unlocked: <section>" (in the page language) appears for about 3 s, announced through `aria-live="polite"`. One toast at a time; each section only once per visit; no toasts when reduced motion is requested. | Should |
| FR-13 | **Timeline (signature, replaces the bug hunt in iteration 3).** A "Timeline" panel on the home page shows the student's path as a dotted level line with gem markers: 2017 football, 2019 MFK Saran / 3rd place, 2024 school → KBTU, 2026–2027 student council, Nov 2026 hackathon, summer 2027 internship (planned, shown as an empty gem). Date, category and label for each event in the page language. `<` and `>` buttons scroll it by one event; without JS it is a horizontally scrollable list. | Should |
| FR-15 | **Light / dark theme.** A sun/moon switch in the HUD changes the whole site between the night palette (default) and a day palette. First visit follows the system setting; the choice is kept in `localStorage` (no cookie) and used on every page. Both palettes meet WCAG AA contrast. Without JS the site stays in the dark theme. | Should |
| FR-16 | **Living background, pause and smooth page changes.** The faint icons of the real tech stack and the floating resume move up and down all the time (one cycle = 2 s, in hard steps). "Reduce motion" in the system settings stops it; there is no pause button (student decision, see Changes). Moving between pages uses a short stepped fade (cross-document View Transitions, where supported); switching the theme grows the new theme as a circle from the switch. "Reduce motion" turns all of this off too. | Should |
| FR-17 | **Menu drawer (iteration 6).** With JS, the HUD shows only the home link and one MENU button (Мәзір / Меню / Menu). It opens a side panel with the six screens (current one marked), the language switcher and the theme switch. Focus moves into the panel; Esc, the ✕ button or a click on the dimmed page closes it and returns focus to MENU; the page behind is `inert`. Without JS the same links are shown in the header as before. | Should |
| FR-14 | **GAME OVER (404).** Unknown URLs return `404.html` styled as "GAME OVER — CONTINUE?" with links to the home page in all three languages. | Must |

## 9. Non-functional requirements

| ID | Quality | Requirement (measurable) | Verification |
|---|---|---|---|
| NFR-01 | Responsiveness | Every page in every language has no horizontal scrolling and no clipped text at 360, 768, 1280 and 1920 px widths. | Playwright screenshots at 4 widths × 3 languages |
| NFR-02 | Usability | Every section is reachable from any page in ≤ 1 click through the main navigation; the current page is marked. In a manual test, a first-time visitor finds the contact page and switches language within 30 s each. | Manual test with another person |
| NFR-03 | Accessibility | Lighthouse Accessibility ≥ 90 (mobile) on every page type; text contrast ≥ 4.5:1; every interactive element is keyboard-operable with a visible focus ring; `prefers-reduced-motion: reduce` stops floating, blinking, wandering and toasts; all content is readable with JS disabled. | Lighthouse, keyboard-only test, DevTools emulation |
| NFR-04 | Privacy | `privacy_scan.py` reports 0 HIGH findings; the site's own code sets no cookies (the free host's bot-protection cookie is a documented hosting limitation) and the site makes no third-party requests (all requests same-origin, fonts self-hosted); none of the excluded data (section 7) appears on the site. | Scanner, DevTools Network/Application tabs |
| NFR-05 | Security | Site served only over HTTPS (HTTP redirects to HTTPS); `.htaccess` sends `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin` and a Content-Security-Policy allowing only `'self'` (no inline scripts); external links use `rel="noopener noreferrer"`; user input is never inserted as HTML; no secrets or credentials in the repository. | Response headers check, code review, scanner |
| NFR-06 | Performance | On the deployed site: Lighthouse Performance ≥ 90 (mobile) and LCP < 2.5 s for the home page; each page transfers ≤ 600 KB in total on first load; animations change only `transform` and `opacity`. | Lighthouse, DevTools Network |
| NFR-07 | Maintainability | `html-validate` reports 0 errors; `check_i18n.py` reports 0 errors; colours, sizes and fonts come from `tokens.css` (no inline styles); one JS file per feature; identical file names in `kk/`, `ru/`, `en/`; sprites rebuilt with one command (`tools/sprite2svg.py`). | Validators, code review |
| NFR-08 | Localisation | 100 % of visible text, page titles, meta descriptions, alt texts, form labels and error messages exist in kk, ru and en; Kazakh text uses the letters ә ғ қ ң ө ұ ү һ і rendered by the site fonts. | `check_i18n.py`, manual proofreading |

## 10. User stories and acceptance criteria

**US-01** — As a recruiter hiring QA/backend interns, I want to see on the first screen
who Bakhyt is and what Bakhyt is aiming for, so that I can decide in under a minute
whether to read further. *(FR-02, FR-11)*
- **AC-01:** Given a visitor opens `/en/index.html` on a 360 × 740 screen, when the page loads, then the name, "Information Systems, KBTU, 3rd year" and the career goal are visible without scrolling.
- **AC-02:** Given the title screen, when the visitor activates the floating resume by click, Enter or Space, then a dialog with the CV summary opens with focus inside it, and `Esc` closes it and returns focus to the resume sprite.

**US-02** — As a Kazakh-speaking visitor, I want to choose my language on the start
menu and keep it while I browse, so that I can read the whole site in Kazakh. *(FR-01, FR-10)*
- **AC-03:** Given the root `index.html`, when the visitor moves to "ҚАЗАҚША" with ↓ and presses Enter, then `/kk/index.html` opens and its `<html>` has `lang="kk"`.
- **AC-04:** Given `/ru/education.html`, when the visitor chooses EN in the language switcher, then `/en/education.html` opens.
- **AC-05:** Given JavaScript is disabled, when the root `index.html` opens, then three plain links lead to `/kk/`, `/ru/` and `/en/`.

**US-03** — As the course teacher, I want to find education, subjects, hobbies,
achievements, extracurricular activities, projects, plans and contacts in every
language, so that I can assess the required content. *(FR-03 – FR-08, FR-10)*
- **AC-06:** Given the home page in any language, when the teacher uses the main navigation, then each of the six pages opens from the menu (MENU, then the section; iteration 6) and has a translated `<title>` and meta description.
- **AC-07:** Given the Education page, then it shows Secondary school No. 12 (Karaganda Region, 2024) and KBTU — Information Systems, 3rd year, and no grade or GPA appears anywhere on the page.

**US-04** — As a recruiter, I want to see real projects with the student's role and
stack, so that I can judge practical skills. *(FR-04, FR-05)*
- **AC-08:** Given the Inventory page, then each of the six projects shows a name, team or solo, a one-line description, the stack and the student's role; a status is shown only where the student confirmed one; and no percentage, rating or number appears that the student did not supply. *(changed 2026-12-06 after review R-01)*

**US-05** — As a visitor, I want to send a message through a simple form, so that I can
get in touch without copying addresses by hand. *(FR-08, FR-09)*
- **AC-09:** Given the contact form, when the visitor submits it with all fields empty, then nothing is sent, each field shows an error in the page language, and focus moves to the name field.
- **AC-10:** Given the email field contains `abc@`, when the form is submitted, then an "invalid email" error is shown for that field only.
- **AC-11:** Given all fields are valid, when the form is submitted, then the mail client opens with recipient `asanbahit@gmail.com` and the visitor's name and message pre-filled, and no network request is made by the page.

**US-06** — As a privacy-conscious visitor, I want to know what happens to my data,
so that I can trust the site and the form. *(FR-08, NFR-04)*
- **AC-12:** Given the Save point page in any language, then a privacy statement says that the site uses no cookies and no analytics and that the form only opens the visitor's own mail client.

**US-07** — As a curious visitor, I want small game moments, so that I remember this
site among others. *(FR-12, FR-13)*
- **AC-13:** Given a main section scrolls into view for the first time, then one "Achievement unlocked" toast in the page language appears, is announced by `aria-live="polite"`, disappears after about 3 s and does not appear again for that section during the visit.
- **AC-14:** Given the timeline on the home page in any language, then it lists 6 events with date, category and label, the planned event is marked as planned, and the `>` / `<` buttons scroll it by one event with Tab + Enter only.
- **AC-19:** Given the home page, when 2.5 s have passed, then the background icons and the resume are still moving; given "reduce motion" is on, then nothing moves.
- **AC-18:** Given a visitor whose system uses a light theme, when they open any page, then it is light; when they press the theme switch, the whole site changes theme and stays that way on the next page; the switch's label is in the page language.
- **AC-20:** Given any page on desktop or a 360 px phone, then the sections, languages and theme switch are hidden behind one MENU button in the page language; when MENU is pressed, a side panel shows all of them with focus on the current section; Esc or a click outside closes it and focus returns to MENU; without JS the links are visible in the header.
- **AC-15:** Given the system setting "reduce motion" is on, when any page loads, then nothing floats, blinks or wanders, no toasts appear, and all content is still shown.

**US-08** — As a visitor who followed a broken link, I want a clear way back, so that
I do not leave the site. *(FR-14)*
- **AC-16:** Given a URL that does not exist on the site, when it is opened, then the server answers with status 404 and the "GAME OVER — CONTINUE?" page with links to the home page in KK, RU and EN.

**US-09** — As a visitor on a phone, I want every page to be readable at 360 px, so
that I do not need to zoom or scroll sideways. *(NFR-01, NFR-08)*
- **AC-17:** Given a 360 × 740 viewport, when each page is opened in each language, then there is no horizontal scrolling and no heading or word is cut off.

## 11. Prioritised backlog

Iteration 1 (2026-12-06, until ~20:30): complete, deployable site with every Must item.
Iteration 2 (2026-12-06, ~20:30 – 22:00): signature features, tests, review, final deploy.

| ID | Item | Covers | Priority | Iteration | Status |
|---|---|---|---|---|---|
| B-01 | Requirements, content inventory, privacy & ethics (this baseline) | Task 1–2 | Must | 1 | Done |
| B-02 | Design package: design-direction.md, tokens.css, DD-01…, sitemap, wireframes, diagrams | Task 3 | Must | 1 | Done |
| B-03 | Page skeleton, shared CSS (tokens, base, layout, components), navigation | FR-02, FR-10, NFR-07 | Must | 1 | Done |
| B-04 | Root title screen with start-menu language select (links + keyboard) | FR-01 | Must | 1 | Done |
| B-05 | Title screen per language (photo or avatar, intro, PRESS START) | FR-02 | Must | 1 | Done (pixel portrait from the student's photo) |
| B-06 | Education — Levels page | FR-03 | Must | 1 | Done |
| B-07 | Inventory — subjects and projects | FR-04, FR-05 | Must | 1 | Done |
| B-08 | Achievements & side quests page | FR-06 | Must | 1 | Done |
| B-09 | Quest log page | FR-07 | Must | 1 | Done |
| B-10 | Save point: links, privacy statement, form + validation (mailto) | FR-08, FR-09 | Must | 1 | Done |
| B-11 | Language switcher keeping the current page | FR-10 | Must | 1 | Done |
| B-12 | Full KK/RU/EN text, titles, meta descriptions; glossary | NFR-08 | Must | 1 | Done (KK/RU proofreading by student pending) |
| B-13 | GAME OVER 404, `.htaccess` (HTTPS, headers, 404), robots.txt, sitemap.xml | FR-14, NFR-05 | Must | 1 | Done (sitemap.xml after the domain is known) |
| B-14 | Sprites: avatar, star, trophy, heart, book, laptop, building | FR-02 – FR-07 | Must | 1 | Done |
| B-15 | First deploy to InfinityFree over HTTPS | CON-01, RSK-06 | Must | 1 | To do (student: InfinityFree account) |
| B-16 | Floating resume dialog | FR-11 | Should | 2 | Done |
| B-17 | Achievement unlocked toasts | FR-12 | Should | 2 | Done |
| B-18 | ~~Bug hunt easter egg~~ → Timeline on the home page | FR-13 | Should | 3 | Done (bug hunt removed in iteration 3) |
| B-19 | Reduced-motion and no-JS pass | NFR-03, AC-15 | Must | 2 | Done |
| B-20 | Tests ≥ 12, traceability table, manual test with another person | NFR-01 – NFR-08 | Must | 2 | Done for automated (24 tests); manual test pending |
| B-21 | Agentic review: ≥ 3 accepted / 1 corrected / 1 rejected | Task 7 | Must | 2 | In progress |
| B-22 | Final deploy, release tag, `04_Demo.txt` | Task 8 | Must | 2 | To do |
| B-23 | Twinkling CSS night sky background | DD-01 | Could | 2 | Done |
| B-26 | Light / dark theme switch | FR-15 | Should | 3 | Done |
| B-27 | Real photo in a pixel frame; faint icons of the real tech stack behind the pages | FR-02, DD-01 | Could | 3 | Done |
| B-28 | Always-moving background, page and theme transitions (pause button removed in iteration 5) | FR-16 | Should | 4 | Done |
| B-29 | Pixel KBTU logo, pixel tech icons, new sprites (books, TV), Telegram contact, richer hobby texts | FR-02, FR-06, FR-08 | Should | 4 | Done |
| B-30 | Menu drawer for sections, languages, theme; smoother sprites (Scale2x), vector tech icons, soft starfield, new flag sprite | FR-16, FR-17 | Should | 6 | Done |
| B-24 | Pause menu (`Esc` / `Ctrl+K`) | — | Won't (this release) | — | — |
| B-25 | 8-bit sound effects with toggle | — | Won't (this release) | — | — |

## 12. Changes after checkpoints

| Date | Change (IDs) | Reason (teacher feedback / testing / student decision) |
|---|---|---|
| 2026-12-06 | FR-04: per-subject one-line descriptions replaced by area tag + semester; Introduction to Machine Learning added to "in progress" | Student decision (AI-02): no descriptions; keep the content factual |
| 2026-12-06 | FR-05: no per-project links; one "All my projects are on GitHub" card with the profile link; statuses shown only where confirmed | Student decision (AI-02) |
| 2026-12-06 | FR-12: "once per visit" implemented per browser tab with `sessionStorage` (no cookies) | Design detail found during implementation; privacy statement unchanged in meaning |
| 2026-12-06 | Privacy statement (C-42): now says the free host may set one technical bot-protection cookie | Honesty: InfinityFree free plan behaviour (PE-07) |
| 2026-12-06 · Iteration 1 → 2 | Mobile HUD and title screen made more compact (AC-01 unchanged) | Testing: TC-04 failed for Kazakh at 360 px → DEF-01 |
| 2026-12-06 · Iteration 6 | New FR-17 / AC-20: sections, language switcher and theme switch moved into a MENU side drawer (AC-06 now "two clicks"). Visual quality: sprites smoothed with Scale2x (`sprite2svg.py --smooth`), tech icons back to the original Simple Icons vectors, pixel starfield replaced by soft round stars (`tools/starfield.py`), Level 03 flag redrawn, KBTU logo redrawn on a finer 40×30 grid | Student: "the pixels hurt the eyes; hide the language and theme switch in a sidebar; hide the sections too" (AI-09) |
| 2026-12-06 · Iteration 5 (UX) | Readability and mobile pass after a pasted UX review: body font IBM Plex Sans, light theme with the same yellow fills, background icons only in the margins, one-row phone menu, tap targets ≥ 44 px, vertical timeline on phones, equal card columns, stack as tags, "My projects" button, form button "Open in email app". FR/AC unchanged | Student: "do what you think is needed" (AI-08) |
| 2026-12-06 · Iteration 5 | FR-16 / AC-19: pause button removed. Known accessibility limitation accepted by the student: continuous background motion has no on-page pause (WCAG 2.2.2); visitors who need still pages get them through the system "reduce motion" setting (AC-15, TC-15, TC-30) | Student decision (AI-07) |
| 2026-12-06 · Iteration 4 | New FR-16 / AC-19: background and resume always move (2 s cycle) with a pause button; this replaces the R-09 rule "all motion stops within 5 s" — WCAG 2.2.2 is now met by the pause button instead. Page and theme transitions. KBTU logo and tech icons redrawn as pixel art (kept out of `sprites/` because they are third-party logos). Reading and anime texts, GitHub button text, Telegram @Sandew added | Student decision after viewing the site (AI-06) |
| 2026-12-06 · Iteration 3 | FR-13: bug hunt replaced by a timeline (AC-14 rewritten); new FR-15 / AC-18 light-dark theme; FR-02: real photo in a pixel frame instead of the avatar; background icons of the student's real stack; "Claude Code" removed from site text (kept in the AI evidence log) | Student decision after viewing the site (AI-05) |
| 2026-12-06 · Iteration 2 | AC-08: status only where confirmed (R-01); FR-13: bugs live in a separate QA zone and move only while the visitor plays (R-15, R-09); NFR-04: "the site's own code sets no cookies" (R-05) | Agentic review, see `docs/agentic-review.md` |
