# AI evidence log — TSIS #01

Coverage: planning ✓ · implementation ✓ · testing ✓ (inside AI-02; AI-13 on the live site) · debugging ✓ (inside AI-02; AI-10 on the deployed site) · refactoring ✓ (AI-06, icon pipeline) · review ✓ (AI-03)

Entries: 13 / ≥ 6. Testing and debugging happened inside the AI-02 exchange; separate exchanges for testing (live), debugging and refactoring are still needed (suggested prompts at the end). Full transcript (every prompt and answer verbatim, times from the session log): `docs/ai-transcripts/session-2026-12-06.md`, made by `tools/export_transcript.py`. All times below were checked against it.

---

## AI-01 · planning

- **Date/time:** 2026-12-06, ~18:14 – 19:05 (Asia/Almaty, UTC+5)
- **Tool / model:** Claude Code (VS Code extension) · Claude Opus 5.5 (`claude-opus-5-5`)
- **Context given:** `AGENTS.md`, `CLAUDE.md`, skills `pixel-art-ui`, `site-concept`,
  `tsis-requirements-design`, `privacy-guard`, `ai-evidence-log`; downloaded files
  (`SKILL.md`, `sprite2svg.py`, `resume.txt`, `bug.txt`); the student's facts in the
  prompt; then the student's answers to 18 clarifying questions and 8 screenshots.

### Exact prompt (verbatim)

```text
I'm working on my TSIS #01 personal website (CSCI2208 Software Engineering, KBTU).
Read AGENTS.md first. Ask me all questions in Russian; write all project files in English
(site content will be in KZ/RU/EN later).

The visual concept is now LOCKED: an original pixel-art / 8-bit retro game UI.
The site is a small game about my journey: title screen (home), levels (education),
inventory (subjects & projects), achievements & side quests (hobbies, achievements,
extracurricular), quest log (future plans), save point (contact), GAME OVER (404).

=== PART A — project setup ===
I downloaded these files into the project root. Move them into place (create folders if needed):
- SKILL.md        → .claude/skills/pixel-art-ui/SKILL.md   (main design source from now on — read it)
- sprite2svg.py   → tools/sprite2svg.py
- resume.txt, bug.txt → site/assets/sprites/src/
- all image files (*.png, *.jpg) in the root → docs/inspiration/ref-01.png, ref-02.png, ... 
Then:
1. Self-host fonts in site/assets/fonts/ from npm packages @fontsource/press-start-2p (400),
   @fontsource/tiny5 (400) and @fontsource/ibm-plex-mono (400, 700). Copy only the woff2 files
   for subsets latin, latin-ext, cyrillic, cyrillic-ext; write site/assets/css/fonts.css with
   @font-face rules and unicode-range; copy each font's LICENSE into site/assets/fonts/.
   Use a temp folder for npm — do not commit node_modules or package files.
2. Verify the fonts contain the Kazakh letters ә ғ қ ң ө ұ ү һ і (check the cmap with fontTools
   or render a test page) and report the result to me.
3. Run: python3 tools/sprite2svg.py site/assets/sprites/src site/assets/sprites
4. Update .claude/skills/site-concept/SKILL.md: add a note at the top that the concept is locked
   to pixel-art (alternatives considered: terminal, record book, mountain route, QA test report)
   and that only step 3 (design-direction.md, tokens, DD-01) is still needed.
5. Update AGENTS.md: my name is Bakhyt Assan; add the visual concept, fonts, sprites folder,
   the sprite2svg.py command, and put pixel-art-ui into step 2 of the workflow.
6. Create LICENSES.md (three fonts, SIL OFL 1.1) and docs/inspiration/README.md with the note:
   "Reference screenshots for mood only — no characters, logos, layouts or text copied."
7. Commit: "chore: lock pixel-art concept, add fonts and sprite pipeline".

=== PART B — requirements, content and ethics (TSIS Task 1 + Task 2) ===
Use the skills tsis-requirements-design, privacy-guard and ai-evidence-log.

Facts I already know are true (use ONLY real facts, never invent anything):
- Name on the site: Bakhyt Assan
- KBTU, major: Information Systems, 3rd year
- Achievement: BCC-HUB x MNU FinTech Hackathon (Nov 2026) — team member, I tested our AI agent
  against the requirements and created architecture of our AI agent
3rd place in futzal championship of kazakhstan in 2019 
and add that I am confident with AI developing 
 
- Extracurricular: member of the KBTU dormitory student council, VICE-president 
- Project: Smart Campus Room Availability Checker — course project built with Bolt.new
REqcheck ( AI agents for checking requirements ) 
OneStep ( eduactional platform for abbiturents who want to prepare for ENT with real site with gamification and with individual AI tutor )
Gradecast Predicting students' final grades from demographic, social and school data using regression models. UCI Student Performance dataset.
Quat gym ( Gym booking system ) Gym membership with entry by barcode, group classes with a waiting list, flames (gamification), statistics, AI coach. Python, Django, SQLite. Installs on a phone as an app (PWA). Languages: EN, RU, KZ, 中文.
Pension Fund Evaluator
A small Streamlit app for a Kazakhstani saver who is deciding whether to move pension savings from ENPF (managed by the National Bank) to a private investment portfolio manager. For any manager and period it shows the real (after-inflation) return, the risk, and one headline number — M² vs ENPF, % per year — compared with ENPF and a tenge deposit.

- Future plans: grow into a QA engineer; internship in QA / backend Java & Spring and AI engineering
- Never publish: phone, address, grades/GPA, student ID, IIN, documents.

BEFORE writing any docs, ask me (in Russian, as one numbered list) for what is still missing:
previous high school + city + graduation year; 5–8 completed subjects with one honest line each;
hobbies/interests; other achievements; other extracurricular activities; other projects and
whether links may be published (including Smart Campus); public email, LinkedIn, GitHub;
and anything else you need. Wait for my answers.

Then create:
1) docs/requirements.md — target audience, user goals, scope, constraints, risks, exclusions;
   ≥8 FR (include signature features: floating resume dialog, achievement toasts,
   bug hunt easter egg, start-menu language select); ≥6 measurable NFR covering responsiveness,
   usability, accessibility, privacy, security, performance, maintainability;
   ≥6 user stories with Given/When/Then acceptance criteria (stable IDs FR-01, NFR-01, US-01, AC-01);
   prioritized backlog (MoSCoW) split into Iteration 1 and Iteration 2,
   plus an empty "Changes after checkpoints" log.
2) docs/content-inventory.md — every content item × KK/RU/EN, source, owner, licence,
   class public/private/omitted.
3) docs/privacy-ethics.md — oversharing, copyright, false claims, bias in generated text,
   account security — each with mitigation; plus contact method rationale.
4) Log this whole exchange as AI-01 (planning) in docs/ai-log.md (exact prompt verbatim).
5) Commit: "docs(T1,T2): requirements, content inventory, privacy & ethics".
Finally, show me a short summary: counts of FR / NFR / US / AC and any open questions.
```

