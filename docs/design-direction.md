# Design direction — "Bakhyt's journey" pixel-art game

Status: **locked** (DD-01, approved by the student on 2026-12-06).
Rules in detail: `.claude/skills/pixel-art-ui/SKILL.md`. Every UI change is checked
against this file.

## Concept

The site is a small, original 8-bit game about the student's own path. A visitor
starts on a title screen, picks a language in a start menu and moves through six
screens: **Start → Levels → Inventory → Achievements → Quest log → Save point**,
plus **GAME OVER** for a broken link.

Why it fits Bakhyt: the student is growing into a QA engineer and builds
gamified products (OneStep, Quat Gym "flames"); a game is the natural frame for
both. The QA theme gives the site its own easter egg — a bug hunt — which a
generic game template would not have. The night sky over a pixel steppe horizon
nods to Karaganda Region without using any real landmark, logo or photo.

The memorable thing is the **title screen** (avatar, floating resume, blinking
start, bug hunt). Everything else stays quiet: one column, panels, readable body
text.

## Tokens (source of truth: `site/assets/css/tokens.css`)

| Token | Value | Job |
|---|---|---|
| `--bg-deep` / `--bg-night` | `#070a1f` / `#0d1030` | night sky, HUD |
| `--panel` / `--panel-raised` | `#1b1f4a` / `#252a5e` | panels, toasts |
| `--line` / `--outline` | `#3b4290` / `#04061a` | notched pixel borders / hard shadows |
| `--ink` / `--ink-dim` | `#e6e6ff` / `#b4b7e3` | text (≥ 7.7:1 on panels) |
| `--gold` | `#ffd65c` | headings, focus ring, current item, start |
| `--mint` | `#5ce1a0` | cleared levels, active quests, success |
| `--cyan` | `#5ce1e6` | links |
| `--red` | `#ff6b74` | errors, GAME OVER |
| `--px` | `4px` | one UI pixel: borders, shadows, steps |
| Type scale | body 17 px / 1.6; h2 16–20 px; h1 24–40 px; HUD 20 px | |
| Motion | `steps()` only; float 2.4 s; blink 1 s; toast 3 s | |

## Fonts

| Font | Used for | Never for |
|---|---|---|
| Press Start 2P 400 | h1, section h2, start menu, GAME OVER | paragraphs, long item names |
| Tiny5 400 | HUD, nav labels, badges, buttons, course codes (≥ 17 px) | paragraphs |
| IBM Plex Sans 400/700 | all body text, item names (h3), form fields (iteration 5: replaced IBM Plex Mono, easier to read in long paragraphs; Kazakh 18/18 letters checked) | — |

All three verified for ә ғ қ ң ө ұ ү һ і (`docs/inspiration/font-check-kazakh.png`).

## 5 always

1. Hard pixel edges: notched borders, offset shadows, `image-rendering: pixelated`,
   sprites scaled by whole multiples (×2 … ×8).
2. Status is written as text (Cleared / In progress / Locked), colour only supports it.
3. Motion uses `steps()`, changes only `transform`/`opacity`, stops with reduced motion.
4. Every sprite is an original ASCII grid in `site/assets/sprites/src/`.
5. Content first: every game screen is a real page with real headings that reads
   fine without JavaScript.

## 5 never

1. No copied characters, logos, layouts or text from references (`docs/inspiration/`).
2. No fake game stats: no HP bars, skill percentages, XP numbers or scores.
3. No pixel font for paragraphs or long names (unreadable, overflows at 360 px).
4. No rounded corners, blur shadows, gradients as decoration, glassmorphism.
5. Nothing flashes more than once per second; no autoplay sound.

## DD-01 · Visual concept

