# Licences of reused assets

Every third-party font, icon, image or library used in this repository is listed here.
Everything not listed (HTML, CSS, JS, ASCII sprites in `site/assets/sprites/src/`,
generated SVG sprites in `site/assets/sprites/`) is original work of Bakhyt Assan for
TSIS #01. Third-party logos redrawn as pixel art are kept apart, in `site/assets/icons/`.

## Fonts

All fonts are self-hosted from `site/assets/fonts/` (woff2, subsets latin, latin-ext,
cyrillic, cyrillic-ext only). Obtained from the [Fontsource](https://fontsource.org)
npm packages. The full licence text of each font is stored next to the files.

| Font | Weights used | Package (version) | Copyright | Licence | Licence file |
|---|---|---|---|---|---|
| Press Start 2P | 400 | `@fontsource/press-start-2p` 5.3.1 | © 2012 The Press Start 2P Project Authors (cody@zone38.net), Reserved Font Name "Press Start 2P" | SIL Open Font License 1.1 | `site/assets/fonts/LICENSE-press-start-2p.txt` |
| Tiny5 | 400 | `@fontsource/tiny5` 5.3.1 | © The Tiny5 Project Authors (https://github.com/Gissio/font_tiny5) | SIL Open Font License 1.1 | `site/assets/fonts/LICENSE-tiny5.txt` |
| IBM Plex Mono | 400, 700 | `@fontsource/ibm-plex-mono` 5.3.2 | © 2017 IBM Corp. | SIL Open Font License 1.1 | `site/assets/fonts/LICENSE-ibm-plex-mono.txt` |
| IBM Plex Sans | 400, 700 | `@fontsource/ibm-plex-sans` 5.3.1 | © 2019 IBM Corp. | SIL Open Font License 1.1 | `site/assets/fonts/LICENSE-ibm-plex-sans.txt` |

The OFL allows using, embedding and redistributing the fonts with a website,
provided the licence travels with them and the fonts are not sold on their own.

## Icons

`site/assets/icons/tech-*.svg` — 12 technology icons (Python, Django, FastAPI, React,
Streamlit, pandas, NumPy, SQLite, HTML5, Jinja, Git, GitHub) from
[Simple Icons](https://simpleicons.org) 16.40.0, licence **CC0 1.0**
(`site/assets/icons/LICENSE-simple-icons.md`), redrawn on a 32×32 pixel grid by
`tools/icon2pixel.py` from the vector files in `tools/icon-src/`. The logos are trademarks of their
owners; they are shown only to name technologies the student has used, and do not
suggest any endorsement.

## Images

`site/assets/icons/kbtu.svg` — the logo of Kazakh-British Technical University (KBTU),
supplied by the student on 2026-12-06 and redrawn by hand as pixel art in the
university's navy (`site/assets/icons/src/kbtu.txt`).
It is the university's trademark, used only on the Education page to identify the
university the student attends; no endorsement of this site by KBTU is implied.

`site/assets/img/photo.jpg` is a 384×384 portrait of the student, cropped by
`tools/photo_prep.py` from an image the student supplied on 2026-12-06. The
supplied image was generated with Google Gemini (its file name says so; the
Gemini mark in the corner is outside the crop). The student chose it for the
site and agrees it is public. The original file is not stored in the repository.


`docs/inspiration/` holds reference screenshots used for mood only. They are not
part of the deployed site, and nothing from them (characters, logos, layouts,
text) is copied. See `docs/inspiration/README.md`.
