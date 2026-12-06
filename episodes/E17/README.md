# E17 — Searching: Linear Search and Binary Search (Finding Parcels)

Video: https://youtu.be/ZHJYLPdaw_c

Episode 17 of [Data Structures and Algorithms: From Zero to Hero](https://github.com/infinity-sys/data-structures-algorithms-from-zero).

## What you build
- `hot_potato_rounds.py` — the E16 answer: pass the parcel with a deque (`rotate(-3)`, then `popleft()`). Removed P4, P1, P6, P5, P7, P3; P2 is left.
- `hand_trace.py` — the hand traces from the video: 15 price tags, linear search (15 looks for 95 and for the missing 60) and binary search on the sorted list with lo, hi and mid printed on every look (95 found in 4 looks; 60 not found after 4 looks, when lo passes hi).
- `linear_search.py` — linear search with a look counter over the 600 tracking numbers in file order (a missing number costs all 600 looks).
- `binary_search.py` — binary search with a look counter over the sorted tracking numbers (9 looks each for the three targets).
- `search_cost.py` — looks for every one of the 600 parcels (linear 300.5 on average, max 600; binary 8.3, max 10), then 100 missing-number searches timed with `in` versus `bisect_left` (best of 5). Your timings will differ.
- `unsorted_trap.py` — binary search on an unsorted list gives a wrong answer without any error.
- `weight_range.py` — Delta Courier: `bisect_left` and `bisect_right` on the sorted weights count the parcels of 10 to 12 kg (44), checked with a linear count.

## Run
From this folder in the complete repository:
```bash
python3 hot_potato_rounds.py
python3 hand_trace.py
python3 linear_search.py     # needs ../../data/packages.csv from the repo root
python3 binary_search.py
python3 search_cost.py       # imports linear_search.py and binary_search.py from this folder
python3 unsorted_trap.py
python3 weight_range.py
```
Standard library only. Recorded environment: Python 3.13.5, CPython, Linux x86_64. The output shown in the video is in `recorded_output.txt` (timings differ on every machine).

Delta Courier is a fictional parcel company (600 parcels, seed 1997, dataset unchanged).

## Your turn (answer in E18)
Here are twelve sorted price tags: 45, 53, 57, 60, 63, 68, 78, 95, 98, 99, 109, 119. Trace binary search for 99, then for 100. For every look, write lo, hi and mid. How many looks does each search need? For a sorted list of 1,000 items, what is the largest number of looks binary search can need? By hand first, then check it in Python.