### Student's answers to the clarifying questions (verbatim, except redactions)

Teachers' names are replaced with `[teacher]` (other people's names are not published,
see PE-02). The unredacted text is in the local `/export` transcript. Eight screenshots
were attached (see `docs/inspiration/README.md`).

```text
1 Средняя Образовательная школа #12 Карагандинская область в 2024 году выпустился 
2 

LAN1197 Foreign language (English Intermediate (B1)) — преподаватель: [teacher]

MATH1203 Linear Algebra for Engineers — преподаватель: [teacher]

INFT1101 Information and Communication Technologies — преподаватели: [teacher] (практика), [teacher] (лекция)

MAT1245 Calculus 1 — преподаватель: [teacher]

HUM1101 History of Kazakhstan — преподаватель: [teacher]

CSCI1103 Programming Principles I — преподаватель: [teacher]

CSCI1204 Programming Principles II — преподаватели: [teacher] (лекция), [teacher] (практика)LAN1197 Foreign language (English Intermediate (B1)) — преподаватель: [teacher]HUM1141 Module of socio-political knowledge (political science, sociology, cultural studies, psychology) — преподаватель: [teacher]CSCI1102 Discrete Structures — преподаватель: [teacher]MAT1246 Calculus 2 — преподаватель: [teacher]   

CSCI3115 Computer Architecture — преподаватель: [teacher]

LAN1119 Russian Language — преподаватель: [teacher]

CSCI2104 Databases — преподаватели: [teacher] (лекция), [teacher] (практика)

STAT2201 Statistics — преподаватель: [teacher]

CSCI2105 Algorithms and Data Structures — преподаватель: [teacher]

PHE108 Physical education — преподаватель: [teacher]

LAN1176 Professional Kazakh Language (С2) — преподаватель: [teacher]

PHE108 Physical education — преподаватель: [teacher]

INFT2205 Web Development — преподаватели: [teacher] (лекция), [teacher] (практика)

INFT2102 IT infrastructure and Computer Networks — преподаватели: [teacher] (лекция), [teacher] (практика)

CSCI2106 Object-Oriented Programming and Design — преподаватели: [teacher] (лекция), [teacher] (практика)

INFS1203 Ethical Digital Design — преподаватель: [teacher]

и то что сейчас прохожу 

INFT4111 Cyber Security Fundamentals — преподаватель: [teacher]

LAN1192 Business communication — преподаватель: [teacher]

INFT3107 Basics of Information Systems — преподаватель: [teacher]

CSCI3237 Introduction to Machine learning — преподаватель: [teacher]

CSCI2208 Software Engineering — преподаватель: [teacher]

INFT3106 Fundamentals of Business for Information Systems — преподаватель: [teacher]

3 в целом я занимался професионально футболом 
В целом карьера началась в 8 классе когда я начал выступать за команду Жастар и начал ездить на турниры И ЧРК 
также хобби это читать книги и смотреть аниме 
4 Winter Futsal ЧРК взял я 3 место в составе МФК СДЮСШОР Сарань в 19 году 
5 мы получается не смогли пройти в финальный этап 
да reqcheck это наш ИИ агент который мы разрабатывали во время хакатона 
6 Claude code LLM API проектирования архитектуры агентов и автоматизация каких либо задач с помощью ИИ 
7 AI fundamentals от Гугл 
Computer networks essentials 
8 с текущего получается я являюсь ключевой фигурой в приянтий решение и проектирования каких либо ивентов и проектов 
Smart campus один full stack dev этот семестр 
REqcheck 

HTML
50.3%
Python
41.1%
Jinja
7.6%

в команде моя роль проектирования архитектуры Агента и QA engineer 
OneStep python ( FAstapi and react )  один фаундер этой платформы еще в процессе разработки 
Quat gym проект с комнадой 
моя роль security architecure and qa engineer стек питон фастапи и react 
Gradecast проект по ML стек там нумпай пандас и тд там мы с комндай строим предсказать оценок на основе других признаков 
Pension fund evaluator Python 
11 email: asanbahit@gmail.com 
Linkedin: https://www.linkedin.com/in/bakhyt-assan/
Github: https://github.com/Assan-Bakhyt
12 форма связи как в прикрепленном формате но под мой стиль пиксельный 
13 свое настоящее фото я прикрепил 
14 я прикрепил 
15 сегодня до 22 00 
16 да 
17 никто просто чтобы орфография была правильной 
18 летом 2027
```

### Response summary

1. **Part A (commit `54f0c59`):** moved the downloaded files into place; self-hosted
   16 woff2 files (3 fonts, 4 subsets) with `fonts.css` and licence files; verified
   with fontTools that all three fonts contain all 18 Kazakh letters (upper and lower
   case) and that every `unicode-range` routes each letter to a file containing it;
   rendered `tools/font-check.html` to `docs/inspiration/font-check-kazakh.png`; built
   `bug.svg` and `resume.svg`; updated `site-concept` and `AGENTS.md`; created
   `LICENSES.md`, `docs/inspiration/README.md`, `.gitignore`.
2. Asked 18 clarifying questions in Russian (one numbered list) and waited.
3. **Part B:** wrote `docs/requirements.md` (14 FR, 8 NFR, 9 US, 17 AC, backlog of 25
   items in 2 iterations), `docs/content-inventory.md` (55 items),
   `docs/privacy-ethics.md` (10 risks + contact rationale + privacy statement), this log.

Full response → `docs/ai-transcripts/AI-01.md` (to export with `/export`).

### Output used

Commit `54f0c59` (Part A) and the commit "docs(T1,T2): requirements, content inventory,
privacy & ethics" (Part B).

