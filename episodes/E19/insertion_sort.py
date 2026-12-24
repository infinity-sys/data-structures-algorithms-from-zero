# Insertion sort: shift bigger items right, drop the key in.
def insertion_sort(a, show=False):
    a = list(a)  # sort a copy
    comps = shifts = 0
    for i in range(1, len(a)):
        key = a[i]  # the next card to place
        j = i - 1
        while j >= 0:
            comps += 1
            if a[j] > key:
                a[j + 1] = a[j]  # shift one place right
                shifts += 1
                j -= 1
            else:
                break
        a[j + 1] = key  # drop it into the gap
        if show:
            print(f"pass {i}: key {key:>3}  {a}")
    return a, comps, shifts

if __name__ == "__main__":
    tags = [49, 91, 58, 119, 103, 47]
    out, c, s = insertion_sort(tags, show=True)
    print("comparisons", c, "shifts", s)
    out, c, s = insertion_sort(out)
    print("already sorted: comparisons", c, "shifts", s)
