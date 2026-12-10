# Delta Courier: the 5 heaviest parcels, 5 passes only.
import csv

rows = list(csv.DictReader(open("../../data/packages.csv")))
a = [(float(r["weight_kg"]), r["tracking"]) for r in rows]
n = len(a)
comps = 0
for i in range(5):  # 5 passes: the LARGEST each time
    m = i
    for j in range(i + 1, n):
        comps += 1
        if a[j][0] > a[m][0]:
            m = j
    a[i], a[m] = a[m], a[i]
    print(f"pass {i + 1}: {a[i][1]}  {a[i][0]} kg")
print(f"comparisons {comps:,} (a full sort: {n * (n - 1) // 2:,})")
w = [float(r["weight_kg"]) for r in rows]
check = sorted(w, reverse=True)[:5]
print("check with sorted():", check)
