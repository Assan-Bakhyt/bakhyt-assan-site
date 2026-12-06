# Bakhyt Assan — personal website (TSIS #01)

An original pixel-art retro game about my path as an Information Systems student
at KBTU, in **Kazakh, Russian and English**. Built for CSCI2208 Software
Engineering (TSIS #01) with Claude Code.

Title screen → Levels (education) → Inventory (subjects and projects) →
Achievements (hobbies, achievements, student council) → Quest log (plans) →
Save point (contact). Broken links end on a GAME OVER page.

- Live site: see `docs/launch.md`
- Requirements: `docs/requirements.md` · Design: `docs/design.md`,
  `docs/design-direction.md` · Tests: `docs/tests.md`, `docs/traceability.md`
- AI use: `docs/ai-log.md` · Agent instructions: `AGENTS.md`

## What is where

| Folder / file | What it holds |
|---|---|
| `site/` | The finished website. **Only this folder is uploaded to hosting.** |
| `site/kk/`, `site/ru/`, `site/en/` | The same six pages in each language (generated — do not edit by hand) |
| `site/index.html`, `site/404.html` | Start menu (language choice) and GAME OVER page (generated) |
| `site/assets/css/` | Styles: fonts → tokens → base → layout → components |
| `site/assets/js/` | One small script per interactive feature; the site works without them |
| `site/assets/sprites/src/` | Pixel-art sources as text grids — draw here |
| `site/assets/sprites/` | SVG sprites generated from the sources |
| `site/assets/fonts/` | Self-hosted fonts and their licences |
| `content/` | **All text of the site**, one JSON file per language — edit here |
| `tools/` | `build.py` (makes the HTML pages), `sprite2svg.py` (makes sprites), `font-check.html` |
| `tests/` | Automated browser tests (Playwright) |
| `docs/` | Requirements, design, diagrams, tests, evidence, AI log, review |
| `.claude/skills/` | Instructions (skills) used by Claude Code in this project |
| `LICENSES.md` | Licences of reused fonts and icons |

## Run locally

Requirements: Python 3.10+.

```bash
python3 tools/build.py                                         # rebuild pages after editing content/*.json
python3 tools/sprite2svg.py site/assets/sprites/src site/assets/sprites   # after editing sprites
python3 tools/photo_prep.py <photo> site/assets/img/photo.jpg              # new photo (needs Pillow)
python3 tools/sprite2svg.py site/assets/icons/src site/assets/icons   # KBTU logo (pixel)
python3 tools/starfield.py site/assets/img                     # background star tiles
python3 -m http.server 8000 --directory site                   # open http://localhost:8000
```

## Check

```bash
python3 .claude/skills/trilingual-i18n/scripts/check_i18n.py site                          # 3 languages complete
python3 .claude/skills/privacy-guard/scripts/privacy_scan.py . --allow-email asanbahit@gmail.com
npx -y html-validate "site/**/*.html"
# browser tests (pip install playwright && playwright install; axe-core via `npm i axe-core` in a temp folder)
python tests/run_tests.py --axe <temp>/node_modules/axe-core/axe.min.js
python tests/run_tests.py --base https://<live-url>            # same tests on the deployed site
```

## Submission package

```bash
python3 tools/export_transcript.py <Claude Code session .jsonl> docs/ai-transcripts/session-2026-12-06.md
python3 tools/render_diagrams.py <temp>/node_modules/mermaid/dist/mermaid.min.js   # docs/diagrams/*.mmd -> *.svg
python3 tools/make_submission.py --url https://<live-url>    # -> release/submission/ (01_Report.pdf, 02_Source.txt,
                                                             #    03_AI_Evidence.pdf, 04_Demo.txt, email.txt)
```

`make_submission.py` builds the PDFs from the Markdown in `docs/` and lists what only the
student can provide (reflection in `docs/reflection.md`, user test, AI-log evaluations, URL).

## Deploy (InfinityFree, free)

1. Create a free InfinityFree account and a free subdomain (nothing is bought).
2. Client area → the site → **File Manager** → open `htdocs`, delete the default file.
3. Upload the **contents** of `site/` (including `.htaccess`) into `htdocs`
   (File Manager "Upload" / zip + "Extract", or FTP with FileZilla).
4. Client area → **SSL Certificates** → issue the free certificate; wait until it
   is active, then open `https://<subdomain>/`.
5. Verify on the live URL (all languages, form, 404, phone) and record it in
   `docs/launch.md`; tag the release: `git tag -a v1.0 -m "TSIS #01 release" && git push --tags`.

**Updating the live site:** run `python3 tools/build.py` (it stamps every CSS/JS/image
link with `?v=<hash>`, DEF-08), make a new zip of the contents of `site/`, delete
everything in `htdocs` (old files would stay there otherwise), upload and extract the
new zip. Visitors then get the new CSS at once, without clearing their cache.

If the HTTPS redirect in `.htaccess` loops before the certificate is active,
comment out the three `Rewrite` lines, finish SSL, then enable them again.

## Licence

Code and content © 2026 Bakhyt Assan. Fonts: SIL Open Font License 1.1 (see `LICENSES.md`).
