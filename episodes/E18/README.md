# E18 — Bubble Sort and Selection Sort, by Hand and in Code

Video: https://youtu.be/RF9vLNTtvu4

Episode 18 of [Data Structures and Algorithms: From Zero to Hero](https://github.com/infinity-sys/data-structures-algorithms-from-zero).

## What you build
- `binary_trace_answer.py` — the E17 answer: binary search on 12 sorted price tags. 99 is found at index 9 after 4 looks (mids 5, 8, 10, 9); 100 is not found after 4 looks (lo 10 passes hi 9); 1,000 sorted items need at most 10 looks.
- `bubble_sort.py` — bubble sort with comparison and swap counters and an early stop. The 6 price tags 49, 91, 58, 119, 103, 47 take 5 passes, 15 comparisons and 7 swaps; the sorted list again takes 1 pass, 5 comparisons, 0 swaps.
- `selection_sort.py` — selection sort with counters: the same tags take 15 comparisons and 3 swaps; the sorted list again still takes 15 comparisons.
- `count_ops.py` — both sorts on the 600 Delta Courier prices in file order, sorted and reversed (n(n-1)/2 = 179,700).
- `sort_timing.py` — both sorts and `sorted()` timed as n doubles (500 to 4,000, best of 3): bubble sort grows about 4 times per doubling, O(n²). Your timings will differ.
- `heaviest_five.py` — Delta Courier: 5 passes of selection sort find the 5 heaviest parcels with 2,985 comparisons (a full sort: 179,700), checked with `sorted()`.

## Run
From this folder in the complete repository:
```bash
python3 binary_trace_answer.py
python3 bubble_sort.py
python3 selection_sort.py
python3 count_ops.py        # needs ../../data/packages.csv; imports bubble_sort.py and selection_sort.py
python3 sort_timing.py      # a few seconds
python3 heaviest_five.py    # needs ../../data/packages.csv
```
Standard library only. Recorded environment: Python 3.13.5, CPython, Linux x86_64. The output shown in the video is in `recorded_output.txt` (timings differ on every machine).

Delta Courier is a fictional parcel company (600 parcels, seed 1997, dataset unchanged).

## Your turn (answer in E19)
Take the prices of five more Delta Courier parcels: 107, 89, 68, 69 and 64. Sort them twice: first with bubble sort, then with selection sort. For each pass, write the whole list, and count the comparisons and the swaps. Which method made fewer swaps? By hand first, then check it in Python with the two files from this episode.
