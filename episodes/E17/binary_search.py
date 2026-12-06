# Binary search: halve a SORTED list on every look.
import csv

def binary_search(a, target):
    lo, hi = 0, len(a) - 1
    looks = 0
    while lo <= hi:
        mid = (lo + hi) // 2      # middle of what is left
        looks += 1
        if a[mid] == target:
            return mid, looks
        if a[mid] < target:
            lo = mid + 1          # keep the right half
        else:
            hi = mid - 1          # keep the left half
    return -1, looks              # lo passed hi: not there

if __name__ == "__main__":
    rows = list(csv.DictReader(open("../../data/packages.csv")))
    tracking = sorted(r["tracking"] for r in rows)   # sort first!

    for t in ["DC83606849", "DC62087103", "DC00000000"]:
        i, looks = binary_search(tracking, t)
        print(f"{t}  index {i:>3}  looks {looks}")
