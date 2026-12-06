---
name: site-concept
description: Choose and lock ONE distinctive visual concept for the TSIS personal website before any UI code is written. Use at project start, before generating the first version, and whenever the site starts to look generic, templated or "AI-made".
---

# Site concept: make the site unmistakably this student's

> **Status for this project (2026-12-06): concept LOCKED — original pixel-art /
> 8-bit retro game UI.** Full rules live in the `pixel-art-ui` skill
> (`.claude/skills/pixel-art-ui/SKILL.md`).
> Alternatives considered and rejected: Terminal / CLI, record book (зачётка),
> mountain route through Alatau, QA test report.
> Steps 1–2 below are done. **Only step 3 is still needed:** write
> `docs/design-direction.md`, copy the tokens into `site/assets/css/tokens.css`,
> and record DD-01 "Visual concept" with the alternatives above.

The TSIS fails BOTH authors of identical or very similar sites. A generic
"hero + three cards + footer" layout is the biggest risk. This skill forces one
strong, coherent idea that runs through every page.

Use together with the `frontend-design` skill: this skill decides the *idea*,
`frontend-design` decides the *craft*.

## Process

1. Read `docs/requirements.md` and `content/` (or ask the student for the
   facts: KBTU major, previous school, interests, achievements, plans).
2. Propose **3 concepts** to the student (one short block each):
   metaphor · page layout idea · palette · font pair · one signature
   interaction · main risk. Pick from the catalogue below or invent a better
   one that grows out of the student's real interests. Ask ONE question:
   "Which one?" Do not write UI code until the student answers.
3. Write `docs/design-direction.md`:
   - concept name and one-paragraph rationale tied to the student
   - design tokens as CSS custom properties (colors, type scale, spacing,
     radius, shadow, motion durations) → copy them into `assets/css/tokens.css`
   - font pair (see Fonts) and where each is used
   - 5 "always" rules and 5 "never" rules for this concept
   - the design decision record DD-01 "Visual concept" with alternatives
     considered and the trade-off (this is reused in the TSIS report, Task 3)
4. Every later UI change must be checked against `docs/design-direction.md`.

## Concept catalogue (starting points, not templates)

- **Terminal / CLI** — the site is a shell session: `whoami`, `education`,
  `projects --all`, `plans`. Real HTML sections underneath (works without JS,
  readable by screen readers); typed-command animation is decoration only.
- **Сынақ кітапшасы / Зачётка** — the site is the student's record book:
  paper texture, stamps, margin notes, "semester" chapters. NO grades shown
  (grades are forbidden by the TSIS) — stamps mark completed subjects instead.
- **Route through Alatau** — life as a mountain route: School → KBTU → Future
  as stations on an elevation profile; layered SVG ridges with gentle parallax.
- **Ою-өрнек system** — an original, code-generated ornament language
  (SVG, seeded) used for dividers, section markers and the language switcher;
  palette inspired by felt-craft colours. Must be the student's own geometry,
  not a copied pattern.
- **Transit map** — sections as stations on a line diagram; the current page
  is the highlighted station. Do NOT imitate any real metro brand.
- **Exhibition** — each achievement/project is an exhibit with a museum label
  (title, year, material = tech stack, short story).

## Fonts

- Must render Kazakh letters ә ғ қ ң ө ұ ү һ і and Russian Cyrillic.
  Choose fonts whose subsets include `cyrillic-ext`, then verify by rendering
  the test string `Әә Ғғ Ққ Ңң Өө Ұұ Үү Һһ Іі — Привет — Hello`.
- Prefer self-hosted `.woff2` files in `assets/fonts/` (no runtime dependency
  on external CDNs) and record each font's licence (usually OFL) in
  `LICENSES.md`.
- Maximum two families (+ optional mono for code-like details).

## Never

- Purple/blue "AI gradient" heroes, glassmorphism by default, emoji used as icons.
- Lorem ipsum, stock "developer at laptop" photos, fake testimonials, fake stats.
- KBTU logo or any third-party logo/image without a licence recorded in `LICENSES.md`.
- Copying the layout of the reference sites (Karpathy, Fridman, Eric) —
  study their *principles* (clarity, restraint, direct links) only.
- More than one competing metaphor.

## Done when

`docs/design-direction.md` exists, tokens are in `assets/css/tokens.css`,
DD-01 is written, and the student approved the concept.