### Problems found (by the AI during the exchange)

- `SKILL.md` was not in the project root; it was found as `.claude/SKILL (2).md`.
- No image files were in the root; the references arrived later as chat attachments.
- `frontend-design` was installed by the skills CLI into `.agents/skills/`, which
  Claude Code does not load (it reads `.claude/skills/`).
- `fontTools` could not read woff2 without the `brotli` module — installed in a
  temporary virtual environment outside the project.
- The privacy scanner flagged rule text and the font author's email (false positives,
  decisions in `docs/privacy-ethics.md` §5).
- Conflicting facts: Quat Gym stack (Django + SQLite in the prompt vs FastAPI + React in
  the answers); football start "8th grade" vs the 2019 result (graduation 2024).
- Two attached screenshots were not suitable as references (Chrome Web Store page with
  a real person's photo; timetable with teachers' names) and were not stored.
- The personal photo mentioned in answer 13 was not among the attachments.
- The answers listed all courses but no one-line descriptions; the AI proposed 8
  subjects and left the descriptions to the student (no invented content).

### Changes made by the student

*From the transcript (Prompts 6–7).* The student answered the open questions: school No. 12,
Karaganda Region, graduated in 2024; the full list of completed courses; the stack of the
projects (Django + SQLite), football since 2017 and the 2019 futsal result; project roles and
the Cisco certificate. The student dropped the one-line subject descriptions ("строки
добавлять не надо"), asked to add Introduction to Machine Learning, and asked for one GitHub
link for all projects instead of a link per project.

### Verification

- Fonts: fontTools cmap check (18/18 Kazakh letters, 0 routing failures) + rendered
  screenshot reviewed.
- Sprites: converter output `bug.svg 12x12`, `resume.svg 16x16`.
- `privacy_scan.py` run before each commit (0 real findings).
- Requirement counts checked against the TSIS minimums (≥ 8 FR, ≥ 6 NFR, ≥ 6 US).
- *Student review of the requirements — to be filled in by the student.*

### Evaluation

*Written by Claude Code at the student's request (the teacher allowed AI-written evaluations).*

**Useful.** The whole baseline (scope, functional and non-functional requirements with thresholds, user stories with Given/When/Then, MoSCoW backlog, design decisions, Mermaid diagrams) existed before any code, and the Kazakh letters were checked in every font. Weak point: some early choices did not survive contact with the real site (the bug-hunt feature and the "motion stops after 5 s" rule were replaced later), so the change log had to be kept up to date.

---

## AI-02 · implementation (+ testing and debugging in the same exchange)

- **Date/time:** 2026-12-06, ~19:09 – 19:45 (Asia/Almaty)
- **Tool / model:** Claude Code (VS Code extension) · Claude Opus 5.5 (`claude-opus-5-5`)
- **Context given (context engineering):** `AGENTS.md` (repository map, conventions),
  `docs/requirements.md` (FR-01 – FR-14, NFR-01 – NFR-08, AC-01 – AC-17),
  `docs/content-inventory.md`, `docs/privacy-ethics.md`; skills `pixel-art-ui`,
  `frontend-design`, `trilingual-i18n`, `signature-features`, `privacy-guard`,
  `qa-traceability`; the TSIS checklist PDF from the student's Downloads folder.

### Exact prompt (verbatim)

The same text is stored in `docs/initial-prompt.md` (Task 4 "exact initial prompt").

```text
1 прикрепил 
2 Django + SQLite 
3 с 2017 
Получается в 2019 году меня пригласили в команду МФК СДЮСШОР Сарань и в том же году зимой мы взяли 3 место на ЧРК по футзалу 
4 строки добавлять не надо чем нибудь ругим замени и добавь дисцпилину введение в машинное обучение 
5 получается вот ссылка всех моих репозиторий https://github.com/Assan-Bakhyt 
тебе не обязательно указывать ссылку для каждого проекта просто опиши сам проект и добавь компонент где будет объясение что все проекты можете найти у меня на гитхабе и ссылка на гитхаб 
6 Gradecast моя роль в команде  Machine modelling lead, Pension Fund Evaluator один smart campus Software engineering, сертификат выдал Netacad CISCO
Бахыт Асан 
Бақыт Асан 
 
дада 
сам скопируй и све сам сделай
```

### Response summary

1. Copied `frontend-design` into `.claude/skills/`; found that no photo had arrived.
2. Drew 15 original ASCII sprites; wrote all site text in `content/{kk,ru,en}.json`;
   wrote `tools/build.py` (generates 18 language pages + start menu + 404),
   4 CSS files, 5 JS feature modules, `.htaccess`, `robots.txt` → commit `a6e05fc`.
3. Checked: `check_i18n.py` (fixed one untranslated list), `html-validate` 0 errors,
   `privacy_scan.py` 0 HIGH (reworded two rule texts), screenshots at 360/1280 px
   (fixed resume position, slot overflow, bug overflow, star brightness).
4. Wrote 22 Playwright tests incl. axe-core and Firefox/WebKit (`tests/run_tests.py`):
   first run 19/22 → DEF-01 (real: Kazakh intro below the fold at 360 px, fixed in
   `e63758e`), DEF-02 (test too strict, fixed), axe injection crash (fixed) → 22/22
   (`f44104f`).
5. Wrote design, diagrams, wireframes, glossary, tests, traceability, defects,
   security, README, launch template (`d1733c2`).

Full response → `docs/ai-transcripts/AI-02.md` (export with `/export`).

### Problems found

- The student's photo was not attached (answer 1) → pixel avatar used; photo slot ready.
- The AI first gave three projects a status "Built" that the student never confirmed —
  removed before commit (fabrication risk caught in self-review).
- The privacy statement first said "no cookies" although the free host may set a
  bot-protection cookie — corrected to be honest.
- The AI's first mobile layout failed AC-01 in Kazakh (DEF-01) — found by its own test.
- Kazakh and Russian texts are AI-written and need the student's proofreading.

### Changes made by the student

*From the transcript (Prompts 8–10).* After viewing the first version the student added the
portrait photo, asked to write ENT (ЕНТ in Russian) instead of UNT, and then started
iteration 3: tech-stack icons, the KBTU logo, light and dark themes, a timeline instead of
the QA zone, the photo in its own quality, and no mention of Claude on the site.

### Verification

`docs/evidence/test-results.md` (22/22), `docs/evidence/html-validate.txt`,
`docs/evidence/i18n.txt`, `docs/evidence/privacy.txt`, screenshots in
`docs/evidence/first-version.png`.

### Evaluation

*Written by Claude Code at the student's request (the teacher allowed AI-written evaluations).*

**Useful, but needed checking.** One prompt produced a working trilingual site with tests. Self-review caught real problems: project statuses the student never confirmed (removed), a "no cookies" claim that is not true on the free host (corrected) and a phone layout that failed AC-01 in Kazakh (DEF-01). The Kazakh and Russian texts are AI-written and still need the student's proofreading.

---

## AI-03 · review (agentic code review, Task 7)

- **Date/time:** 2026-12-06, ~19:29 – 19:45 (Asia/Almaty)
- **Tool / model:** Claude Code (VS Code extension) · Claude Opus 5.5 (`claude-opus-5-5`).
  The reviewer was a separate sub-agent in a fresh context. It had not seen the
  implementation conversation and was read-only.
- **Context given (context engineering):** `AGENTS.md`, `docs/requirements.md`,
  `.claude/skills/pixel-art-ui/SKILL.md`, `docs/privacy-ethics.md`, `git ls-files`, and the
  list of implementation and test files. The four-axis instruction comes from the
  `agentic-review` skill.

### Exact prompt sent to the reviewer (verbatim)

```text
You are an independent reviewer for a student's static personal website (TSIS #01, CSCI2208 Software Engineering, KBTU). You have NOT seen how it was built. Do not modify, create or delete any files — read only. Do not run git commands that change anything.

Repository: d:\bakhyt_assan_portofilo_site_se (Windows; use forward slashes in Bash, e.g. /d/bakhyt_assan_portofilo_site_se).

Context to read first:
- AGENTS.md (scope, conventions, repository map)
- docs/requirements.md (FR-01..FR-14, NFR-01..NFR-08, AC-01..AC-17)
- .claude/skills/pixel-art-ui/SKILL.md (locked visual concept and its accessibility/motion rules)
- docs/privacy-ethics.md
- Repository map: run `git -C /d/bakhyt_assan_portofilo_site_se ls-files`.

Relevant implementation files:
- tools/build.py (generates all HTML from content/{kk,ru,en}.json — the generated HTML is in site/kk, site/ru, site/en, site/index.html, site/404.html)
- content/en.json, content/ru.json, content/kk.json
- site/assets/css/tokens.css, base.css, layout.css, components.css, fonts.css
- site/assets/js/feature-start-menu.js, feature-resume.js, feature-toasts.js, feature-bug-hunt.js, feature-contact-form.js
- site/.htaccess, site/robots.txt
- tests/run_tests.py (Playwright tests; results in docs/evidence/test-results.md)
You may run read-only checks, e.g. `python3 .claude/skills/trilingual-i18n/scripts/check_i18n.py site`, `npx -y html-validate "site/**/*.html"`, or serve the site with `python -m http.server --directory site` if useful.

Reviewer instruction (follow exactly):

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

Return your findings as a Markdown table (R-ID | Axis | Severity | File:line | Finding | Evidence | Suggested fix), followed by a short summary. Be precise and verify each finding by reading the file before you report it.
```

### Response summary

20 findings (R-01 – R-20) on four axes: requirements, security & privacy, accessibility
and maintainability. The most important were:
- R-01: AC-08 not met, three projects have no status, and the test did not notice.
- R-07: another student's name was in a reference screenshot.
- R-09: endless animations.
- R-10: form border contrast 1.77:1.
- R-04: the live checks were missing.

The reviewer also confirmed:
- the build is byte-identical to its sources
- 0 validator errors and 0 i18n errors
- 0 HIGH privacy findings
- no third-party requests

Full table and summary: `docs/agentic-review.md`, plus the transcript (`/export`).

### Problems found in the AI's own review

- R-18 was out of date: the files it called missing were committed while it was running.
- Two suggested fixes would have been wrong for this project:
  - R-01 "add a status": that would invent facts.
  - R-08 "add HSTS": risky on a free subdomain.
- The reviewer did not notice the flaky TC-22 crash (DEF-06). It was found when re-running
  the suite after the fixes.

### Changes made

14 accepted, 3 corrected and 2 rejected, plus 1 that was already fixed. Each accepted or
corrected finding has its own commit:

| Commit | Findings |
|---|---|
| `5035d28` | R-10 |
| `19adb93` | R-16 |
| `c50d16f` | R-11 |
| `5659d0f` | R-09 |
| `196ae43` | R-12 |
| `d1fecab` | R-13 |
| `29c5934` | R-14 |
| `bff39a5` | R-06 |
| `77233a5` | R-07 |
| `7fedf3f` | R-20 |
| `9430bea` | R-01, R-05, R-15 |
| `e5af8fb` | R-04 |
| `d5e056b` | R-03 |
| `187b98c` | DEF-06 |

Decisions were proposed and applied by the AI under the student's delegation. They are
marked for the student's confirmation in `docs/agentic-review.md`.

### Verification

- `tests/run_tests.py`: 22 passed, 0 failed, 3 skipped. The skipped ones are TC-23, TC-25
  and TC-28, which run only on the live site.
- `html-validate`: 0 errors.
- `check_i18n.py`: 0 errors.
- `privacy_scan.py`: 0 HIGH.

### Evaluation

*Written by Claude Code at the student's request (the teacher allowed AI-written evaluations).*

**Useful.** The independent reviewer found 20 issues the implementation pass had missed (contrast of form fields, a start-menu key bug, a toast-queue bug, another student's name in an inspiration screenshot). Each finding was checked; most were accepted, R-07 and R-09 corrected, R-08 and R-17 rejected with reasons. Not everything held: the R-09 motion rule was later replaced by a student decision (AI-07).

---

## AI-04 · implementation (photo → pixel portrait, ENT wording)

- **Date/time:** 2026-12-06, ~19:53 – 20:00 (Asia/Almaty, UTC+5)
- **Tool / model:** Claude Code (VS Code extension) · Claude Opus 5.5 (`claude-opus-5-5`)
- **Context given:** the student's image file in the project root, `tools/build.py`,
  `components.css`, `tokens.css`, `content/*.json`, `docs/glossary.md`.

### Exact prompts (verbatim)

```text
я добавил фото
добавь его или адаптируй под мой сайт
```

```text
замени вместо UNT на ENT
на русском ЕНТ
```

### Response summary

- New script `tools/photo2pixel.py`: square crop → background flood-filled with
  `--panel-raised` → 48x48 → 16-colour palette → PNG without metadata.
- `build.py` uses `site/assets/img/photo.png`; CSS shows it with
  `image-rendering: pixelated` at x4 (192 px) and x2 (96 px on phones).
- English text now says ENT; Russian already said ЕНТ; Kazakh keeps ҰБТ (the
  official Kazakh name of the same exam). Glossary updated.

### Problems found in the AI's output

- First crop was too tight (forehead and chin cut, no shoulders); widened to the
  full photo width. Checked by looking at an enlarged preview.

### Changes made

- `tools/photo2pixel.py` (new), `tools/build.py`, `site/assets/css/components.css`,
  `site/assets/img/photo.png`, `content/en.json`, `.gitignore` (original photo
  never committed), `LICENSES.md`, `docs/content-inventory.md` (C-03),
  `docs/requirements.md` (B-05), `docs/glossary.md`.

### Verification

- Screenshots at 1440 px (ru) and 360 px (kk): portrait 192 px / 96 px, natural
  size 48 px, `image-rendering: pixelated`.
- `run_tests.py`: 22 passed, 0 failed, 3 skipped (live-only). privacy scan 0 HIGH;
  i18n 0 errors; html-validate OK.

### Evaluation

*Written by Claude Code at the student's request (the teacher allowed AI-written evaluations).*

**Partly useful.** The photo was turned into a 48-pixel portrait that fits the style, and "ENT" / "ҰБТ" were fixed as asked. But the face was hard to recognise at that size, so in AI-05 the real photo in a pixel frame replaced it.

---

## AI-05 · implementation (iteration 3: timeline, light/dark theme, photo, tech icons)

- **Date/time:** 2026-12-06, ~20:00 – 20:24 (Asia/Almaty, UTC+5)
- **Tool / model:** Claude Code (VS Code extension) · Claude Opus 5.5 (`claude-opus-5-5`)
- **Context given:** 4 screenshots (a hackathon sponsors section and a pixel timeline from
  another event's site, the site's QA zone, the Kazakh footer), `tools/build.py`, all CSS,
  `content/*.json`, `tests/run_tests.py`.

### Exact prompt (verbatim)

```text
добавь типа такие же иконки только бигтех компаний на фоне
также обязательно добавь иконку КБТУ которую я прикрепил
также добавь возможности 2 тем ( темный и светлый ) и вместо QA zone добавь типа хронологию что ли как на 2 прикрепленном фото
также сделай чуть качевственне чтобы не было прям все пиксельно а то мое фото не видно или как можно будет сделать так чтобы фото было в своем качевстве но не руинило стилистику сайта
также убери упоминианя про клод в проекте
```

The AI asked 3 questions before coding; the student answered: background icons = the
student's real tech stack (not big-tech logos, which would suggest a sponsorship that does
not exist); KBTU logo = "I will put the file in the project" (it was not attached; the
student then added `images.png`, which became `site/assets/img/kbtu.png` on the KBTU level
of the Education page, white tile, original navy);
Claude = remove from all site text.

### Response summary

- **Timeline** (FR-13) replaces the bug hunt: 6 real events per language, gem markers on a
  dotted line, `<` / `>` buttons (`feature-timeline.js`); plain scrollable list without JS.
- **Theme** (FR-15, AC-18): `feature-theme.js` in `<head>` (no flash), saved choice →
  system setting → dark; day palette in `tokens.css`, contrast checked (≥ 4.7:1).
- **Photo**: real photo 384×384 (`tools/photo_prep.py`, no EXIF) in a CSS pixel frame
  (stepped corners, gold border, scanlines); the 48×48 pixel version was dropped.
- **Tech sky**: 12 Simple Icons (CC0) of the real stack, faint, behind every page.
- "Claude Code" removed from the footer, the intro and the resume dialog in kk/ru/en.
- Privacy statement (3 languages) now mentions the theme stored in `localStorage`.

### Problems found in the AI's output

- Light theme background showed stripes: the 192 px star tile size was applied to the
  gradient. Fixed with `background-size: 100% 100%` for the light theme.
- On a 360 px phone the new switch pushed the language buttons to a second row; the name
  next to the avatar is now visually hidden on phones (still read by screen readers).
- The timeline cut the 5th event in half on desktop; events are now 25 % wide.
- A patch script with `
` inside a shell heredoc broke; the change was redone with the
  editor tool.

### Changes made

`content/*.json`, `tools/build.py`, `tools/photo_prep.py` (was `photo2pixel.py`),
`site/assets/js/feature-theme.js`, `feature-timeline.js` (new), `feature-bug-hunt.js`
(deleted), `tokens.css`, `base.css`, `layout.css`, `components.css`, sprites `gem`,
`gem-future`, `sun`, `moon`, `site/assets/icons/tech/`, `site/assets/img/photo.jpg`, `site/assets/img/kbtu.png`,
`tests/run_tests.py` (TC-14, TC-20, TC-21, new TC-29), `docs/requirements.md`,
`tests.md`, `traceability.md`, `design.md`, `design-direction.md`, `glossary.md`,
`security.md`, `privacy-ethics.md`, `user-test.md`, `wireframes/home.md`,
`content-inventory.md`, `LICENSES.md`, `README.md`.

### Verification

- Screenshots: ru 1440 px dark and light, kk 360 px dark, en 360 px light; no console errors.
- `run_tests.py`: 23 passed, 0 failed, 3 skipped (live-only); axe 0 serious/critical in
  both themes on all 20 pages. privacy scan 0 HIGH; i18n 0 errors; html-validate OK.

### Evaluation

*Written by Claude Code at the student's request (the teacher allowed AI-written evaluations).*

**Useful.** Timeline, light/dark theme, the real photo and the KBTU logo all work and pass axe in both themes. The AI's advice to show the real tech stack instead of big-tech logos (which would suggest a sponsorship) was accepted by the student.

---

## AI-06 · implementation + refactoring (iteration 4: motion, pixel logos, texts)

- **Date/time:** 2026-12-06, ~20:24 – 20:40 (Asia/Almaty, UTC+5)
- **Tool / model:** Claude Code (VS Code extension) · Claude Opus 5.5 (`claude-opus-5-5`)
- **Context given:** 3 screenshots (Side quests cards, the KBTU logo tile, the GitHub card),
  `TSIS01_Checklist.pdf`, `tools/build.py`, all CSS and JS, `content/*.json`, tests.

### Exact prompt (verbatim)

```text
в первой картинке добавь больше описание к разделу книги
опиши то что я люблю читать книги по саморазвитию религиозные книги и технические книги
про аниме напиши то что такие аниме как наруто первый шаг черный клевер мотивируют развиваться и в целом во время просмтора я расслабляюсь во время просмторта
прорисуй КБТУ в пискельный формат а то он не уместен
и замени кнопку просто как открыть гитхаб
и во время переключений темы чтобы от самой иконки переключталеся расползался новая тема типа захватывает пространство постепенно
и сделай так чтобы задний фон всгеда был в движение имеется ввиду иконки языков программирования и иконка резюме чтобы они с частотой 2 с были в движений
также прорисуй пиксельные картинки при необходимости
также сделай плавность при переходе между разделами
также добавь в раздел контакты мое ТГ @Sandew
также ответь на мой вопрос сначала насколько процентов мы покрыли требования ТСИСа?
```

### Response summary

- Coverage answer: about 78 % of the required checklist items; what is left is mostly the
  student's own work (deploy, manual test, reflection, PDFs, push).
- Reading / anime texts in 3 languages; new original sprites `books` and `tv`.
- KBTU logo redrawn as a pixel grid; tech icons rasterised to 32×32 pixel grids
  (`tools/icon2pixel.py`, refactoring the icon pipeline onto `sprite2svg.py`); vector
  sources moved out of `site/` to `tools/icon-src/`.
- Always-moving background icons and resume (2 s cycle) + pause/play button
  (`feature-motion.js`, WCAG 2.2.2); stepped page fade (cross-document View Transitions);
  theme grows as a circle from the switch (`feature-theme.js`).
- GitHub button "Open GitHub"; Telegram @Sandew on the contact page; privacy statement
  mentions the stored pause choice.

### Problems found in the AI's output

- A CSS patch cut a block from `layout.css` (the marker `.tech-sky__icon {` also matched
  the phone media rule). Caught in `git diff`, the file was restored and patched again.
- The privacy scanner read the pixel character `X` in icon grids as "XXX" placeholders
  (67 false MEDIUM findings); the generator now uses `N`.
- Continuous motion contradicts the R-09 correction; recorded in
  `docs/agentic-review.md` and the requirements change log, with the pause button as the
  WCAG 2.2.2 mechanism.

### Changes made

`content/*.json`, `tools/build.py`, `tools/icon2pixel.py` (new), `tools/icon-src/`,
`site/assets/icons/`, sprites `books`, `tv`, `pause`, `play`, `feature-motion.js` (new),
`feature-theme.js`, `tokens.css`, `base.css`, `layout.css`, `components.css`,
`tests/run_tests.py` (TC-12 Telegram, new TC-30), requirements, tests, traceability,
agentic review note, design direction, content inventory, licences, glossary, README.

### Verification

- Screenshots: theme circle mid-way, Achievements (light), Education with pixel KBTU (dark).
- `run_tests.py`: 24 passed, 0 failed, 3 skipped (live-only); axe 0 serious/critical in both
  themes; privacy 0 HIGH; i18n 0 errors; html-validate OK.

### Evaluation

*Written by Claude Code at the student's request (the teacher allowed AI-written evaluations).*

**Useful, partly reverted later.** Motion, page and theme transitions and the new texts work. The pixel tech icons and pixel stars turned out too harsh and were replaced in AI-09; the pause button added here was removed in AI-07; a test-timing problem (DEF-07) appeared and was fixed.

---

## AI-07 · implementation (remove the pause button)

- **Date/time:** 2026-12-06, ~20:40 (Asia/Almaty, UTC+5)
- **Tool / model:** Claude Code (VS Code extension) · Claude Opus 5.5 (`claude-opus-5-5`)
- **Context given:** the student's message plus a pasted UX review of the site (mobile
  header, project cards, home page, background, typography, light theme, tap targets).

