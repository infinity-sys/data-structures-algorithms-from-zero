# Delta Courier: dispatch the parcels waiting at the hub,
# first come, first served, 5 parcels per van.
import csv
from collections import deque

rows = list(csv.DictReader(open("../../data/packages.csv")))
waiting = deque(r["tracking"] for r in rows
                if r["status"] == "at hub")      # file order
print("waiting at hub:", len(waiting))
print("front", waiting[0], "| back", waiting[-1])

vans = []
while waiting:
    van = [waiting.popleft() for _ in range(min(5, len(waiting)))]
    vans.append(van)
print("vans:", len(vans), "| last van:", len(vans[-1]), "parcels")
print("van 1:", " ".join(vans[0][:3]), "...")
