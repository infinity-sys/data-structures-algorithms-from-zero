# Stable sort: items with equal keys keep their original order.
import csv
RANK = {"urgent": 0, "express": 1, "standard": 2}
rows = list(csv.DictReader(open("../../data/packages.csv")))
P = [(r["priority"], int(r["price_egp"])) for r in rows]
rank = lambda p: RANK[p[0]]
price = lambda p: p[1]
tag = lambda ps: " ".join(f"{p[0][0]}{p[1]}" for p in ps)
eight = P[:8]
print("8 parcels   ", tag(eight))
print("by priority ", tag(sorted(eight, key=rank)))
two = sorted(sorted(eight, key=price), key=rank)
print("two passes  ", tag(two))
# all 600 parcels
a = sorted(sorted(P, key=price), key=rank)
b = sorted(P, key=lambda p: (rank(p), price(p)))
print("600: two passes == key (rank, price):", a == b)
std = [p for p in sorted(P, key=rank) if p[0] == "standard"]
same = std == [p for p in P if p[0] == "standard"]
print("standard parcels still in file order:", same)
