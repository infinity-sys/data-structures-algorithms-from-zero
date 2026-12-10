# Time both sorts as n doubles (best of 3). Your timings will differ.
import random, time
from bubble_sort import bubble_sort
from selection_sort import selection_sort

def best(f, reps=3):
    ts = []
    for _ in range(reps):
        t0 = time.perf_counter(); f(); ts.append(time.perf_counter() - t0)
    return min(ts) * 1000

random.seed(1997)
prev = None
print("times in ms, best of 3")
for n in [500, 1000, 2000, 4000]:
    data = [random.randint(20, 500) for _ in range(n)]
    tb = best(lambda: bubble_sort(data))
    ts = best(lambda: selection_sort(data))
    tp = best(lambda: sorted(data))
    grow = f"  x{tb / prev:.1f}" if prev else ""
    print(f"n={n:<5,}  bubble {tb:6.1f}  selection {ts:6.1f}  sorted {tp:4.2f}{grow}")
    prev = tb
