# The E17 "Your turn", answered: binary search, 12 sorted tags.
import math

a = [45, 53, 57, 60, 63, 68, 78, 95, 98, 99, 109, 119]

def search(a, target):
    lo, hi, looks, mids = 0, len(a) - 1, 0, []
    while lo <= hi:
        mid = (lo + hi) // 2
        looks += 1
        mids.append(f"mid {mid} ({a[mid]})")
        if a[mid] == target:
            return mid, looks, mids, lo, hi
        if a[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1, looks, mids, lo, hi

for t in [99, 100]:
    i, looks, mids, lo, hi = search(a, t)
    print(f"{t}: " + "  ".join(mids))
    if i >= 0:
        print(f"   found at index {i} after {looks} looks")
    else:
        print(f"   lo {lo} > hi {hi}: not found after {looks} looks")

print("1,000 items: at most", math.floor(math.log2(1000)) + 1, "looks")
