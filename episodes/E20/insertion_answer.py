# The E19 "Your turn", answered: insertion sort on 5 prices.
a = [59, 95, 60, 98, 63]

def insertion_sort(a, show=False):
    a, comps, shifts = list(a), 0, 0
    for i in range(1, len(a)):
        key, j = a[i], i - 1
        while j >= 0:
            comps += 1
            if a[j] > key:
                a[j + 1] = a[j]
                shifts += 1
                j -= 1
            else:
                break
        a[j + 1] = key
        if show:
            print(f"pass {i}: key {key}  {a}")
    return a, comps, shifts

out, c, s = insertion_sort(a, show=True)
inv = [(a[i], a[j]) for i in range(5) for j in range(i + 1, 5)
       if a[i] > a[j]]
print(f"comparisons {c}  shifts {s}  inversions {len(inv)}")
_, c2, s2 = insertion_sort(out)
print(f"already sorted: comparisons {c2}  shifts {s2}")
