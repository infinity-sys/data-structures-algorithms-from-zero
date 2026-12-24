# E19 — Insertion Sort, and Why Simple Sorts Are O of n Squared

Video: https://youtu.be/IOqGspR2LdQ

Episode 19 of [Data Structures and Algorithms: From Zero to Hero](https://github.com/infinity-sys/data-structures-algorithms-from-zero).

## What you build
- `sort_answer.py` — the E18 answer: bubble sort and selection sort on the prices 107, 89, 68, 69, 64, one row per pass. Both make 10 comparisons; bubble sort makes 9 swaps, selection sort 3.
- `insertion_sort.py` — insertion sort with comparison and shift counters. The 6 price tags 49, 91, 58, 119, 103, 47 take 5 passes, 11 comparisons and 7 shifts; the sorted list again takes 5 comparisons and 0 shifts (best case, n - 1 comparisons).
- `count_all.py` — all three sorts on the 600 Delta Courier prices: 179,700 pairs, 87,285 inversions (pairs out of order), and bubble swaps = insertion shifts = 87,285. Insertion sort on sorted prices: 599 comparisons; on 600..1: 179,700 comparisons and 179,700 shifts (worst case).
- `inversions_random.py` — random lists (seed 1997) have about n(n-1)/4 inversions: for n = 800, 158,980 on average against 159,800.
- `timing_all.py` — the three sorts timed as n doubles (500 to 4,000, best of 3): about 4 times per doubling, O(n²); on nearly sorted data insertion sort takes well under a millisecond. Your timings will differ.
- `late_parcels.py` — Delta Courier: 5 late parcels inserted into a shelf of 595 parcels already sorted by weight, with 1,619 comparisons (insertion-sorting all 600 again: 88,842), checked with `sorted()`.

## Run
From this folder in the complete repository:
```bash
python3 sort_answer.py
python3 insertion_sort.py
python3 count_all.py          # needs ../../data/packages.csv; imports sort_answer.py and insertion_sort.py
python3 inversions_random.py  # a few seconds
python3 timing_all.py         # a few seconds
python3 late_parcels.py       # needs ../../data/packages.csv
```
Standard library only. Recorded environment: Python 3.13.5, CPython, Linux x86_64. The output shown in the video is in `recorded_output.txt` (timings differ on every machine).

Delta Courier is a fictional parcel company (600 parcels, seed 1997, dataset unchanged).

## Your turn (answer in E20)
Take five more Delta Courier prices: 59, 95, 60, 98 and 63. Sort them with insertion sort. For each pass, write the key and the whole list, and count the comparisons and the shifts. Then count the inversions in the original list. Does the number match your shifts? And if the five prices had arrived already sorted, how many comparisons would insertion sort make? By hand first, then check it with insertion_sort.py.
