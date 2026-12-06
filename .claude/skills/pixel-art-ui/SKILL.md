---
name: pixel-art-ui
description: The locked visual concept of this site — an original 8-bit / pixel-art retro game UI (title screen, levels, achievements, floating resume sprite, bug-hunt easter egg). Use for ANY UI, CSS, sprite, animation or layout work on the site, together with frontend-design. Contains verified Kazakh-capable fonts, palette, sprite pipeline, animation and accessibility rules.
---

# Pixel-art retro game UI (concept locked — DD-01)

The student chose pixel art as the site's signature. The whole site is a small
retro game about the student's journey. It must be ORIGINAL: inspiration images
in `docs/inspiration/` show the mood only — never copy their characters, logos,
layouts or wording (the hooded figure, "STATUS CODE", "$ cat SCHEDULE.txt",
trophy layout, "PRESS START VIRTUAL WORLD").

## Game metaphor (map every required TSIS section to it)

| Page | Game screen | Notes |
|---|---|---|
| index | **Title screen**: pixel avatar of the student, name, one-line intro, blinking `▶ PRESS START`, the floating resume sprite | language select looks like a game start menu |
| education | **World map / Levels**: LEVEL 01 School → LEVEL 02 KBTU (major) → LEVEL 03 Next | pixel path with nodes, revealed on scroll |
| portfolio | **Inventory**: completed subjects and projects as items with a short honest description | NO fake skill percentages or HP bars with invented numbers |
| life | **Achievements & side quests**: hobbies, achievements, extracurricular (studsovet) | "Achievement unlocked" style cards |
| plans | **Next level / Quest log** | goals with status: active / planned |
| contact | **Save point**: contact links + form + privacy statement | form validation messages in game style, in the page language |
| 404 | **GAME OVER — CONTINUE?** | links back to home in all three languages |

## Fonts (already in `site/assets/fonts/`, CSS in `site/assets/css/fonts.css`)

Verified to contain Kazakh letters ә ғ қ ң ө ұ ү һ і (see `docs/inspiration/font-check-kazakh.png`):
- **Press Start 2P** — headings and big labels only. ≥ 16 px, `line-height: 1.6`,
  never for paragraphs (unreadable). Long Kazakh words are wide: allow wrapping,
  test at 360 px.
- **Tiny5** — HUD labels, badges, small UI text, ≥ 16 px.
- **IBM Plex Mono** (400/700) — ALL body text, 16–18 px, `line-height: 1.6`.

DO NOT use VT323, Silkscreen, Jersey 10, Micro 5, Space Mono (no Cyrillic) or
Pixelify Sans / JetBrains Mono (missing Kazakh letters). Fonts are OFL —
list them in `LICENSES.md`.

## Palette (starting tokens; adjust, but keep contrast ≥ 4.5:1 for text)

```css
:root {
  --bg-night: #0d1030;  --bg-deep: #070a1f;  --panel: #1b1f4a;
  --ink: #e6e6ff;       --ink-dim: #a9acd9;
  --gold: #ffd65c;      --pink: #ff78be;     --cyan: #5ce1e6;
  --mint: #5ce1a0;      --red: #e43b44;      --outline: #1b1440;
  --px: 4px;            /* one "pixel" unit for borders, shadows, steps */
}
```

## Pixel rendering rules

- Sprites are **original** ASCII grids in `site/assets/sprites/src/*.txt`,
  converted with `python3 tools/sprite2svg.py site/assets/sprites/src site/assets/sprites`.
  Example sprites exist: `resume.txt`, `bug.txt`. Draw new ones the same way:
  student avatar (generic, no real face needed), books, laptop, trophy, star,
  heart, KBTU-neutral building (no logo), mountain/hill horizon tiles.
- Scale sprites only by whole multiples (×4, ×6, ×8); `image-rendering: pixelated`
  on `<img>`; SVG has `shape-rendering="crispEdges"`.
- Pixel borders: `box-shadow` steps or `border-image`, no rounded corners,
  no blur shadows — use hard offset shadows (`4px 4px 0 var(--outline)`).
- Buttons "press" on `:active` (translate 4px, shadow removed); hover changes
  color, not size.
- Background: night sky with CSS-generated twinkling stars (a few `radial-gradient`
  layers or one tiny canvas paused when the tab is hidden).

## Motion (game feel, but disciplined)

- Use `steps()` timing for game-like motion: e.g. the resume floats with
  `animation: float 2.4s steps(6) infinite alternate` (translateY 0 → -12px).
- Sprite frame animation: sprite sheet + `steps(n)`; only `transform`/`opacity`.
- Blinking `PRESS START`: ≤ 1 blink/s. Nothing flashes more than 3 times per second.
- `@media (prefers-reduced-motion: reduce)`: stop floating, twinkling, blinking
  and scroll reveals; show everything statically.
- Optional 8-bit sounds: OFF by default, explicit toggle, never autoplay.

## Signature features for this concept (implement 3–4)

1. **Floating resume** — the resume sprite floats on the title screen; click /
   Enter opens a pixel dialog with a short CV summary (no phone, no address,
   no grades) and links to sections. Keyboard accessible, `Esc` closes.
2. **Start-menu language select** — `▶ ҚАЗАҚША / РУССКИЙ / ENGLISH` on the
   root `index.html`; arrow keys + Enter, also plain links.
3. **Achievement unlocked toasts** — when a section scrolls into view the first
   time, a small toast appears ("Achievement unlocked: KBTU"); `aria-live="polite"`,
   disabled with reduced motion.
4. **Bug hunt (QA easter egg)** — a few bug sprites wander slowly; catching all
   (click/Enter) shows "QA ACHIEVEMENT: ALL TESTS PASSED". Never covers content,
   can be ignored, works with keyboard.
5. **Pause menu** — `Esc`/`Ctrl+K` opens a pixel "PAUSE" menu with navigation,
   language switch and sound toggle.

Each feature → its own `assets/js/feature-*.js`, an FR and a test (see
signature-features and qa-traceability skills).

## Accessibility guard-rails

Decorative sprites `aria-hidden="true"` / `alt=""`; meaningful ones get real alt
text in the page language. Visible focus ring in pixel style (`outline: 4px solid
var(--gold)`). Real `<h1>`–`<h3>` hierarchy even when styled as game labels.
No information conveyed only by color. Site fully readable with JS off.
