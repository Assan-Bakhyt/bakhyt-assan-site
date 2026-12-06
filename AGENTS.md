# AGENTS.md — TSIS #01 Personal Website

Instruction file for AI coding agents (Claude Code and others) working in this repository.

## Scope

Original personal website of Bakhyt Assan, Information Systems student at KBTU (Almaty),
built through a documented vibe-coding workflow for CSCI2208 Software Engineering, TSIS #01.
- Three complete languages: Kazakh (kk), Russian (ru), English (en).
- Desktop and mobile (from 360 px).
- Static site hosted on InfinityFree free subdomain over HTTPS.
- Out of scope: authentication, backend, database, analytics, paid services.

Required content: home intro + language selector; education (KBTU, major, previous
school); completed subjects / learning portfolio; hobbies, achievements,
extracurricular; projects / evidence of skills; future plans; contacts +
privacy statement.

## Visual concept (locked — DD-01)

An original pixel-art / 8-bit retro game UI: the site is a small game about the
student's journey. Rules, palette and motion: `.claude/skills/pixel-art-ui/SKILL.md`.

| Page | Game screen |
|---|---|
| index | Title screen (intro, floating resume, start-menu language select) |
| education | Levels / world map (school → KBTU → next) |
| portfolio | Inventory (completed subjects and projects) |
| life | Achievements & side quests (hobbies, achievements, extracurricular) |
| plans | Quest log (future plans) |
| contact | Save point (contacts, form, privacy statement) |
| 404 | GAME OVER — CONTINUE? |

Inspiration screenshots in `docs/inspiration/` are for mood only: never copy
characters, logos, layouts or text from them.

Fonts (self-hosted, SIL OFL 1.1, verified for Kazakh ә ғ қ ң ө ұ ү һ і),
`@font-face` rules in `site/assets/css/fonts.css`:
- Press Start 2P 400 — headings and big labels only (≥ 16 px)
- Tiny5 400 — HUD labels, badges, small UI text (≥ 16 px)
- IBM Plex Sans 400/700 — all body text (paragraphs, item names, form fields)
- IBM Plex Mono 400/700 — kept for small monospaced meta if needed

## Repository map

```
site/                 deployable files (upload contents to InfinityFree htdocs)
  index.html          language chooser
  kk/ ru/ en/         same page set in each language
  assets/css/         fonts.css (@font-face), tokens.css, base.css, layout.css, components.css
  assets/js/          feature-*.js (progressive enhancement only)
  assets/fonts/       woff2 files + each font's LICENSE
  assets/sprites/     generated SVG sprites (do not edit by hand)
  assets/sprites/src/ ASCII sprite sources (*.txt) — edit these
  assets/img/
  404.html .htaccess robots.txt sitemap.xml
tools/                sprite2svg.py (sprite converter), font-check.html (Kazakh font test)
docs/                 requirements, design, diagrams, tests, evidence, AI log, review
.claude/skills/       project skills (see below)
LICENSES.md           every reused font/icon/image/library with licence
README.md             overview, how to run, how to deploy
```

## Commands

```bash
python3 -m http.server 8000 --directory site                          # local preview
python3 .claude/skills/trilingual-i18n/scripts/check_i18n.py site     # i18n completeness
python3 .claude/skills/privacy-guard/scripts/privacy_scan.py . --allow-email <public email>
npx -y html-validate "site/**/*.html"                                 # HTML validation
python3 tools/sprite2svg.py site/assets/sprites/src site/assets/sprites  # rebuild sprites
```

## Conventions

- Semantic HTML5; one `<h1>` per page; content in HTML, presentation in CSS.
- CSS custom properties from `assets/css/tokens.css`; no inline styles.
- Vanilla JS only, `defer`, each feature in its own file; site works without JS.
- Same file names in kk/ru/en; terms from `docs/glossary.md`.
- Commits: small and meaningful, imperative mood, reference IDs:
  `feat(FR-04): add education timeline`, `fix(DEF-02): ...`, `review: R-03 ...`.
- No secrets, no private data, no filler or dummy text, no invented facts.

## Workflow and skills (in this order)

1. `tsis-requirements-design` — requirements, stories, AC, backlog, design, UML (before code)
2. `pixel-art-ui` (locked concept, main design source) + `site-concept` step 3
   (design-direction.md, tokens, DD-01); `frontend-design` for craft
3. Implementation + `trilingual-i18n` on every page
4. `signature-features` (+ `animate`, `find-animation-opportunities`)
5. `privacy-guard` before every commit
6. `qa-traceability` (+ `webapp-testing`, `web-design-guidelines`, `break-ui`)
7. `agentic-review` (+ `code-review`)
8. `infinityfree-deploy`
Throughout: `ai-evidence-log` after every meaningful task.

## Acceptance criteria

Defined in `docs/requirements.md` (AC-01 …) and traced in `docs/traceability.md`.
Definition of done: public HTTPS site with no broken links or missing assets;
complete, consistent KK/RU/EN content on desktop and mobile; evidence traces
requirements → design → code → tests → review → deployment.
