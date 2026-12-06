# Manual user test with another person (TC-27)

**Status: to be done by the student** — the test must be run with a real person;
nothing below is filled in by AI.

## Setup

- Tester: one person other than the student (write only their role, e.g.
  "fellow KBTU student, 2nd year" — no name or contacts without permission).
- Device: their own phone (preferred) or laptop; browser name.
- URL: the deployed site (or local preview if not deployed yet).
- The student only observes and writes notes; no hints unless the tester is stuck
  for 60 s.

## Tasks

| # | Task given to the tester | Success criterion | Linked |
|---|---|---|---|
| 1 | "Open the site and switch it to Kazakh." | Kazakh home page in < 30 s | FR-01, NFR-02 |
| 2 | "Find where Bakhyt studied before KBTU — in Kazakh." | Opens Деңгейлер, reads school No. 12 | FR-03 |
| 3 | "On the projects page, switch to English without going back to the start." | `/en/portfolio.html` in one click | FR-10, AC-04 |
| 4 | "Send Bakhyt a short message." | Finds Save point in < 30 s; form opens their mail app or shows clear errors | FR-08, FR-09 |
| 5 | (optional) "Is there anything hidden to play with?" | Finds the resume, scrolls the timeline or switches the theme | FR-11, FR-13, FR-15 |

## Record

| Field | Notes |
|---|---|
| Date / time | |
| Tester role | |
| Device / browser | |
| Task 1 result, time | |
| Task 2 result, time | |
| Task 3 result, time | |
| Task 4 result, time | |
| Task 5 result | |
| What confused them (quotes) | |
| Problems found → DEF-NN | |
| Fixes made (commit) | |
| Retest result | |