### Exact prompt (verbatim, the student's own words)

```text
убери кнопку паузы
```

The pasted review was kept as context only; none of its suggestions were applied in this
exchange, and the student was asked which of them to do.

### Response summary

Removed `feature-motion.js`, the `pause` / `play` sprites, the HUD button, its CSS and
strings, and the privacy-statement words about the stored pause. TC-30 now checks that the
motion runs, that there is no pause button, and that "reduce motion" stops everything.

### Problems found

Removing the button means continuous motion has no on-page pause (WCAG 2.2.2). The AI
pointed this out; the student kept the decision. Recorded as a known limitation in
`docs/security.md`, the requirements change log and `docs/agentic-review.md`.

### Verification

See the commit of this entry: full test suite, privacy scan, i18n check, html-validate.

### Evaluation

*Written by Claude Code at the student's request (the teacher allowed AI-written evaluations).*

**Useful.** The button was removed as asked, and the AI pointed out the WCAG 2.2.2 consequence instead of hiding it; the limitation is recorded in the requirements, security review and agentic review.

---

## AI-08 · implementation (UX pass from a pasted review)

- **Date/time:** 2026-12-06, ~20:45 – 21:07 (Asia/Almaty, UTC+5)
- **Tool / model:** Claude Code (VS Code extension) · Claude Opus 5.5 (`claude-opus-5-5`)
- **Context given:** the pasted UX review (see AI-07), screenshots, all CSS, `build.py`.

