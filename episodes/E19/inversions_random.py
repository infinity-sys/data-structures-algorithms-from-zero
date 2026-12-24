# Random lists: how many pairs are out of order? (seed 1997)
import random

def inversions(a):
    n = len(a)
    return sum(1 for i in range(n) for j in range(i + 1, n) if a[i] > a[j])

random.seed(1997)
for n in [100, 200, 400, 800]:
    avg = sum(inversions(random.sample(range(10_000), n)) for _ in range(20)) / 20
    print(f"n={n:<4} average {avg:>9,.0f}  n(n-1)/4 = {n * (n - 1) / 4:>9,.0f}")
