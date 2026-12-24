# Delta Courier: two depots, each sorted by weight -> one truck list.
import csv
from merge_sort import merge, merge_sort

rows = list(csv.DictReader(open("../../data/packages.csv")))
def depot(city):
    return sorted((float(r["weight_kg"]), r["tracking"])
                  for r in rows if r["origin"] == city)

cairo = depot("Cairo")       # sorted at the Cairo depot
alex = depot("Alexandria")   # sorted at the Alexandria depot
stats = {"comps": 0}
truck = merge(cairo, alex, stats)  # ONE merge, no re-sort
nc, na, nt = len(cairo), len(alex), len(truck)
print(f"Cairo {nc} + Alexandria {na} = {nt} parcels")
print("lightest:", ", ".join(f"{w} kg" for w, _ in truck[:4]))
print("heaviest:", ", ".join(f"{w} kg" for w, _ in truck[-3:]))
print(f"one merge: {stats['comps']} comparisons (at most {nt - 1})")
s2 = {"comps": 0}
merge_sort(cairo + alex, s2)
print(f"merge sort from scratch: {s2['comps']} comparisons")
print("same as sorted():", truck == sorted(cairo + alex))
