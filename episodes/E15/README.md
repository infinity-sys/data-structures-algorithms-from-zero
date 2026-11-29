# E15 — Exam Practice I: Complexity and Linear Structures, Solved Step by Step

Video: https://youtu.be/2LGFyy4Ou_M

Episode 15 of [Data Structures and Algorithms: From Zero to Hero](https://github.com/infinity-sys/data-structures-algorithms-from-zero).

## What you check
- `postfix.py` — the E14 answer: `5 1 2 + 4 * + 3 -` evaluates to 14; the stack holds at most 3 items.
- `complexity.py` — questions 1 to 3 on the 600 Delta Courier parcels: every pair once (10 for n = 5, 179700 for n = 600, ratio 4.00 when n doubles: O(n²)); halving 600 down to 1 (9 steps, 10 for 1200: O(log n)); a doubling array after 600 appends (10 resizes, 1023 copies, capacity 1024, work 1623 within 3n = 1800: amortized O(1)).
- `linked_ops.py` — question 4: A B C D E with head and tail; push X, delete C, append Y, delete last gives X A B D E, with 6 hops and 7 changed notes.
- `stack_seq.py` — question 5: pushing 1..5 in order, the pop order 3 2 5 4 1 is possible (max depth 3); 3 1 2 5 4 is impossible (wants 1, top is 2).

## Run
From this folder in the complete repository:
```bash
python3 postfix.py
python3 complexity.py   # needs ../../data/packages.csv from the repo root
python3 linked_ops.py
python3 stack_seq.py
```
Standard library only. Recorded environment: Python 3.13.5, CPython, Linux x86_64. The output shown in the video is in `recorded_output.txt`.

Delta Courier is a fictional parcel company (600 parcels, seed 1997, dataset unchanged).

## Your turn (answer in E16)
Build a first-in, first-out line from two stacks, an inbox and an outbox. Enqueue pushes onto the inbox. Dequeue pops from the outbox; only when the outbox is empty, first move every item from the inbox to the outbox, one pop and push at a time. Trace: enqueue P1, P2, P3, dequeue, enqueue P4, dequeue, dequeue. Which parcels come out, and how many items were moved? By hand first.