| | |
|---|---|
| **Context** | TSIS #01 fails sites that look like templates or like another student's site. The site must present an IS student aiming at QA, in three languages, on a free static host. |
| **Options** | (a) Terminal / CLI session; (b) record book (зачётка) with stamps; (c) mountain route through Alatau; (d) QA test report; (e) **pixel-art retro game**. |
| **Decision** | (e) Pixel-art retro game, with a QA bug-hunt easter egg. |
| **Trade-offs** | + memorable, matches gamified projects and the QA goal, gives natural signature features (start menu, achievements, save point). − pixel fonts are hard to read and wide (mitigated: body in IBM Plex Mono, pixel font only for short headings); − game motion can hurt accessibility (mitigated: reduced motion, keyboard play, no flashing); − risk of looking like existing pixel landing pages (mitigated: original sprites and layout, references documented as mood only). (a) and (d) were closest to QA but are common among CS students; (b) would invite showing grades, which are forbidden; (c) fits Almaty more than the student's Karaganda roots. |

## Iteration 3 changes (2026-12-06, student decision)

- The bug hunt is replaced by a **timeline**: a dotted level line with gem markers
  (FR-13). It keeps the "game map" idea and shows real dates instead of a mini-game.
- **Light / dark theme** (FR-15): the night sky stays the default; the day palette
  re-defines the same tokens (`:root[data-theme="light"]` in `tokens.css`), so no
  component needs its own colours. Gold becomes dark amber in the day palette for contrast.
- **Photo**: the student's real photo, not pixelated, inside a frame with stepped
  pixel corners, a gold border and faint scanlines. The photo keeps its quality; the
  frame carries the 8-bit style.
- **Tech sky**: faint monochrome icons of the student's real stack (Python, Django,
  FastAPI, React, Streamlit, pandas, NumPy, SQLite, HTML5, Jinja, Git, GitHub) behind
  every page. Big-tech company logos were rejected: they would suggest a sponsorship or
  employment that does not exist.

## Iteration 4 changes (2026-12-06, student decision)

- **Everything pixel**: the KBTU logo and the tech icons are redrawn on pixel grids
  (`site/assets/icons/src/*.txt` → `sprite2svg.py`; tech icons went back to vectors in
  iteration 6); new original sprites `books`
  (three genres) and `tv` (anime, no characters from any show).
- **Living background** (FR-16): icons and resume bob every 2 s in hard steps, out of
  phase. The pause/play button added for WCAG 2.2.2 was removed in iteration 5 at the
  student's request (known limitation; "reduce motion" still stops everything).
- **Transitions**: stepped fade between pages (cross-document View Transitions, HUD and
  sky stay still); the theme grows from the switch as a stepped circle.

## Iteration 5 changes (2026-12-06, after a UX review the student pasted)

- Body text in **IBM Plex Sans** (proportional); pixel fonts stay on headings and labels.
- **Light theme** keeps the dark theme's yellow fills (`--gold-bg`, `--on-gold`), indigo
  headings, soft shadows — it now looks like the same site in daylight.
- **Background icons** fainter: opacity 8 % (5 % on phones). They were moved to the side
  margins, then put back scattered over the whole screen at the student's request.
- **Phones**: the six screens are one sideways-scrolling row; every tap target ≥ 44 px;
  the timeline turns vertical. Navigation tiles have equal height on desktop.
- **Cards**: fixed 64 px icon column; quest log as wide as other pages; project stack as tags.
- **Hero**: a second, explicit button "My projects"; form button says "Open in email app".
- Not done, needs the student's real data: per-project GitHub / demo links and screenshots,
  a downloadable resume PDF, certificate dates and verification links.

## Iteration 6 changes (2026-12-06, student: "the pixels hurt the eyes")

- **Softer pixels**: `sprite2svg.py` runs Scale2x twice (`--smooth 2`), so diagonal edges of
  every sprite are rounded while the shapes stay hand-drawn; the `<img>` size is unchanged.
  The Level 03 flag is now a gold pennant with a star (the old checkerboard turned muddy).
  The KBTU logo is redrawn on a finer 40×30 grid.
- **Background**: the star sky is no longer square pixels — `tools/starfield.py` draws soft
  round stars of different sizes with a few glows (512 px tile, original). The tech icons
  are the original Simple Icons vectors again, faint and moving.
- **Menu drawer** (FR-17): the HUD keeps only the avatar + name and one MENU button. The
  "pause menu" slides in from the right in 6 steps and holds the six screens (big tiles),
  the language switcher and the theme switch. Without JS the header shows them as before.
