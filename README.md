# Cricket Score Tracker — Data Structures Project

**Student:** Muhammad Anns (BS AI-M-A 25-47) — BS AI 3rd Semester
**University:** University of Layyah (Main Campus)
**Course:** Data Structures (CS-511)

## Project Overview
A console-based Cricket Score Tracker written in Python that records a cricket
innings ball by ball. It maintains the live score, wickets, overs, run rate,
full scorecard, batting order and top scorers — and it can even **undo the
last ball** if a wrong entry is made.

The sample team is South Africa, so the project can be demonstrated immediately.

## Data Structures Used
| Data Structure | Where it is used | Why |
|---|---|---|
| **Queue** | Batting order | Next batsman comes in first-in-first-out (FIFO) order |
| **Stack** | Ball-by-ball history | Last ball recorded is the first one undone (LIFO) |
| **Linked List** | Scorecard | One node per player; players can be added dynamically |
| **Bubble Sort** | Top scorers | Ranks batsmen by runs scored |

All data structures are implemented from scratch with classes — no built-in
list-based queue or stack shortcuts are used.

## Features
1. Record each ball (runs 0–6, wicket or not)
2. Automatic strike rotation on odd runs and at the end of an over
3. New batsman automatically comes in from the batting queue after a wicket
4. Undo the last ball (including undoing a wicket)
5. Full scorecard with runs, balls, 4s, 6s, strike rate and status
6. Top scorers list
7. Batting order display
8. Target chase mode with required run rate
9. Add extra players to the batting order

## How to Run
```bash
python main.py
```

## Complexity
| Operation | Time Complexity |
|---|---|
| Record a ball | O(1) |
| Undo last ball | O(1) |
| Next batsman (dequeue) | O(1) |
| Display scorecard | O(n) |
| Add player | O(n) |
| Top scorers (bubble sort) | O(n²) |

## Files
- `main.py` — complete source code
- `README.md` — project overview
- `REPORT.md` — project report
