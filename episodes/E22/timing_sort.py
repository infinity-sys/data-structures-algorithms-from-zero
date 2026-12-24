# Time sorted() against our merge sort and quicksort (best of 5, ms).
import random, time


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


def quick(a, lo, hi):       # random pivot, Lomuto partition
    if lo >= hi:
        return
    r = random.randint(lo, hi)
    a[r], a[hi] = a[hi], a[r]
    p, i = a[hi], lo - 1
    for j in range(lo, hi):
        if a[j] < p:
            i += 1
            a[i], a[j] = a[j], a[i]
    a[i + 1], a[hi] = a[hi], a[i + 1]
    quick(a, lo, i)
    quick(a, i + 2, hi)


def best(f, data, reps=5):
    ts = []
    for _ in range(reps):
        a = list(data)
        t0 = time.perf_counter()
        f(a)
        ts.append(time.perf_counter() - t0)
    return min(ts) * 1000


qs = lambda a: quick(a, 0, len(a) - 1)
random.seed(1997)
print("ms, best of 5   sorted()   merge   quick")
for n in [1000, 2000, 4000, 8000]:
    d = [random.randint(20, 500) for _ in range(n)]
    ts, tm, tq = best(sorted, d), best(merge_sort, d), best(qs, d)
    print(f"n={n:<5,}         {ts:6.2f}  {tm:6.1f}  {tq:6.1f}")
print(f"at n=8,000 sorted() is about {tm / ts:.0f}x faster than merge")
