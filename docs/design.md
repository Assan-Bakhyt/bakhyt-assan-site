# Design — TSIS #01 personal website of Bakhyt Assan

Related: `docs/requirements.md` (FR/NFR/AC), `docs/design-direction.md` (visual
concept, tokens, DD-01), diagrams in `docs/diagrams/`, wireframes in `docs/wireframes/`.

## 1. Architecture

A **static site generated at build time**. There is no server code, database or
login.

```
content/{kk,ru,en}.json  ──►  tools/build.py  ──►  site/{kk,ru,en}/*.html, site/index.html, site/404.html
site/assets/sprites/src/*.txt ──► tools/sprite2svg.py ──► site/assets/sprites/*.svg
site/assets/css/*.css, site/assets/js/feature-*.js, site/assets/fonts/*.woff2   (hand-written / copied)
site/  ──►  upload to InfinityFree htdocs (Apache, HTTPS)
```

- **Content** (all visible text, per language) lives only in `content/*.json`.
- **Structure** (HTML templates for every page) lives only in `tools/build.py`;
  every language gets byte-for-byte the same markup, only the text differs.
- **Presentation** lives in four CSS files loaded in order:
  `fonts.css` (@font-face) → `tokens.css` (design tokens) → `base.css` (reset,
  typography, focus, reduced motion) → `layout.css` (HUD, screens, grids, footer) →
  `components.css` (panels, buttons, every game screen).
- **Behaviour** is progressive enhancement: one deferred file per feature in
  `site/assets/js/`. Without JS every page is complete and readable.
- The generated HTML is committed, so the deployable folder is always ready and
  reviewable; it is never edited by hand.

Diagram: `docs/diagrams/components.mmd`.

## 2. Page structure

| File (same in `kk/`, `ru/`, `en/`) | Game screen | Main content | FR |
|---|---|---|---|
| `site/index.html` | Start menu | name, language menu | FR-01 |
| `index.html` | Title screen | avatar, name, role, intro, PRESS START, floating resume + dialog, timeline (iteration 3; was the QA-zone bug hunt) | FR-02, FR-11, FR-13 |
| `education.html` | Levels | 3 levels: school, KBTU, internship | FR-03 |
| `portfolio.html` | Inventory | 8 completed subjects, 2 in progress, 6 projects, GitHub card | FR-04, FR-05 |
| `life.html` | Achievements | achievements, side quests (hobbies), guild (student council) | FR-06 |
| `plans.html` | Quest log | 3 quests with status | FR-07 |
| `contact.html` | Save point | links, form, privacy statement | FR-08, FR-09 |
| `site/404.html` | GAME OVER | links home in KK/RU/EN | FR-14 |

Every language page shares one skeleton:

```
<a class="skip-link">           skip to content
<header class="hud">            name (home link) · language switcher · stage navigation (6 links)
<main id="main" class="screen"> one <h1>, sections with <h2>, items with <h3>
<footer class="footer">         copyright · "built with Claude Code" · privacy link
<div class="toast-region" aria-live="polite">   achievement toasts
```

Components: `panel`, `btn`, `badge`, `slot` (inventory item), `item` (project),
`card` (achievement), `level`, `quest`, `field` (form), `toast`, `dialog`.

## 3. Navigation

- The **HUD stage select** is an ordered list of six links in the order of the
  journey (it is a real sequence, hence `<ol>`). Each link shows the game name and
  a plain name ("Levels / Education") so non-gamers are never lost (NFR-02).
  The current page has `aria-current="page"` and a gold background.
- In-page "next" buttons follow the journey: Title → Levels (PRESS START) →
  Quest log.
- Iteration 6 (FR-17): with JS the stage select, the language switcher and the theme
  switch live in a side drawer opened by one MENU button (focus moves in, Esc / ✕ / click
  outside closes, the page behind is `inert`). Without JS they are shown in the header.
- A skip link jumps over the HUD to `<main>`.
- Sitemap: `docs/diagrams/sitemap.mmd`.

## 4. Language switching

- One folder per language with identical file names (DD-02). The switcher on every
  page (inside the MENU drawer since iteration 6) links to **the same file** in the other
  folders: `../en/education.html`.
- Each page has `<html lang>`, a translated `<title>` and meta description, and
  `<link rel="alternate" hreflang>` to its two translations.
