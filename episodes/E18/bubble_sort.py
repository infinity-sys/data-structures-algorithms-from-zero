# Bubble sort: swap neighbours that are in the wrong order.
def bubble_sort(a, show=False):
    a = list(a)  # sort a copy
    n = len(a)
    comps = swaps = 0
    for p in range(n - 1):  # each pass: one more item in place
        swapped = False
        for j in range(n - 1 - p):  # skip the last p: already placed
            comps += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swaps += 1
                swapped = True
        if show:
            print(f"pass {p + 1}: {a}")
        if not swapped:  # no swap in a pass: stop early
            break
    return a, comps, swaps

if __name__ == "__main__":
    tags = [49, 91, 58, 119, 103, 47]
    out, c, s = bubble_sort(tags, show=True)
    print("comparisons", c, "swaps", s)
    out, c, s = bubble_sort(out, show=True)
    print("already sorted: comparisons", c, "swaps", s)
