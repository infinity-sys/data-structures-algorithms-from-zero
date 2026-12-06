# Delta Courier: which parcels weigh 10 to 12 kg?
import csv
from bisect import bisect_left, bisect_right

rows = list(csv.DictReader(open("../../data/packages.csv")))
w = sorted(float(r["weight_kg"]) for r in rows)    # sort once

lo = bisect_left(w, 10.0)     # first index with weight >= 10
hi = bisect_right(w, 12.0)    # first index with weight > 12
print("sorted weights:", len(w), "| lightest", w[0], "| heaviest", w[-1])
print("10-12 kg: indexes", lo, "to", hi - 1, "->", hi - lo, "parcels")
check = sum(1 for x in w if 10.0 <= x <= 12.0)   # linear check
print("linear check:", check)
