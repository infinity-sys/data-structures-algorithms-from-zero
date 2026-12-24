# E21 — Quicksort: Partitioning by Hand

Video: https://youtu.be/cHoUJhArngA

Episode 21 of [Data Structures and Algorithms: From Zero to Hero](https://github.com/infinity-sys/data-structures-algorithms-from-zero).

## What you build
- `merge_answer.py` — the E20 answer: merge sort on the prices 59, 95, 60, 98, 63, 109, 45, 78, one line per merge (1, 1, 3, 1, 1, 3 and 7 comparisons): 17 comparisons, 3 levels.
- `quicksort.py` — quicksort with the last item as pivot (Lomuto partition), counting comparisons and swaps. The 8 price tags 49, 91, 58, 119, 103, 47, 172, 78: one line per partition (pivots 78, 47, 49, 119, 91), 14 comparisons and 7 swaps.
- `count_quick.py` — quicksort on the 600 Delta Courier prices with a last-item pivot and a random pivot: 5,975 and 6,187 comparisons in file order; on sorted prices the last-item pivot needs 56,750, on 1..600 in order 179,700 = n(n-1)/2 (the worst case), while a random pivot stays near 6,000 (n log2 n = 5,537).
- `timing_quick.py` — quicksort and merge sort timed as n doubles (1,000 to 8,000, best of 3), plus 2,000 sorted values, where the last-item pivot is much slower. Your timings will differ.
- `depot_split.py` — Delta Courier: one partition pass splits the 600 parcels into the van (220 parcels up to 10 kg) and the truck (380 heavier) with 600 comparisons and 219 swaps; a full quicksort would need 5,467 comparisons.

## Run
From this folder in the complete repository:
```bash
python3 merge_answer.py
python3 quicksort.py
python3 count_quick.py        # needs ../../data/packages.csv; imports quicksort.py
python3 timing_quick.py       # a few seconds
python3 depot_split.py        # needs ../../data/packages.csv; imports quicksort.py
```
Standard library only. Recorded environment: Python 3.13.5, CPython, Linux x86_64. The output shown in the video is in `recorded_output.txt` (timings differ on every machine).

Delta Courier is a fictional parcel company (600 parcels, seed 1997, dataset unchanged).

## Your turn (answer in E22)
Take eight Delta Courier prices: 59, 95, 60, 98, 63, 109, 45 and 78. Partition them once, by hand, with the last price, 78, as the pivot. Write the list after every swap, and say where the pivot ends up. Count the comparisons and the swaps. Then: if the same eight prices were already sorted, how many comparisons would the whole quicksort make with a last-item pivot? By hand first, then check it with quicksort.py.
