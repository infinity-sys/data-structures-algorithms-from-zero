# E20 — Merge Sort: Divide and Conquer in Action

Video: https://youtu.be/eZd_Rdu67RA

Episode 20 of [Data Structures and Algorithms: From Zero to Hero](https://github.com/infinity-sys/data-structures-algorithms-from-zero).

## What you build
- `insertion_answer.py` — the E19 answer: insertion sort on the prices 59, 95, 60, 98, 63, one line per pass. 7 comparisons, 3 shifts and 3 inversions; the sorted list again takes 4 comparisons and 0 shifts.
- `merge_sort.py` — merge sort (split in halves, sort each half, merge) with a comparison counter. The 8 price tags 49, 91, 58, 119, 103, 47, 172, 78: one line per merge (1, 1, 3, 1, 1, 3 and 7 comparisons), 17 comparisons in total. Ties take the left item, so equal items keep their order.
- `count_merge.py` — merge sort on the 600 Delta Courier prices: 4,793 comparisons in file order, 2,660 sorted, 3,157 reversed, all below n log2 n = 5,537 (log2 600 = 9.23, so 10 levels). Insertion sort on the same prices: 87,879; selection sort: 179,700.
- `timing_merge.py` — insertion sort and merge sort timed as n doubles (1,000 to 8,000, best of 3): about 4 times per doubling for insertion sort, a little more than 2 times for merge sort, O(n log n). Your timings will differ.
- `depot_merge.py` — Delta Courier: the Cairo (49) and Alexandria (52) depots, each sorted by weight, merged into one truck list of 101 parcels with a single merge: 100 comparisons (a full merge sort: 374), checked with `sorted()`.

## Run
From this folder in the complete repository:
```bash
python3 insertion_answer.py
python3 merge_sort.py
python3 count_merge.py        # needs ../../data/packages.csv; imports merge_sort.py
python3 timing_merge.py       # a few seconds
python3 depot_merge.py        # needs ../../data/packages.csv; imports merge_sort.py
```
Standard library only. Recorded environment: Python 3.13.5, CPython, Linux x86_64. The output shown in the video is in `recorded_output.txt` (timings differ on every machine).

Delta Courier is a fictional parcel company (600 parcels, seed 1997, dataset unchanged).

## Your turn (answer in E21)
Take eight Delta Courier prices: 59, 95, 60, 98, 63, 109, 45 and 78. Sort them with merge sort, by hand. Draw every split, down to single items. Then draw every merge, back up, and write the number of comparisons for each merge. What is the total? And how many levels of splitting did you need? By hand first, then check it with merge_sort.py.