- The root `index.html` is a language chooser styled as a game start menu (FR-01):
  plain links that work without JS; with JS, ↑/↓ move the cursor.
- No cookies or storage are used to remember the language; the URL is the state.
- Sequence diagram: `docs/diagrams/language-switch.mmd`.

## 5. Data and storage

| Data | Where | Why |
|---|---|---|
| All site content | static JSON → static HTML | no backend on free hosting, no runtime dependency |
| Shown achievement toasts | `sessionStorage` of the current tab | show each toast once per visit; nothing personal, cleared when the tab closes |
| Contact messages | not stored; the visitor's own mail client sends them | privacy, no server (DD-04) |
| Language | the URL folder (`/kk/`, `/ru/`, `/en/`) | shareable, works without JS |

No cookies, analytics or third-party requests (NFR-04).

## 6. Design decisions

### DD-01 · Visual concept — pixel-art retro game
See `docs/design-direction.md`.

### DD-02 · Language switching — one folder per language

| | |
|---|---|
| Context | Three complete languages, static hosting, correct `lang` and metadata per page. |
| Options | (a) **folder per language** with static pages; (b) one page + JS dictionary that swaps text; (c) query parameter `?lang=` + JS. |
| Decision | (a). |
| Trade-offs | + works without JS, each page has the right `lang`, title, description and hreflang (SEO, screen readers), shareable URLs, `check_i18n.py` can verify completeness. − text is duplicated across 18 files — solved by DD-03 (generated from JSON). (b)/(c) would show the wrong language before JS runs and break with JS off. |

### DD-03 · Static generation from JSON with a small Python script

| | |
|---|---|
| Context | 18 language pages must stay structurally identical; the student must be able to explain every line. |
| Options | (a) hand-write 18 HTML files; (b) a framework / static site generator (Astro, Eleventy, Hugo); (c) **one ~400-line Python script with the standard library**. |
| Decision | (c) `tools/build.py`. |
| Trade-offs | + no dependencies to install or audit, identical markup in every language, one place for each text, easy to read. − HTML templates live in Python f-strings (less pretty than a template language); generated files must not be edited by hand (stated at the top of the script and in AGENTS.md). (a) drifts out of sync quickly; (b) adds node_modules and concepts the project does not need. |

### DD-04 · Contact form — client-side validation + `mailto:`

| | |
|---|---|
| Context | The InfinityFree free plan does not reliably send mail from PHP; the site promises not to store visitor data. |
| Options | (a) PHP `mail()` on the host; (b) third-party form service (Formspree, Google Forms); (c) **validate in the browser, then open the visitor's mail client via `mailto:`**. |
| Decision | (c). |
| Trade-offs | + no server, no storage, no third party, the visitor sees and sends the message themselves; − needs a configured mail client — the email address is therefore also shown as a link next to the form. (a) is unreliable on the free plan and adds spam/security work; (b) sends visitor data to a third party. |

### DD-05 · Vanilla JavaScript, one file per feature

| | |
|---|---|
| Context | Five small interactive features; site must work without JS. |
| Options | (a) **vanilla JS modules loaded with `defer`**; (b) a framework (React, Alpine). |
| Decision | (a). |
| Trade-offs | + zero dependencies, ~6 KB total, each feature isolated and testable, nothing breaks when a feature fails. − some DOM boilerplate. A framework would add weight and a build step for no benefit. |

### DD-06 · Original ASCII sprites converted to SVG

| | |
|---|---|
| Context | Pixel art must be original and crisp at any zoom; no third-party icons. |
| Options | (a) PNG sprites drawn in an editor; (b) icon packs; (c) **ASCII grids → SVG with `tools/sprite2svg.py`**. |
| Decision | (c). |
| Trade-offs | + text sources are diff-able in Git and provably original, SVG stays sharp, tiny files; − drawing in a text grid is slower than in an editor. (b) would need licences and would look generic. |

## 7. Reuse and licences

Reused: three fonts (SIL OFL 1.1) — see `LICENSES.md`. Everything else (HTML, CSS,
JS, sprites, scripts) is original. No libraries are loaded by the site. Test-only
tools (Playwright, axe-core, html-validate) are not part of the site and are
installed outside the repository.

## 8. Wireframes

Low-fidelity, desktop and mobile: `docs/wireframes/home.md` (title screen) and
`docs/wireframes/inner-page.md` (Inventory as an example inner page).
