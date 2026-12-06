# Content inventory — TSIS #01

Every piece of content considered for the site, with its language versions, source,
owner, licence and class. Facts were supplied by the student on 2026-12-06 (AI-01).

**Class** — `public`: shown on the site · `private`: kept in the repository or with the
student, never on the site · `omitted`: not used anywhere.
**KK / RU / EN** — `☐` text still to be written · `✓` written and proofread ·
`–` not applicable (not on the site, or language-neutral).
**Page** — `home`, `edu` (Levels), `inv` (Inventory), `life` (Achievements & side quests),
`plans` (Quest log), `contact` (Save point), `404`, `all`.

## Identity and intro

| ID | Item | Page | KK | RU | EN | Source / owner | Licence | Class | Notes |
|---|---|---|---|---|---|---|---|---|---|
| C-01 | Name "Bakhyt Assan" (KK/RU spelling: Бақыт Асан / Бахыт Асан — to confirm) | all | ☐ | ☐ | ☐ | student | own | public | |
| C-02 | One-line intro: 3rd-year Information Systems student at KBTU, aiming to grow into a QA engineer, confident in AI-assisted development | home | ☐ | ☐ | ☐ | student | own | public | modest wording, no "expert" |
| C-03 | Personal photo | home | – | – | – | student | own (student's consent) | public | **file not received yet**; alt text in 3 languages needed |
| C-04 | Pixel avatar sprite (generic figure, no face) | home | – | – | – | original, drawn for this project | own | public | fallback if C-03 is missing |
| C-05 | CV summary for the floating resume dialog (study, skills, projects, links) | home | ☐ | ☐ | ☐ | compiled from C-02, C-08 – C-30 | own | public | no phone, address, grades |

## Education (Levels)

| ID | Item | Page | KK | RU | EN | Source / owner | Licence | Class | Notes |
|---|---|---|---|---|---|---|---|---|---|
| C-06 | LEVEL 01: Secondary school No. 12, Karaganda Region, graduated 2024 | edu | ☐ | ☐ | ☐ | student | own | public | city/town not given — region only |
| C-07 | LEVEL 02: KBTU, Information Systems, 2024 – present, 3rd year | edu | ☐ | ☐ | ☐ | student | own | public | no KBTU logo |
| C-08 | LEVEL 03: next level — internship, summer 2027 | edu | ☐ | ☐ | ☐ | student | own | public | links to Quest log |

## Inventory — subjects

Selection of 8 completed subjects most relevant to QA, backend and AI (proposed by AI,
**student to confirm**). The one-line text for each must come from the student: what was
actually learned or built. Course codes are shown; teachers' names are not.

| ID | Item | Page | KK | RU | EN | Source / owner | Licence | Class | Notes |
|---|---|---|---|---|---|---|---|---|---|
| C-09 | CSCI1103 Programming Principles I | inv | ☐ | ☐ | ☐ | student (course list) | own | public | one line from student |
| C-10 | CSCI1204 Programming Principles II | inv | ☐ | ☐ | ☐ | student | own | public | one line from student |
| C-11 | CSCI2105 Algorithms and Data Structures | inv | ☐ | ☐ | ☐ | student | own | public | one line from student |
| C-12 | CSCI2104 Databases | inv | ☐ | ☐ | ☐ | student | own | public | one line from student |
| C-13 | CSCI2106 Object-Oriented Programming and Design | inv | ☐ | ☐ | ☐ | student | own | public | one line from student |
| C-14 | INFT2205 Web Development | inv | ☐ | ☐ | ☐ | student | own | public | one line from student |
| C-15 | INFT2102 IT Infrastructure and Computer Networks | inv | ☐ | ☐ | ☐ | student | own | public | one line from student |
| C-16 | STAT2201 Statistics | inv | ☐ | ☐ | ☐ | student | own | public | one line from student |
| C-17 | In progress (fall 2026): CSCI2208 Software Engineering, CSCI3237 Introduction to Machine Learning, INFT4111 Cyber Security Fundamentals, INFT3107 Basics of Information Systems | inv | ☐ | ☐ | ☐ | student | own | public | labelled "in progress" |
| C-18 | Other completed subjects (languages, history, maths, humanities, PE, Computer Architecture, ICT, Ethical Digital Design) | – | – | – | – | student | own | omitted | not needed; can replace any of C-09 – C-16 if the student prefers |
| C-19 | Teachers' names, rooms, timetable | – | – | – | – | student's timetable | — | omitted | other people's names |
| C-20 | Grades, GPA, transcript | – | – | – | – | — | — | omitted | forbidden by TSIS |

## Inventory — projects

| ID | Item | Page | KK | RU | EN | Source / owner | Licence | Class | Notes |
|---|---|---|---|---|---|---|---|---|---|
| C-21 | **Smart Campus Room Availability Checker** — checks which campus rooms are free; course project, solo full-stack, fall 2026, built with Bolt.new | inv | ☐ | ☐ | ☐ | student | own | public | course name and link — to confirm |
| C-22 | **ReqCheck** — AI agents that check software requirements; built by a team at BCC-HUB x MNU FinTech Hackathon (Nov 2026); role: AI-agent architecture and QA (tested the agent against the requirements); stack: Python, Jinja templates, HTML | inv, life | ☐ | ☐ | ☐ | student / team | team's own | public | teammates not named; link — to confirm |
| C-23 | **OneStep** — educational platform for school graduates preparing for the ENT, with gamification and an individual AI tutor; solo founder; Python (FastAPI) + React; in development | inv | ☐ | ☐ | ☐ | student | own | public | live site link — to confirm |
| C-24 | **Gradecast** — predicts students' final grades from demographic, social and school data with regression models (UCI Student Performance dataset); team project; Python, NumPy, pandas | inv | ☐ | ☐ | ☐ | student / team | team's own; dataset: UCI, CC BY 4.0 | public | student's role — to confirm |
| C-25 | **Quat Gym** — gym booking system: barcode entry, group classes with a waiting list, "flames" gamification, statistics, AI coach, installable PWA, languages EN/RU/KZ/中文; team project; role: security architecture and QA | inv | ☐ | ☐ | ☐ | student / team | team's own | public | **stack conflict to resolve:** Django + SQLite vs FastAPI + React |
| C-26 | **Pension Fund Evaluator** — Streamlit app for a Kazakhstani saver choosing between ENPF and a private pension asset manager: real (after-inflation) return, risk and M² vs ENPF (% per year), compared with ENPF and a tenge deposit; Python | inv | ☐ | ☐ | ☐ | student | own | public | solo or team — to confirm |
| C-27 | Project links (GitHub repositories, demos) | inv | – | – | – | student | — | omitted | until the student approves each link |

## Achievements & side quests

| ID | Item | Page | KK | RU | EN | Source / owner | Licence | Class | Notes |
|---|---|---|---|---|---|---|---|---|---|
| C-28 | Hobby: football / futsal — played competitively from 8th grade with the team "Zhastar", including Republic of Kazakhstan championship tournaments | life | ☐ | ☐ | ☐ | student | own | public | start year vs 2019 result — to confirm |
| C-29 | Hobbies: reading books, watching anime | life | ☐ | ☐ | ☐ | student | own | public | no anime images or characters (copyright) |
| C-30 | Achievement: 3rd place, Winter Futsal Championship of the Republic of Kazakhstan, 2019, with MFK SDYUSSHOR Saran | life | ☐ | ☐ | ☐ | student | own | public | no club logo; age group — optional |
| C-31 | Achievement: participant, BCC-HUB x MNU FinTech Hackathon, Nov 2026 (team built ReqCheck) | life | ☐ | ☐ | ☐ | student | own | public | no place claimed; no organiser logos |
| C-32 | Certificates (title only): "AI Fundamentals" (Google), "Computer Networks Essentials" | life | ☐ | ☐ | ☐ | student | own | public | exact titles, issuers and years — to confirm |
| C-33 | Certificate scans / PDFs | – | – | – | – | student | — | omitted | documents are forbidden |
| C-34 | Skill: AI-assisted development — Claude Code, LLM APIs, AI-agent architecture design, automating tasks with AI | home, life | ☐ | ☐ | ☐ | student | own | public | concrete tools, no level claims |
| C-35 | Extracurricular: vice-president of the KBTU dormitory student council (current academic year) — takes part in key decisions and plans events and projects | life | ☐ | ☐ | ☐ | student | own | public | |

## Quest log (plans)

| ID | Item | Page | KK | RU | EN | Source / owner | Licence | Class | Notes |
|---|---|---|---|---|---|---|---|---|---|
| C-36 | Quest (active): grow into a QA engineer | plans | ☐ | ☐ | ☐ | student | own | public | |
| C-37 | Quest (planned): internship in QA, Java & Spring backend or AI engineering — summer 2027 | plans | ☐ | ☐ | ☐ | student | own | public | |

## Save point (contact)

| ID | Item | Page | KK | RU | EN | Source / owner | Licence | Class | Notes |
|---|---|---|---|---|---|---|---|---|---|
| C-38 | Public email asanbahit@gmail.com | contact, home | – | – | – | student | own | public | chosen as public by the student; also visible in git commits |
| C-39 | LinkedIn https://www.linkedin.com/in/bakhyt-assan/ | contact | – | – | – | student | own | public | |
| C-40 | GitHub https://github.com/Assan-Bakhyt | contact | – | – | – | student | own | public | |
| C-41 | Contact form labels, hints and error messages | contact | ☐ | ☐ | ☐ | original | own | public | mailto, no storage |
| C-42 | Privacy statement | contact | ☐ | ☐ | ☐ | original | own | public | see `docs/privacy-ethics.md` |
| C-43 | Phone number | – | – | – | – | — | — | omitted | forbidden |
| C-44 | Home address, city of residence, dormitory room | – | – | – | – | — | — | omitted | forbidden |
| C-45 | IIN, student ID number, passport or ID scans | – | – | – | – | — | — | omitted | forbidden |
| C-46 | Teammates', classmates', teachers' names and photos | – | – | – | – | — | — | omitted | no permission |

## UI text, game screens, assets

| ID | Item | Page | KK | RU | EN | Source / owner | Licence | Class | Notes |
|---|---|---|---|---|---|---|---|---|---|
| C-47 | Navigation, screen titles (TITLE SCREEN, LEVELS, INVENTORY, ACHIEVEMENTS, QUEST LOG, SAVE POINT), PRESS START, language names | all | ☐ | ☐ | ☐ | original | own | public | terms fixed in `docs/glossary.md` |
| C-48 | Page `<title>` and meta descriptions (7 pages × 3 languages) | all | ☐ | ☐ | ☐ | original | own | public | |
| C-49 | Toast texts "Achievement unlocked: …", bug hunt texts | home, all | ☐ | ☐ | ☐ | original | own | public | |
| C-50 | GAME OVER — CONTINUE? page | 404 | ☐ | ☐ | ☐ | original | own | public | one page, three languages |
| C-51 | Sprites `resume`, `bug` (+ avatar, star, trophy, heart, book, laptop, building to draw) | all | – | – | – | original ASCII sprites, `site/assets/sprites/src/` | own | public | decorative ones `aria-hidden` |
| C-52 | Fonts Press Start 2P, Tiny5, IBM Plex Mono | all | – | – | – | Fontsource npm packages | SIL OFL 1.1 | public | see `LICENSES.md` |
| C-53 | Reference screenshots `docs/inspiration/ref-01…06.png` | – | – | – | – | third-party websites | all rights reserved by their owners | private | repository only, mood only, never deployed |
| C-54 | Font check screenshot `docs/inspiration/font-check-kazakh.png` | – | – | – | – | original | own | private | evidence |
| C-55 | Chrome Web Store screenshot, university timetable screenshot | – | – | – | – | third parties | — | omitted | not stored in the repository |
