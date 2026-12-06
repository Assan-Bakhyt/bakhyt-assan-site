---
name: signature-features
description: Pick and build 3-4 memorable interactive "signature" features that fit the chosen site concept (command palette, scroll timeline, themed dark mode, Almaty clock, easter egg, generative ornament). Use after site-concept is approved, when the site works but feels plain, or when the user asks for "фишки", wow effects or animations.
---

# Signature features

Goal: 3-4 features a visitor remembers, each one justified by a requirement.
Read `docs/design-direction.md` first; every feature must serve the concept.
For motion craft, also use the `animate` / `review-animations` skills if installed.

## Catalogue (choose 3-4 that fit the concept)

| Feature | Idea | Fits concepts |
|---|---|---|
| Command palette | `Ctrl/Cmd+K` (and a visible button on mobile) opens a searchable list: pages, languages, theme, contacts. Labels in the current language. | Terminal, any |
| Scroll timeline | Education path School → KBTU → plans reveals step by step on scroll (IntersectionObserver). | Route, Transit, Зачётка |
| Themed dark mode | Not just "dark": e.g. "day / night over Alatau", "paper / ink". Respects `prefers-color-scheme`, choice saved in `localStorage` (wrapped in try/catch). | any |
| Almaty clock + status | Live Asia/Almaty time and a playful status ("probably in a lecture", "probably asleep") from a simple schedule table. | any |
| Easter egg | Konami code or a hidden terminal command shows a small surprise (e.g. 3 fun facts). Must never block content. | Terminal, any |
| Generative ornament | Seeded SVG ornament, a little different on each visit; used as dividers or a hero mark. Pure JS + SVG, no p5.js needed. | Ою-өрнек |
| Stamps / labels | Completed subjects appear as stamps that "press" on scroll. | Зачётка, Exhibition |
| Language switch transition | A short, tasteful transition when switching KZ/RU/EN (View Transitions API with plain-link fallback). | any |

## Hard rules

1. **Vanilla JS + CSS only**, no frameworks or heavy libraries. Each feature
   lives in its own file `assets/js/feature-<name>.js` and is loaded with `defer`.
2. **Progressive enhancement**: all content and navigation work with JS
   disabled. Features only decorate.
3. **Accessibility**: keyboard operable, visible focus, `aria-*` where needed,
   `Esc` closes overlays, focus returns to the trigger.
4. **Motion**: honour `prefers-reduced-motion: reduce` (disable or simplify);
   animate only `transform` and `opacity`; durations 150–400 ms for UI.
5. **Three languages**: every visible string of a feature comes from the
   page's language (no hard-coded English inside a Kazakh page).
6. **Traceability**: each feature maps to an FR (e.g. FR-09 "Visitor can
   navigate with a keyboard command palette") and gets at least one test in
   `docs/tests.md`. If a feature has no FR, either add the FR with the student's
   approval or drop the feature.
7. **Performance**: total JS for all features < 30 KB unminified is a good target.
   No layout shift caused by features.

## Done when

Each chosen feature: implemented, works on 360 px mobile and desktop, works in
all three languages, has an FR + test, and is listed in `README.md` under
"Signature features".
