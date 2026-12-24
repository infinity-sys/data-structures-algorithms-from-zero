# Delta Courier loading list: urgent first, then express, then
# standard; heaviest first inside each group. One sorted() call.
import csv
from collections import Counter
RANK = {"urgent": 0, "express": 1, "standard": 2}
rows = list(csv.DictReader(open("../../data/packages.csv")))
key = lambda r: (RANK[r["priority"]], -float(r["weight_kg"]))
plan = sorted(rows, key=key)
c = Counter(r["priority"] for r in rows)
print(f"urgent {c['urgent']}, express {c['express']}, "
      f"standard {c['standard']}")
for k in [0, 1, 34, 35]:
    r = plan[k]
    print(f"{k + 1:>3} {r['tracking']} {r['priority']:<8}"
          f" {float(r['weight_kg']):>5} kg")
ok = all(key(x) <= key(y) for x, y in zip(plan, plan[1:]))
print("check: groups in order, heaviest first:", ok)
two = sorted(sorted(rows, key=lambda r: -float(r["weight_kg"])),
             key=lambda r: RANK[r["priority"]])
print("same as two stable passes:", two == plan)
