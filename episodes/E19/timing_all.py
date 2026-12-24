# Time the three simple sorts as n doubles (best of 3, in ms).
import random, time
from sort_answer import bubble, selection
from insertion_sort import insertion_sort

def best(f, reps=3):
    ts = []
    for _ in range(reps):
        t0 = time.perf_counter(); f(); ts.append(time.perf_counter() - t0)
    return min(ts) * 1000

random.seed(1997)
prev = None
print("ms, best of 3   bubble  selection  insertion")
for n in [500, 1000, 2000, 4000]:
    data = [random.randint(20, 500) for _ in range(n)]
    tb = best(lambda: bubble(data))
    ts = best(lambda: selection(data))
    ti = best(lambda: insertion_sort(data))
    grow = f"  x{ti / prev:.1f}" if prev else ""
    print(f"n={n:<5,}       {tb:7.1f}  {ts:9.1f}  {ti:9.1f}{grow}")
    prev = ti
near = sorted(data)
for _ in range(10):  # nearly sorted: 10 neighbour swaps
    k = random.randrange(n - 1)
    near[k], near[k + 1] = near[k + 1], near[k]
tb = best(lambda: bubble(near))
ts = best(lambda: selection(near))
ti = best(lambda: insertion_sort(near))
print(f"4,000 nearly  {tb:7.1f}  {ts:9.1f}  {ti:9.1f}")
