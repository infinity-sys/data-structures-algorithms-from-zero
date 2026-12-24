# E21 answer: one Lomuto partition of 8 prices, pivot = last.
a = [59, 95, 60, 98, 63, 109, 45, 78]
pivot, i, comps, swaps = a[-1], -1, 0, 0
print("pivot", pivot, a)
for j in range(len(a) - 1):
    comps += 1
    if a[j] < pivot:
        i += 1
        if i != j:
            a[i], a[j] = a[j], a[i]
            swaps += 1
            print(f"j={j}: swap {a}")
a[i + 1], a[-1] = a[-1], a[i + 1]
swaps += 1
print(f"pivot to index {i + 1}: {a}")
print(f"comparisons {comps}  swaps {swaps}")


def qs(a, lo, hi):          # comparisons of a full quicksort
    if lo >= hi:
        return 0
    p, i = a[hi], lo - 1
    for j in range(lo, hi):
        if a[j] < p:
            i += 1
            a[i], a[j] = a[j], a[i]
    a[i + 1], a[hi] = a[hi], a[i + 1]
    return (hi - lo) + qs(a, lo, i) + qs(a, i + 2, hi)


s = sorted(a)
print("already sorted, full quicksort:", qs(s, 0, 7), "comparisons")
