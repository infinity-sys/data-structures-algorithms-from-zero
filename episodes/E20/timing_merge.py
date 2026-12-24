# Time merge sort and insertion sort as n doubles (best of 3, in ms).
import random, time
from merge_sort import merge_sort

def insertion_sort(a):
    a = list(a)
    for i in range(1, len(a)):
        key, j = a[i], i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a

def best(f, reps=3):
    ts = []
    for _ in range(reps):
        t0 = time.perf_counter()
        f()
        ts.append(time.perf_counter() - t0)
    return min(ts) * 1000

random.seed(1997)
pi = pm = None
print("ms, best of 3   insertion        merge")
for n in [1000, 2000, 4000, 8000]:
    data = [random.randint(20, 500) for _ in range(n)]
    ti = best(lambda: insertion_sort(data))
    tm = best(lambda: merge_sort(data, {"comps": 0}))
    gi = f"x{ti / pi:.1f}" if pi else "    "
    gm = f"x{tm / pm:.1f}" if pm else ""
    print(f"n={n:<5,}       {ti:7.1f} {gi}   {tm:5.1f} {gm}")
    pi, pm = ti, tm