### Exact prompt (verbatim)

The AI asked which groups of the review to apply (mobile header and buttons; readability
and style; home and projects; small text fixes). The student answered:

```text
то что ты считаешь нужным
```

### Response summary

Applied the items that need no new facts: IBM Plex Sans for body text (Kazakh 18/18
checked with fontTools), light theme with the dark theme's yellow fills, background icons
only in the margins and fainter, one-row phone menu, 44 px tap targets, equal nav tiles,
vertical timeline on phones, scrollbar hidden when the arrows work, fixed icon column in
cards, full-width quest log, stack tags, "My projects" button, lighter form fields with a
thick focus border, form button "Open in email app".

Not applied, because they would need facts the AI does not have: per-project GitHub/demo
links and screenshots, a resume PDF, "Java/Spring" as a skill (it is an internship goal,
not experience), certificate dates and verification links. The footer line about TSIS was
kept because the site is the coursework submission.

### Problems found

- A rule meant to put course codes in the mono font was overridden by an existing
  `font-family` line in the same block; removed.

### Verification

Screenshots (ru 1440 light, kk 360 dark, en portfolio light, ru 360 timeline);
`run_tests.py` 24 passed, 0 failed, 3 skipped; axe 0 serious in both themes; privacy
0 HIGH; i18n 0 errors; html-validate OK.

