# Count comparisons and swaps on the 600 Delta Courier prices.
import csv
from bubble_sort import bubble_sort
from selection_sort import selection_sort

rows = list(csv.DictReader(open("../../data/packages.csv")))
prices = [int(r["price_egp"]) for r in rows]  # file order
n = len(prices)
print("n =", n, " n(n-1)/2 =", f"{n * (n - 1) // 2:,}")
for name, data in [("file order", prices), ("sorted", sorted(prices)), ("reversed", sorted(prices, reverse=True))]:
    b, bc, bs = bubble_sort(data)
    s, sc, ss = selection_sort(data)
    assert b == s == sorted(prices)
    print(f"{name:<10}  bubble    {bc:>7,} comp  {bs:>7,} swaps")
    print(f"{'':<10}  selection {sc:>7,} comp  {ss:>7,} swaps")
