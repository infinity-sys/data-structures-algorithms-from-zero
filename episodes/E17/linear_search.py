# Linear search: look at every parcel, one by one.
import csv

def linear_search(items, target):
    looks = 0
    for i, x in enumerate(items):
        looks += 1
        if x == target:
            return i, looks       # found: index and looks
    return -1, looks              # not found

if __name__ == "__main__":
    rows = list(csv.DictReader(open("../../data/packages.csv")))
    tracking = [r["tracking"] for r in rows]     # file order

    for t in ["DC83606849", "DC62087103", "DC00000000"]:
        i, looks = linear_search(tracking, t)
        print(f"{t}  index {i:>3}  looks {looks}")
