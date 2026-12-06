# Wireframe — Inner page: Inventory (`/{lang}/portfolio.html`) · low fidelity

Implements FR-04, FR-05. The same skeleton (HUD, one `<h1>`, lead, sections with
`<h2>`, footer) is used by Levels, Achievements, Quest log and Save point.

## Desktop (1280 px)

```
+--------------------------------------------------------------------------------+
| HUD: name · language switcher · stage select (Inventory = current, gold)       |
+--------------------------------------------------------------------------------+
| INVENTORY (h1)                                                                 |
| Subjects I have completed at KBTU and projects I have built. No grades.        |
|                                                                                |
| COMPLETED SUBJECTS (h2)                                                        |
| +--------------+ +--------------+ +--------------+ +--------------+            |
| | [book]       | | [book]       | | [book]       | | [book]       |  auto-fill |
| | CSCI1103     | | CSCI1204     | | CSCI2105     | | CSCI2104     |  grid,     |
| | Programming  | | Programming  | | Algorithms & | | Databases    |  min 230px |
| | Principles I | | Principles II| | Data Struct. | |              |            |
| | Area: Prog.  | | Area: Prog.  | | Area: Algo.  | | Area: Data   |            |
| | Done: F 2024 | | Done: S 2025 | | Done: F 2025 | | Done: F 2025 |            |
| +--------------+ +--------------+ +--------------+ +--------------+            |
| ... 4 more                                                                     |
|                                                                                |
| EQUIPPED NOW: FALL 2026 (h2)   [star] CSCI3237 ML · [star] CSCI2208 SE         |
|                                                                                |
| PROJECTS (h2)                                                                  |
| +-------------------------------------+ +-------------------------------------+|
| | ReqCheck                   [laptop] | | OneStep                    [laptop] ||  2 columns,
| | Team project                        | | Solo project                        ||  min 420px
| | AI agents that check requirements.. | | Education platform for UNT ...      ||
| | My role  AI-agent architecture, QA  | | My role  Founder and developer      ||
| | Stack    Python, Jinja, HTML        | | Stack    Python (FastAPI), React    ||
| | Status   Hackathon project, Nov 2026| | Status   In development             ||
| +-------------------------------------+ +-------------------------------------+|
| ... Quat Gym, Gradecast, Pension Fund Evaluator, Smart Campus                  |
|                                                                                |
| +----------------------------------------------------------------------------+ |
| | [floppy]  ALL MY PROJECTS ARE ON GITHUB (h2)                               | |
| |           Code, history and README files ...  [ Open github.com/Assan-... ]| |
| +----------------------------------------------------------------------------+ |
| footer with steppe horizon                                                     |
+--------------------------------------------------------------------------------+
```

## Mobile (360 px)

```
+------------------------------------+
| HUD (3 x 2 stage grid)             |
+------------------------------------+
| INVENTORY                          |
| lead text                          |
| COMPLETED SUBJECTS                 |
| +--------------------------------+ |
| | [book] CSCI1103                | |  one column
| | Programming Principles I       | |
| | Area: Programming              | |
| | Completed: Fall 2024           | |
| +--------------------------------+ |
| ...                                |
| PROJECTS                           |
| +--------------------------------+ |
| | ReqCheck              [laptop] | |
| | Team project                   | |
| | description ...                | |
| | My role / Stack / Status       | |
| +--------------------------------+ |
| GitHub card (stacked)              |
| footer                             |
+------------------------------------+
```