### Evaluation

*Written by Claude Code at the student's request (the teacher allowed AI-written evaluations).*

**Useful.** Readability and mobile fixes (body font, 44 px tap targets, one-row phone menu, vertical timeline) were applied without inventing missing data (project links, resume PDF, certificate dates were left out). One rule conflict was caught before commit; the icon placement was later reverted at the student's request.

---

## AI-09 · implementation (softer pixels, menu drawer)

- **Date/time:** 2026-12-06, ~21:29 – 21:42 (Asia/Almaty, UTC+5)
- **Tool / model:** Claude Code (VS Code extension) · Claude Opus 5.5 (`claude-opus-5-5`)
- **Context given:** 4 screenshots (Level 03 flag, GitHub card with the floppy sprite,
  quest log with scroll sprites, a reference night sky with soft round stars).

### Exact prompt (verbatim)

```text
прорисуй иконки во первых во второых сделай фон не таким прям пикспельным в целом сделай чуть качевтвенне именно по пикселям а то глаза режит также убери переключатель языков и темы может в отдельный сайдбар и также как нибудь придумай чтобы разделы тоже не просто висели в заголовке а были скрыты
```

### Response summary

- `tools/sprite2svg.py`: optional Scale2x smoothing (`--smooth N`, default 2) rounds the
  diagonal edges of every sprite; `build.py` keeps the display size via `data-up`.
