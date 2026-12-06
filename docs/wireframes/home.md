# Wireframe — Title screen (`/{lang}/index.html`) · low fidelity

Implements FR-02, FR-10, FR-11, FR-13. Real result: `docs/evidence/first-version.png`.

## Desktop (1280 px)

```
+--------------------------------------------------------------------------------+
| [avatar] Bakhyt Assan                                        [ҚАЗ] [РУС] [ENG] |  HUD bar
| +----------+ +----------+ +-----------+ +-------------+ +---------+ +---------+ |
| | Start    | | Levels   | | Inventory | | Achievements| |Quest log| |Save pt. | |  stage select (ol, 6)
| | Home     | | Education| | Subj.&proj| | Hobbies&act.| | Plans   | | Contact | |
| +----------+ +----------+ +-----------+ +-------------+ +---------+ +---------+ |
+--------------------------------------------------------------------------------+
|  . *        .          .      *        .           .       *        .          |  night sky
|                        +------+          +----+                                 |
|                        |AVATAR|          |CV~~|  <- floating resume (button-like  |
|                        | x8   |          +----+     link, opens dialog)         |
|                        +------+          Resume                                 |
|                     B A K H Y T   A S S A N        (h1, Press Start 2P)        |
|                   Information Systems, KBTU, 3rd year   (Tiny5, mint)          |
|          I test, design and build software ... (IBM Plex Mono, <= 68ch)        |
|                            [ > Press start ]   (-> education.html)             |
|                                                                                |
|  +--------------------------------------------------------------------------+  |
|  | Timeline (h2)  < 2017 · 2019 · 2024 · 2026 … >                           |  |  scrollable without JS
|  | Five bugs got into this screen ...                                        |  |
|  | +----------------------------------------------------------------------+ |  |
|  | |   (bug)        (bug)      (bug)        (bug)        (bug)            | |  |  buttons
|  | +----------------------------------------------------------------------+ |  |
|  | Bugs caught: 0 of 5            (aria-live)                               |  |
|  +--------------------------------------------------------------------------+  |
|  /\/\__/\/\/\___/\/\  pixel steppe horizon  /\/\___/\/\__/\/\                  |
|  (c) 2026 Bakhyt Assan · Built with Claude Code ... · Privacy                  |  footer
+--------------------------------------------------------------------------------+
                                            +-------------------------------+
                                            | [trophy] Achievement unlocked:|  toast, bottom right
                                            |          Timeline             |
                                            +-------------------------------+
```

## Mobile (360 px)

```
+------------------------------------+
| [av] Bakhyt Assan  [ҚАЗ][РУС][ENG] |
| +--------+ +--------+ +---------+  |
| | Start  | | Levels | |Inventory|  |  3 x 2 grid
| +--------+ +--------+ +---------+  |
| |Achiev. | |Quests  | |Save pt. |  |
| +--------+ +--------+ +---------+  |
+------------------------------------+
|        +-----+      +---+          |
|        |AVTR |      |CV |          |  avatar x6, resume x4
|        +-----+      +---+ Resume   |
|        BAKHYT ASSAN                |
|   Information Systems, KBTU, 3rd   |
|   I test, design and build ...     |
|        [ > Press start ]           |  <- all above 740 px (AC-01)
|------------------------------------|
| Timeline                           |
| [ bugs field ]                     |
| Bugs caught: 0 of 5                |
| footer                             |
+------------------------------------+
```
