# Merge sort on the 600 Delta Courier prices: count comparisons.
import csv, math
from merge_sort import merge_sort

rows = list(csv.DictReader(open("../../data/packages.csv")))
p = [int(r["price_egp"]) for r in rows]  # file order
n = len(p)
for name, data in [("file order", p), ("sorted", sorted(p)),
                   ("reversed", sorted(p, reverse=True))]:
    stats = {"comps": 0}
    out = merge_sort(data, stats)
    ok = out == sorted(p)
    print(f"{name:<11} {stats['comps']:>6,} comparisons  ok {ok}")
lg = math.log2(n)
print(f"levels: log2(600) = {lg:.2f}, so {math.ceil(lg)}")
print(f"n log2 n = {n * math.log2(n):,.0f}")
ic = 0  # insertion sort (E19) on the same prices, for comparison
a = list(p)
for i in range(1, n):
    key, j = a[i], i - 1
    while j >= 0:
        ic += 1
        if a[j] > key:
            a[j + 1] = a[j]; j -= 1
        else:
            break
    a[j + 1] = key
print(f"insertion {ic:,}  selection {n * (n - 1) // 2:,} comparisons")