- Level 03 flag redrawn (gold pennant with a star); KBTU logo redrawn on a 40×30 grid.
- Tech icons back to the original Simple Icons vectors (`site/assets/icons/tech/`); the
  pixel versions and `tools/icon2pixel.py` were removed.
- New `tools/starfield.py`: soft round stars with a few glows instead of square pixel stars.
- New FR-17 / AC-20: a MENU button opens a side drawer with the six sections, the language
  switcher and the theme switch (`feature-menu.js`): focus moves in, Esc / ✕ / click outside
  closes and returns focus, the page behind is `inert`. Without JS the header is unchanged.
- Tests: TC-02, TC-06, TC-29 open the menu first; TC-20 checks the no-JS header; new TC-31.

### Problems found

- `aria-label` on the drawer `<div>` failed html-validate (a plain div has no role); the
  name is now set by the script together with `role="dialog"` (`aria-labelledby`).
- The open drawer was drawn under the page cards: `.hud` has a `view-transition-name`, so it
  is its own stacking context; fixed by giving the header `position: relative; z-index: 40`.
- Scale2x turned the flag's checkerboard into a muddy pattern; the flag was redrawn with
  solid areas.

### Verification

Screenshots (ru 1366 light open/closed, ru 360 light, kk 360 dark open, ru pages dark,
sprite sheet); `run_tests.py --axe` 25 passed, 0 failed, 3 skipped (live-only); axe with
the drawer open, both themes, 1280 and 360 px: 0 violations; privacy 0 HIGH; i18n 0 errors;
html-validate OK.

### Evaluation

*Written by Claude Code at the student's request (the teacher allowed AI-written evaluations).*

**Useful.** The menu drawer and the smoother graphics answered the request. Three bugs (an invalid `aria-label`, the drawer painted under the cards, a muddy flag sprite) were found by its own validation and screenshots before the commit, not by the student.

---

## AI-10 · debugging (site looked broken after the upload to InfinityFree)

- **Date/time:** 2026-12-06, ~21:44 – 21:57 (Asia/Almaty, UTC+5)
- **Tool / model:** Claude Code (VS Code extension) · Claude Opus 5.5 (`claude-opus-5-5`)
- **Context given:** the student's screenshot of the deployed Kazakh home page; the upload
  method (zip uploaded and extracted with the InfinityFree File Manager).

### Exact prompts (verbatim)

```text
почему зип архив для релиза будто бы сломан и сайт выглядит сломанным когда импортировал в infinityfree
```

```text
заливал архивом через File Manager с распаковкой
```

### Response summary

1. Ruled out the archive: zip test OK, 135 files identical to `site/`, no backslashes,
   files at the top level, every link matches a file name with the exact letter case.
2. Ruled out the CSP: served `site/` with the `.htaccess` headers; no blocked file.
3. The screenshot showed new HTML (MENU markup) with old CSS (square pixel stars, no drawer
   styles) → browser cache. Reproduced with a two-step simulation (old site, then new site at
   the same address, with the cache times from `.htaccess`).
4. Fix (DEF-08): `build.py` adds `?v=<content hash>` to every link from HTML to our CSS, JS
   and images; `.htaccess` makes browsers re-check HTML (`no-cache`) and keeps SVG for one
   day (files linked from CSS cannot carry a hash). New TC-32 checks every link.

### Problems found

- The first simulation also served old HTML: Chromium cached the page on its own
  (heuristic caching from `Last-Modified`). The same could happen on Apache, so HTML now
  gets `Cache-Control: no-cache`.
- Running a single test (`--only TC-32`) overwrites `docs/evidence/test-results.md`; the
  full suite was run again afterwards.

### Verification

Simulation: "BROKEN (old cached CSS)" without the fix, "OK (new CSS)" with it. TC-32 fails
when one version is removed and passes on the build. Full suite with axe: 26 passed,
0 failed, 3 skipped (live-only). html-validate OK, privacy 0 HIGH, i18n 0 errors.
Still to do on the host: re-upload and check the live site (TC-23, TC-25, TC-28).

### Evaluation

*Written by Claude Code at the student's request (the teacher allowed AI-written evaluations).*

