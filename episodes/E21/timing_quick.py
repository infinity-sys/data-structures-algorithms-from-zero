# Time quicksort and merge sort as n doubles (best of 3, in ms).
import random, sys, time
from quicksort import quicksort
sys.setrecursionlimit(10000)

def merge_sort(a):
    if len(a) <= 1:
        return a
    m = len(a) // 2
    left, right = merge_sort(a[:m]), merge_sort(a[m:])
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    return out + left[i:] + right[j:]

def best(f, data, reps=3):
    ts = []
    for _ in range(reps):
        a = list(data)
        t0 = time.perf_counter()
        f(a)
        ts.append(time.perf_counter() - t0)
    return min(ts) * 1000

qs = lambda a: quicksort(a, 0, len(a) - 1, {"comps": 0, "swaps": 0})
random.seed(1997)
print("ms, best of 3   quicksort   merge sort")
for n in [1000, 2000, 4000, 8000]:
    data = [random.randint(20, 500) for _ in range(n)]
    tq, tm = best(qs, data), best(merge_sort, data)
    print(f"n={n:<5,}         {tq:6.1f}       {tm:6.1f}")
s = sorted(random.randint(20, 500) for _ in range(2000))
tq, tm = best(qs, s), best(merge_sort, s)
print(f"sorted n=2,000  {tq:6.1f}       {tm:6.1f}")
