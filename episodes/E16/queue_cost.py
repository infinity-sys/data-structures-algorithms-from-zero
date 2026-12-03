# Drain n parcels: list.pop(0) versus deque.popleft().
from collections import deque
from time import perf_counter

def drain_list(n):
    q = list(range(n))
    t = perf_counter()
    while q:
        q.pop(0)
    return perf_counter() - t

def drain_deque(n):
    q = deque(range(n))
    t = perf_counter()
    while q:
        q.popleft()
    return perf_counter() - t

def best(f, n):
    return min(f(n) for _ in range(5))   # best of 5 runs

for n in (600, 60_000, 300_000):
    a, b = best(drain_list, n), best(drain_deque, n)
    print(f"n={n:<7,} list {a*1000:9.3f} ms"
          f"  deque {b*1000:6.3f} ms  x{a/b:,.0f}")
