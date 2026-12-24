# Delta Courier: 595 parcels sorted by weight, 5 arrive late.
import csv
from insertion_sort import insertion_sort

rows = list(csv.DictReader(open("../../data/packages.csv")))
w = [(float(r["weight_kg"]), r["tracking"]) for r in rows]
shelf = sorted(w[:595])  # sorted earlier in the day
comps = shifts = 0
for key in w[595:]:  # the late ones, one at a time
    shelf.append(key)
    j = len(shelf) - 2
    while j >= 0:
        comps += 1
        if shelf[j] > key:
            shelf[j + 1] = shelf[j]  # shift right
            shifts += 1
            j -= 1
        else:
            break
    shelf[j + 1] = key
    print(f"{key[1]} {key[0]:>4} kg -> slot {j + 1}")
print(f"5 late: {comps:,} comparisons, {shifts:,} shifts")
_, c, s = insertion_sort(w)
print(f"re-sort all 600: {c:,} comparisons, {s:,} shifts")
print("same order as sorted():", shelf == sorted(w))
