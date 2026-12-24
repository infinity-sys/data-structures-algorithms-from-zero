# E22 — Sorting in Python: sorted, sort, Keys and Stability (Timsort)

Video: https://youtu.be/ZrY2akPz-bE

Episode 22 of [Data Structures and Algorithms: From Zero to Hero](https://github.com/infinity-sys/data-structures-algorithms-from-zero).

## What you build
- `quick_answer.py` — the E21 answer: one partition of the prices 59, 95, 60, 98, 63, 109, 45, 78 with pivot 78 (swaps at j = 2, 4 and 6; the pivot lands at index 4): 7 comparisons, 4 swaps; on the same prices already sorted, a full quicksort with a last-item pivot makes 28 comparisons.
- `sorted_sort.py` — `sorted()` returns a new list and leaves the original alone; `list.sort()` sorts in place and returns `None`; `reverse=True`; `sorted()` accepts any iterable.
- `keys.py` — `key=`: the first 8 Delta Courier parcels sorted by price, by weight (the whole parcel moves with its weight; the key function is called once per parcel), heaviest first, and by the tuple (priority rank, price).
- `stability.py` — a stable sort keeps equal keys in their original order: the 8 parcels by priority, then two stable passes (price, then priority); on all 600 parcels two passes equal one sort by (rank, price), and the 425 standard parcels stay in file order.
- `count_timsort.py` — comparisons made by `sorted()` (Timsort) and by our E20 merge sort on the 600 prices: file order 4,774 vs 4,793, already sorted 599 vs 2,660, reversed 1,046 vs 3,157, 10 random swaps 1,586 vs 3,414.
- `timing_sort.py` — `sorted()` against our merge sort and quicksort (random pivot) as n doubles (1,000 to 8,000, best of 5). Your timings will differ.
- `depot_manifest.py` — Delta Courier loading list in one `sorted()` call: urgent, then express, then standard, heaviest first inside each group (key = (rank, -weight)); checked, and equal to two stable passes.

## Run
From this folder in the complete repository:
```bash
python3 quick_answer.py
python3 sorted_sort.py
python3 keys.py               # needs ../../data/packages.csv
python3 stability.py          # needs ../../data/packages.csv
python3 count_timsort.py      # needs ../../data/packages.csv
python3 timing_sort.py        # a few seconds
python3 depot_manifest.py     # needs ../../data/packages.csv
```
Standard library only. Recorded environment: Python 3.13.5, CPython, Linux x86_64. The output shown in the video is in `recorded_output.txt` (timings differ on every machine).

Delta Courier is a fictional parcel company (600 parcels, seed 1997, dataset unchanged).

## Your turn (answer in E23)
Take eight Delta Courier parcels (price, priority): 59 standard, 95 express, 60 urgent, 98 standard, 63 express, 109 standard, 45 urgent, 78 express. First sort them by price. Then sort that result by priority (urgent, express, standard) with a stable sort. Write the final order. Which single `sorted()` call, with one key, gives the same order? And how many comparisons does `sorted()` make on the eight prices if they are already in order? By hand first, then check it in Python.
