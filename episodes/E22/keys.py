# key= : sort whole parcels by one field (or a tuple of fields).
import csv
RANK = {"urgent": 0, "express": 1, "standard": 2}
rows = list(csv.DictReader(open("../../data/packages.csv")))[:8]
P = [(r["priority"], float(r["weight_kg"]), int(r["price_egp"]))
     for r in rows]                      # (priority, kg, price)
calls = 0


def weight(p):
    global calls
    calls += 1
    return p[1]


show = lambda ps, k: " ".join(f"{p[k]}" for p in ps)
print("by price    ", show(sorted(P, key=lambda p: p[2]), 2))
by_w = sorted(P, key=weight)
print("by weight   ", show(by_w, 1))
print("  prices    ", show(by_w, 2))
print("key calls   ", calls, "for", len(P), "parcels")
print("heaviest    ", show(sorted(P, key=weight, reverse=True), 1))
two = sorted(P, key=lambda p: (RANK[p[0]], p[2]))
print("(rank, price)", " ".join(f"{p[0][0]}{p[2]}" for p in two))
