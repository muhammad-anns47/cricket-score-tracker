# PROJECT REPORT

## Cricket Score Tracker using Data Structures

**Course:** Data Structures (CS-511)
**Student Name:** Muhammad Anns
**Roll Number:** BS AI-M-A 25-47
**Program:** BS Artificial Intelligence — 3rd Semester
**Department:** Computer Science
**University:** University of Layyah (Main Campus)
**Submitted to:** Sir Muhammad Arshad

---

## 1. Introduction
Cricket scoring looks simple, but behind every scorecard there is a lot of
organised data: the batting order, each player's runs and balls, wickets,
overs and run rate. This project, the **Cricket Score Tracker**, is a Python
console application that records a cricket innings ball by ball and manages
all of this information using core data structures — a queue, a stack, a
linked list and sorting.

## 2. Problem Statement
In local and university matches, scoring is usually done on paper. Paper
scorecards are slow, error-prone, and a single wrong entry is difficult to
correct. Calculating the run rate, strike rates and top scorers by hand also
takes time. This project solves these problems by computerising the scorecard
and updating every statistic automatically after each ball.

## 3. Objectives
- Record each ball of an innings (runs and wickets).
- Maintain the batting order automatically.
- Allow correction of a wrong entry through an **Undo** feature.
- Display a complete scorecard with strike rates.
- Show top scorers and support target-chase calculations.

## 4. Data Structures Used

### 4.1 Queue — Batting Order
The batting order works on the **First In First Out (FIFO)** principle: the
player who is first in the order bats next. This is exactly how a queue works,
so the waiting batsmen are stored in a linked-list-based queue with `front`
and `rear` references. When a wicket falls, the next batsman is removed
(dequeued) from the front in O(1) time.

### 4.2 Stack — Ball History and Undo
Every ball is pushed onto a stack. A stack works on the **Last In First Out
(LIFO)** principle, which is perfect for undo: the most recent ball is always
the first one removed. Each stack node stores the runs, whether a wicket fell,
and who the striker and non-striker were, so undoing restores the exact
previous state — even bringing an out batsman back and returning the new
batsman to the batting queue.

### 4.3 Linked List — Scorecard
Each player is a node in a singly linked list containing name, runs, balls,
fours, sixes and status, plus a reference to the next player. A linked list is
used because the number of players can grow dynamically (extra players can be
added during the match) without fixing a size in advance.

### 4.4 Bubble Sort — Top Scorers
To rank batsmen by runs, player references are copied into an array and sorted
in descending order using bubble sort, without disturbing the original
scorecard order.

## 5. Features
1. Ball-by-ball recording (0–6 runs, wicket detection).
2. Automatic strike rotation on odd runs and after each over.
3. Automatic next batsman from the queue after a wicket.
4. Undo last ball, including undoing a wicket.
5. Full scorecard: runs, balls, 4s, 6s, strike rate, status.
6. Top scorers list.
7. Batting order display.
8. Target chase mode with required run rate.
9. Adding extra players during the innings.

## 6. Complexity Analysis
| Operation | Time Complexity | Reason |
|---|---|---|
| Record a ball | O(1) | Direct reference updates |
| Undo last ball | O(1) | Stack pop |
| Next batsman | O(1) | Queue dequeue from front |
| Add player | O(n) | Traversal to end of linked list |
| Display scorecard | O(n) | Traversal of all nodes |
| Top scorers | O(n²) | Bubble sort |

## 7. Sample Output
```
Score: 11/1  (0.4 overs)  Run Rate: 16.50
Striker: Bedingham 0 (0)
Non-striker: Markram 5 (2)

===== SCORECARD =====
Player            Runs    Balls   4s    6s    S/R       Status
------------------------------------------------------------
Markram           5       2       1     0     250.0     Not out
Ackerman          6       2       0     1     300.0     Out
Bedingham         0       0       0     0     0.0       Not out
```

## 8. Conclusion
This project shows that data structures are not only theory — they map
directly onto real-life systems. A queue naturally models a batting order, a
stack naturally models undo history, and a linked list naturally models a
scorecard. The Cricket Score Tracker is a working, original application that
makes cricket scoring faster, more accurate and easier to correct.

## 9. Future Work
- Wide and no-ball handling.
- Bowling figures and fall-of-wickets.
- Saving match data to a file.
- A graphical interface.
