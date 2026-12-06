# The 15 price tags from the hand trace, sorted.
prices = [49, 91, 58, 119, 103, 47, 172, 78, 107, 89, 68, 69, 64, 59, 95]
a = sorted(prices)
print(a)

for t in [95, 60]:                     # linear search, file order
    looks = next((i + 1 for i, x in enumerate(prices) if x == t), len(prices))
    print("linear", t, "found" if t in prices else "not found", "looks", looks)

def trace(a, target):
    lo, hi, looks = 0, len(a) - 1, 0
    while lo <= hi:
        mid = (lo + hi) // 2
        looks += 1
        print(f"  lo {lo:>2} hi {hi:>2} mid {mid:>2} a[mid] {a[mid]}")
        if a[mid] == target:
            return mid, looks
        if a[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    print(f"  stop lo {lo:>2} hi {hi:>2}: lo passed hi")
    return -1, looks

for t in [95, 60]:
    print("search", t)
    print("  result", *trace(a, t))
