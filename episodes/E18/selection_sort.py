# Selection sort: swap the smallest item left into place.
def selection_sort(a, show=False):
    a = list(a)  # sort a copy
    n = len(a)
    comps = swaps = 0
    for i in range(n - 1):  # fill index i
        m = i  # index of the smallest so far
        for j in range(i + 1, n):
            comps += 1
            if a[j] < a[m]:
                m = j
        if m != i:  # swap only if needed
            a[i], a[m] = a[m], a[i]
            swaps += 1
        if show:
            print(f"pass {i + 1}: min {a[i]:>3}  {a}")
    return a, comps, swaps

if __name__ == "__main__":
    tags = [49, 91, 58, 119, 103, 47]
    out, c, s = selection_sort(tags, show=True)
    print("comparisons", c, "swaps", s)
    out, c, s = selection_sort(out)
    print("already sorted: comparisons", c, "swaps", s)
