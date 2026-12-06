---
name: tsis-requirements-design
description: Produce the TSIS requirements baseline and design package — scope, ≥8 FR, ≥6 NFR, ≥6 user stories with Given/When/Then, prioritized backlog with iterations, sitemap, wireframes, Mermaid UML diagrams, architecture and design decisions. Use at project start (before code) and whenever requirements or architecture change.
---

# Requirements baseline (Task 1) and design (Task 3)

Write everything in Markdown under `docs/` so it can be pasted into `01_Report.pdf`.
Use stable IDs and never renumber: FR-01, NFR-01, US-01, AC-01, DD-01, TC-01.

## 1. `docs/requirements.md`

- **Target audience** (e.g. recruiters for QA/backend internships, teachers,
  fellow students), **user goals**, **scope**, **constraints** (InfinityFree static
  hosting, free tools only, deadline), **risks**, **exclusions** (e.g. no login,
  no blog, no analytics).
- **≥ 8 FR**, each testable. Cover: home intro + language selector, education
  (KBTU, major, school), subjects/portfolio, hobbies/achievements/extracurricular,
  projects, future plans, contacts + privacy statement, language switching,
  contact form validation, each signature feature.
- **≥ 6 NFR** covering ALL of: responsiveness, usability, accessibility,
  privacy, security, performance, maintainability. Make them measurable
  (e.g. "Lighthouse Accessibility ≥ 90 on mobile", "works from 360 px width",
  "LCP < 2.5 s on the deployed site", "no secrets in repository").
- **≥ 6 user stories** `US-NN: As a <role>, I want <goal>, so that <benefit>`
  each with ≥ 1 `AC-NN: Given … When … Then …`. Link each US to FR IDs.
- **Backlog**: table ID · item · priority (MoSCoW) · iteration · status.
  At least **2 iterations**. Add a "Changes after checkpoint" log:
  `Iteration 1 → 2: what changed and why (teacher feedback / testing)`.

## 2. Design (`docs/design.md` + `docs/diagrams/`)

- **Sitemap** — Mermaid `flowchart` in `docs/diagrams/sitemap.mmd`.
- **Wireframes** — low-fidelity desktop + mobile for home and one inner page
  (`docs/wireframes/*.svg` or clean ASCII boxes; low-fi is fine).
- **One use-case or sequence diagram** — recommended: sequence of "visitor
  switches language on the Education page" (`docs/diagrams/language-switch.mmd`).
- **One component or class diagram** — pages, shared CSS (tokens, layout,
  components), JS feature modules, assets (`docs/diagrams/components.mmd`).
- Diagrams in editable Mermaid (or PlantUML) source; also render them to SVG/PNG
  for the report (e.g. `npx -y @mermaid-js/mermaid-cli -i in.mmd -o out.svg`).
- **Architecture text**: page/component structure, navigation, language-switching
  mechanism, storage approach (static files; `localStorage` only for theme).
- **≥ 2 design decisions** `DD-NN` with context · options · decision · trade-offs.
  Typical: DD-01 visual concept (from site-concept), DD-02 folder-per-language,
  DD-03 vanilla JS vs framework, DD-04 mailto form vs backend form.
- **Reuse**: list every reused component/library/font/icon with its licence in
  `LICENSES.md`.

## Done when

All minimum counts are met, every AC is testable, diagrams render, and the
student has read and agreed with the requirements.
