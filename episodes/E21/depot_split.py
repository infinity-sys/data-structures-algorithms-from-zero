# Delta Courier: van (<= 10 kg) or truck? One partition pass.
import csv
from quicksort import quicksort

rows = list(csv.DictReader(open("../../data/packages.csv")))
w = [float(r["weight_kg"]) for r in rows]
a = list(w)
LIMIT = 10.0                   # the "pivot" is a value, not an item
i, comps, swaps = -1, 0, 0
for j in range(len(a)):        # one partition pass
    comps += 1
    if a[j] <= LIMIT:
        i += 1
        if i != j:
            a[i], a[j] = a[j], a[i]
            swaps += 1
van, truck = a[:i + 1], a[i + 1:]
print(f"van {len(van)} parcels <= 10 kg, truck {len(truck)} heavier")
print(f"one pass: {comps} comparisons, {swaps} swaps")
print("check:", max(van) <= LIMIT < min(truck))
st = {"comps": 0, "swaps": 0}
b = list(w)
quicksort(b, 0, len(b) - 1, st)
print(f"full quicksort instead: {st['comps']:,} comparisons")
