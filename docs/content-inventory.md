# Content inventory — TSIS #01

Every piece of content considered for the site, with its language versions, source,
owner, licence and class. Facts were supplied by the student on 2026-12-06 (AI-01).

**Class** — `public`: shown on the site · `private`: kept in the repository or with the
student, never on the site · `omitted`: not used anywhere.
**KK / RU / EN** — `☐` text still to be written · `✎` written (in `content/*.json`), waiting for the student's proofreading · `✓` proofread ·
`–` not applicable (not on the site, or language-neutral).
**Page** — `home`, `edu` (Levels), `inv` (Inventory), `life` (Achievements & side quests),
`plans` (Quest log), `contact` (Save point), `404`, `all`.

## Identity and intro

| ID | Item | Page | KK | RU | EN | Source / owner | Licence | Class | Notes |
|---|---|---|---|---|---|---|---|---|---|
| C-01 | Name: Bakhyt Assan (EN) · Бахыт Асан (RU) · Бақыт Асан (KK) | all | ✎ | ✎ | ✎ | student | own | public | spelling confirmed by the student (AI-02) |
| C-02 | One-line intro: 3rd-year Information Systems student at KBTU, aiming to grow into a QA engineer, confident in AI-assisted development | home | ✎ | ✎ | ✎ | student | own | public | modest wording, no "expert" |
| C-03 | Personal photo | home | – | – | – | student | own (student's consent) | public | received 2026-12-06 (image made with Google Gemini); published as `site/assets/img/photo.jpg`, 384×384, no metadata (tools/photo_prep.py); original kept out of git |
| C-04 | Pixel avatar sprite (generic figure, no face) | home, start, HUD | – | – | – | original, drawn for this project | own | public | used while C-03 is missing |
| C-05 | CV summary for the floating resume dialog (study, skills, projects, links) | home | ✎ | ✎ | ✎ | compiled from C-02, C-08 – C-30 | own | public | no phone, address, grades |

## Education (Levels)

| ID | Item | Page | KK | RU | EN | Source / owner | Licence | Class | Notes |
|---|---|---|---|---|---|---|---|---|---|
| C-06 | LEVEL 01: Secondary school No. 12, Karaganda Region, graduated 2024 | edu | ✎ | ✎ | ✎ | student | own | public | city/town not given — region only |
| C-07 | LEVEL 02: KBTU, Information Systems, 2024 – present, 3rd year | edu | ✎ | ✎ | ✎ | student | own | public | no KBTU logo |
| C-08 | LEVEL 03: next level — internship, summer 2027 | edu | ✎ | ✎ | ✎ | student | own | public | links to Quest log |

## Inventory — subjects

Selection of 8 completed subjects most relevant to QA, backend and AI (proposed by AI,
accepted by the student). By the student's decision (AI-02) there is no per-subject
description; each slot shows the course code, the official name, an area tag and the
semester it was completed (semesters follow the order of the student's course list).
Teachers' names are not shown.

| ID | Item | Page | KK | RU | EN | Source / owner | Licence | Class | Notes |
|---|---|---|---|---|---|---|---|---|---|
| C-09 | CSCI1103 Programming Principles I | inv | ✎ | ✎ | ✎ | student (course list) | own | public | shown: area + semester (Programming · Fall 2024) |
| C-10 | CSCI1204 Programming Principles II | inv | ✎ | ✎ | ✎ | student | own | public | shown: area + semester (Programming · Spring 2025) |
| C-11 | CSCI2105 Algorithms and Data Structures | inv | ✎ | ✎ | ✎ | student | own | public | shown: area + semester (Algorithms · Fall 2025) |
| C-12 | CSCI2104 Databases | inv | ✎ | ✎ | ✎ | student | own | public | shown: area + semester (Data · Fall 2025) |
| C-13 | CSCI2106 Object-Oriented Programming and Design | inv | ✎ | ✎ | ✎ | student | own | public | shown: area + semester (Programming · Spring 2026) |
| C-14 | INFT2205 Web Development | inv | ✎ | ✎ | ✎ | student | own | public | shown: area + semester (Web · Spring 2026) |
| C-15 | INFT2102 IT Infrastructure and Computer Networks | inv | ✎ | ✎ | ✎ | student | own | public | shown: area + semester (Networks · Spring 2026) |
| C-16 | STAT2201 Statistics | inv | ✎ | ✎ | ✎ | student | own | public | shown: area + semester (Data · Fall 2025) |
| C-17 | In progress (fall 2026): CSCI3237 Introduction to Machine Learning, CSCI2208 Software Engineering | inv | ✎ | ✎ | ✎ | student | own | public | ML added at the student's request (AI-02) |
| C-18 | Other completed and current subjects (languages, history, maths, humanities, PE, Computer Architecture, ICT, Ethical Digital Design, Cyber Security Fundamentals, Business communication, Basics of IS, Fundamentals of Business for IS) | – | – | – | – | student | own | omitted | not needed; can replace any of C-09 – C-16 |
| C-19 | Teachers' names, rooms, timetable | – | – | – | – | student's timetable | — | omitted | other people's names |
| C-20 | Grades, GPA, transcript | – | – | – | – | — | — | omitted | forbidden by TSIS |

## Inventory — projects

| ID | Item | Page | KK | RU | EN | Source / owner | Licence | Class | Notes |
|---|---|---|---|---|---|---|---|---|---|
| C-21 | **Smart Campus Room Availability Checker** — checks which campus rooms are available; Software Engineering course project, solo full-stack, fall 2026, built with Bolt.new | inv | ✎ | ✎ | ✎ | student | own | public | course confirmed (AI-02) |
| C-22 | **ReqCheck** — AI agents that check software requirements; built by a team at BCC-HUB x MNU FinTech Hackathon (Nov 2026); role: AI-agent architecture and QA; stack: Python, Jinja, HTML | inv, life | ✎ | ✎ | ✎ | student / team | team's own | public | teammates not named |
| C-23 | **OneStep** — education platform for school graduates preparing for the ENT, with gamification and an individual AI tutor; solo founder; Python (FastAPI) + React; in development | inv, plans | ✎ | ✎ | ✎ | student | own | public | |
| C-24 | **Gradecast** — predicts students' final grades from demographic, social and school data with regression models (UCI Student Performance dataset); team project; role: modelling lead (machine learning); Python, NumPy, pandas | inv | ✎ | ✎ | ✎ | student / team | team's own; dataset: UCI, CC BY 4.0 | public | role confirmed (AI-02) |
| C-25 | **Quat Gym** — gym booking system: barcode entry, group classes with a waiting list, "flames" gamification, statistics, AI coach, installable PWA, EN/RU/KZ/中文; team project; role: security architecture and QA; Python, Django, SQLite | inv, plans | ✎ | ✎ | ✎ | student / team | team's own | public | stack confirmed: Django + SQLite (AI-02) |
| C-26 | **Pension Fund Evaluator** — Streamlit app for a Kazakhstani saver choosing between ENPF and a private portfolio manager (real return, risk, M² vs ENPF); solo; Python | inv | ✎ | ✎ | ✎ | student | own | public | solo confirmed (AI-02) |
| C-27 | Links to individual project repositories and demos | – | – | – | – | student | — | omitted | student's decision: one GitHub profile link instead (C-40, "All my projects are on GitHub" card on the Inventory page) |

## Achievements & side quests

| ID | Item | Page | KK | RU | EN | Source / owner | Licence | Class | Notes |
|---|---|---|---|---|---|---|---|---|---|
| C-28 | Hobby: football — played competitively from 2017 (team Zhastar, tournaments and national championships); invited to MFK SDYUSSHOR Saran in 2019 | life | ✎ | ✎ | ✎ | student | own | public | dates confirmed (AI-02) |
| C-29 | Hobbies: reading books, watching anime | life | ✎ | ✎ | ✎ | student | own | public | no anime images or characters (copyright) |
| C-30 | Achievement: 3rd place, Winter Futsal Championship of the Republic of Kazakhstan, 2019, with MFK SDYUSSHOR Saran | life | ✎ | ✎ | ✎ | student | own | public | no club logo; age group — optional |
| C-31 | Achievement: participant, BCC-HUB x MNU FinTech Hackathon, Nov 2026 (team built ReqCheck) | life | ✎ | ✎ | ✎ | student | own | public | no place claimed; no organiser logos |
| C-32 | Certificates (title only): "AI Fundamentals" (Google), "Computer Networks Essentials" (Cisco Networking Academy) | life | ✎ | ✎ | ✎ | student | own | public | issuers confirmed (AI-02); years not shown |
| C-33 | Certificate scans / PDFs | – | – | – | – | student | — | omitted | documents are forbidden |
| C-34 | Skill: AI-assisted development — Claude Code, LLM APIs, AI-agent architecture design, automating tasks with AI | home, life | ✎ | ✎ | ✎ | student | own | public | concrete tools, no level claims |
| C-35 | Extracurricular: vice-president of the KBTU dormitory student council (current academic year) — takes part in key decisions and plans events and projects | life | ✎ | ✎ | ✎ | student | own | public | |

## Quest log (plans)

| ID | Item | Page | KK | RU | EN | Source / owner | Licence | Class | Notes |
|---|---|---|---|---|---|---|---|---|---|
| C-36 | Quest (active): grow into a QA engineer | plans | ✎ | ✎ | ✎ | student | own | public | |
| C-37 | Quest (planned): internship in QA, Java & Spring backend or AI engineering — summer 2027 | plans | ✎ | ✎ | ✎ | student | own | public | |

## Save point (contact)

| ID | Item | Page | KK | RU | EN | Source / owner | Licence | Class | Notes |
|---|---|---|---|---|---|---|---|---|---|
| C-38 | Public email asanbahit@gmail.com | contact, home | – | – | – | student | own | public | chosen as public by the student; also visible in git commits |
| C-39 | LinkedIn https://www.linkedin.com/in/bakhyt-assan/ | contact | – | – | – | student | own | public | |
| C-40 | GitHub https://github.com/Assan-Bakhyt | contact | – | – | – | student | own | public | |
| C-41 | Contact form labels, hints and error messages | contact | ✎ | ✎ | ✎ | original | own | public | mailto, no storage |
| C-42 | Privacy statement | contact | ✎ | ✎ | ✎ | original | own | public | see `docs/privacy-ethics.md` |
| C-43 | Phone number | – | – | – | – | — | — | omitted | forbidden |
| C-44 | Home address, city of residence, dormitory room | – | – | – | – | — | — | omitted | forbidden |
| C-45 | IIN, student ID number, passport or ID scans | – | – | – | – | — | — | omitted | forbidden |
| C-46 | Teammates', classmates', teachers' names and photos | – | – | – | – | — | — | omitted | no permission |

## UI text, game screens, assets

| ID | Item | Page | KK | RU | EN | Source / owner | Licence | Class | Notes |
|---|---|---|---|---|---|---|---|---|---|
| C-47 | Navigation, screen titles (TITLE SCREEN, LEVELS, INVENTORY, ACHIEVEMENTS, QUEST LOG, SAVE POINT), PRESS START, language names | all | ✎ | ✎ | ✎ | original | own | public | terms fixed in `docs/glossary.md` |
| C-48 | Page `<title>` and meta descriptions (7 pages × 3 languages) | all | ✎ | ✎ | ✎ | original | own | public | |
| C-50 | KBTU logo (education level 02) | education | ✎ | ✎ | ✎ | KBTU (supplied by student) | trademark, identification only | public | redrawn as pixel art `site/assets/icons/kbtu.svg` (source `icons/src/kbtu.txt`); original file kept out of git |
| C-51 | Telegram username @Sandew | contact | ✎ | ✎ | ✎ | student | own | public | added at the student's request 2026-12-06 |
| C-52 | Reading: self-development, religious and technical books; anime: Naruto, Hajime no Ippo, Black Clover motivate and relax | life | ✎ | ✎ | ✎ | student | own | public | student's words 2026-12-06; titles only, no images of characters |
| C-49 | Toast texts "Achievement unlocked: …", timeline events (only facts already in C-xx rows), theme switch labels | home, all | ✎ | ✎ | ✎ | original | own | public | |
| C-50 | GAME OVER — CONTINUE? page | 404 | ✎ | ✎ | ✎ | original | own | public | one page, three languages |
| C-51 | Sprites `resume`, `bug` (+ avatar, star, trophy, heart, book, laptop, building to draw) | all | – | – | – | original ASCII sprites, `site/assets/sprites/src/` | own | public | decorative ones `aria-hidden` |
| C-52 | Fonts Press Start 2P, Tiny5, IBM Plex Mono | all | – | – | – | Fontsource npm packages | SIL OFL 1.1 | public | see `LICENSES.md` |
| C-53 | Reference screenshots `docs/inspiration/ref-01…06.png` | – | – | – | – | third-party websites | all rights reserved by their owners | private | repository only, mood only, never deployed |
| C-54 | Font check screenshot `docs/inspiration/font-check-kazakh.png` | – | – | – | – | original | own | private | evidence |
| C-55 | Chrome Web Store screenshot, university timetable screenshot | – | – | – | – | third parties | — | omitted | not stored in the repository |
