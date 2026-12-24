# Quicksort on the 600 Delta Courier prices: count comparisons.
import csv, math, random
from quicksort import partition, quicksort

def quicksort_random(a, lo, hi, stats):
    if lo >= hi:
        return
    r = random.randint(lo, hi)        # a random pivot
    a[r], a[hi] = a[hi], a[r]
    p = partition(a, lo, hi, stats)
    quicksort_random(a, lo, p - 1, stats)
    quicksort_random(a, p + 1, hi, stats)

rows = list(csv.DictReader(open("../../data/packages.csv")))
p = [int(r["price_egp"]) for r in rows]   # file order
n = len(p)
random.seed(1997)
sets = [("file order", p), ("sorted", sorted(p)),
        ("1..600", list(range(1, n + 1)))]  # distinct, in order
for name, data in sets:
    for kind, f in [("last", quicksort), ("random", quicksort_random)]:
        a, st = list(data), {"comps": 0, "swaps": 0}
        f(a, 0, n - 1, st)
        ok = a == sorted(data)
        c = st["comps"]
        print(f"{name:<10} {kind:<6} pivot {c:>7,}  ok {ok}")
nlog, pairs = n * math.log2(n), n * (n - 1) // 2
print(f"n log2 n = {nlog:,.0f}   n(n-1)/2 = {pairs:,}")
