# Three simple sorts on the 600 Delta Courier prices.
import csv
from sort_answer import bubble, selection
from insertion_sort import insertion_sort

rows = list(csv.DictReader(open("../../data/packages.csv")))
p = [int(r["price_egp"]) for r in rows]  # file order
n = len(p)
inv = sum(1 for i in range(n) for j in range(i + 1, n) if p[i] > p[j])
print(f"n = {n}  pairs n(n-1)/2 = {n * (n - 1) // 2:,}")
print(f"pairs out of order (inversions): {inv:,}")
_, bc, bs = bubble(p)
_, sc, ss = selection(p)
_, ic, ish = insertion_sort(p)
print(f"bubble     {bc:>8,} comp  {bs:>7,} swaps")
print(f"selection  {sc:>8,} comp  {ss:>7,} swaps")
print(f"insertion  {ic:>8,} comp  {ish:>7,} shifts")
_, c, s = insertion_sort(sorted(p))
print(f"insertion, sorted    {c:>7,} comp  {s:>7,} shifts")
_, c, s = insertion_sort(list(range(n, 0, -1)))  # 600..1, all distinct
print(f"insertion, 600..1    {c:>7,} comp  {s:>7,} shifts")