**Very useful.** The broken live site was diagnosed from evidence (archive check, header simulation, a two-step cache simulation), not by guessing, and fixed with a new test. Weak point: the cache rules that caused the problem were written by the AI earlier and were not tested for re-uploads before deployment.

---

## AI-11 · debugging (crooked footer)

- **Date/time:** 2026-12-06, ~21:57 – 22:03 (Asia/Almaty, UTC+5)
- **Tool / model:** Claude Code (VS Code extension) · Claude Opus 5.5 (`claude-opus-5-5`)
- **Context given:** screenshot of the deployed footer in the light theme.

### Exact prompt (verbatim)

```text
да, пушь в гитхаб
и исправь кривость тут
```

### Response summary

Two causes (DEF-09): the privacy link's tap-target padding pushed it below the other
footer items, and the hills sprite kept its dark colour on the white light-theme footer.
Fix: `align-items: baseline`; the hills became a CSS mask painted in `--panel` with a
`--line` outline. Then pushed DEF-08 and DEF-09 to GitHub (student's OK in the prompt).

### Verification

Screenshots light/dark at 845 and 360 px; measured text bottoms equal on desktop; full suite
with axe passed; html-validate OK.

### Evaluation

*Written by Claude Code at the student's request (the teacher allowed AI-written evaluations).*

**Useful.** Both footer problems were fixed and measured in both themes. They should have been caught earlier, when the light theme was introduced.

---

## AI-12 · documentation (submission package)

- **Date/time:** 2026-12-06, ~22:03 – 22:20 (Asia/Almaty, UTC+5)
- **Tool / model:** Claude Code (VS Code extension) · Claude Opus 5.5 (`claude-opus-5-5`)
- **Context given:** the TSIS checklist (pasted earlier in the session), all of `docs/`.

### Exact prompt (verbatim)

```text
теперь подготовь вот эти файлы для отпарвки 
report pdf 
AI evidence 
Source 
Demo 
и текст для отправки в оултуке
```

### Response summary

- `tools/export_transcript.py`: full transcript of the session from the Claude Code log
  (verbatim prompts and answers, question-dialog answers, one line per tool call; emails
  except the public one and teachers' names from the pasted course list removed).
- Times of AI-01 … AI-11 and of the initial prompt corrected against the transcript (several
  were estimated 20–55 min late).
- `tools/render_diagrams.py`; sitemap, component and sequence diagrams updated (timeline
  instead of the removed bug hunt, MENU drawer, theme/menu/timeline scripts).
- `tools/make_submission.py`: 01_Report.pdf, 03_AI_Evidence.pdf, 02_Source.txt,
  04_Demo.txt and the email text, built from `docs/`; fresh screenshots in
  `docs/evidence/final/`.
- Not written by the AI (student's own work): the reflection, the manual user test, the
  evaluations in this log, the live URL.

### Problems found

- Mermaid HTML labels produced `<br>` that is invalid in a standalone SVG; switched to SVG
  text labels.
- The transcript held teachers' names from a pasted course list; removed before committing.

### Verification

PDF pages rendered and checked (cover, tables, diagrams, screenshots, transcript);
privacy scan 0 HIGH; names and private emails absent from the working tree and history.

### Evaluation

*Written by Claude Code at the student's request (the teacher allowed AI-written evaluations).*

**Useful.** The package is built from the documents, so it cannot drift from them; while building the transcript the AI found that its own earlier time estimates in this log were up to an hour off and corrected them, and it removed teachers' names before publishing. Weak point: the reflection and evaluations needed the student's decision (the teacher allowed AI-written ones).

---

## AI-13 · testing (live site on InfinityFree)

- **Date/time:** 2026-12-06, ~22:20 – 22:40 (Asia/Almaty, UTC+5)
- **Tool / model:** Claude Code (VS Code extension) · Claude Opus 5.5 (`claude-opus-5-5`)
- **Context given:** the public URL; `tests/run_tests.py`, `docs/launch.md`, `docs/tests.md`.

### Exact prompt (verbatim)

```text
https://bakhyt.infinityfreeapp.com/
```

### Response summary

- Checked that the live site serves the latest build (same `?v=` hashes as the local one).
- First live run: 23 passed, 6 failed. All 6 were test problems caused by the host's bot
  protection and by the site's own CSP (DEF-10); the tests now pass the host check once and
  reuse its cookie, TC-29 polls instead of evaluating a string.
- Full live run: **29 passed, 0 failed, 0 skipped**, axe in both themes.
- Lighthouse mobile on `/ru/`: Performance 76 (target 90 not met → DEF-11, open),
  Accessibility 100, Best practices 100, SEO 92, LCP 2.2 s, 291 KiB.
- 11 screenshots of the live site in `docs/evidence/deployed/` (three languages, desktop and
  phone, light and dark, menu open, Kazakh letters, 404).
- `sitemap.xml` / `robots.txt` generated with the live URL; `launch.md`, `tests.md`,
  `traceability.md`, `defects.md` updated.

### Problems found

- `curl` gets no answer from the host (bot protection), so checks were done in Chromium.
- The Performance target of NFR-06 is not met on this host; recorded honestly as DEF-11
  instead of changing the target.

### Verification

`docs/evidence/test-results-live.md`, `docs/evidence/deployed/lighthouse-ru-mobile.html`,
screenshots in `docs/evidence/deployed/`.

### Evaluation

*Written by Claude Code at the student's request (the teacher allowed AI-written evaluations).*

**Useful.** The live checks found that the first failures were caused by the host's bot protection and the site's own CSP, fixed the tests, and recorded the Lighthouse Performance score (76 < 90) honestly as DEF-11 instead of changing the target.

---

## Suggested next prompts (to complete the six categories)

Each should be sent as its own message and logged here verbatim:

- **testing:** "Use qa-traceability and webapp-testing. Run tests/run_tests.py against https://<live-url>, take screenshots of every page in kk/ru/en at 360 and 1440 px into docs/evidence/deployed/, and update docs/tests.md and docs/launch.md."
- **debugging:** describe one concrete problem you saw yourself on the live site or on your phone and ask to fix it with a DEF-NN.
- **refactoring:** "Refactor site/assets/css and tools/build.py for maintainability without changing behaviour; prove it with tests/run_tests.py before and after."
- **review:** done (AI-03). Optional second reviewer: run `/code-review` or `web-design-guidelines` and log it as AI-04.
