# Count comparisons: Python's sorted() (Timsort) vs our merge sort.
import csv, math, random


class C:                    # a price that counts its comparisons
    n = 0

    def __init__(self, v):
        self.v = v

    def __lt__(self, other):
        C.n += 1
        return self.v < other.v


def tim(data):
    C.n = 0
    out = [c.v for c in sorted(C(v) for v in data)]
    return C.n, out == sorted(data)


def merge_count(a):         # merge sort from E20, counting
    if len(a) <= 1:
        return a, 0
    m = len(a) // 2
    (l, cl), (r, cr) = merge_count(a[:m]), merge_count(a[m:])
    out, i, j, c = [], 0, 0, cl + cr
    while i < len(l) and j < len(r):
        c += 1
        if l[i] <= r[j]:
            out.append(l[i]); i += 1
        else:
            out.append(r[j]); j += 1
    return out + l[i:] + r[j:], c


rows = list(csv.DictReader(open("../../data/packages.csv")))
p = [int(r["price_egp"]) for r in rows]
near = sorted(p)
random.seed(1997)
for _ in range(10):         # 10 random swaps
    i, j = random.randrange(600), random.randrange(600)
    near[i], near[j] = near[j], near[i]
print("600 prices       sorted()  merge sort")
for name, d in [("file order", p), ("already sorted", sorted(p)),
                ("reversed", sorted(p, reverse=True)),
                ("10 swaps", near)]:
    (t, ok), m = tim(d), merge_count(list(d))[1]
    print(f"{name:<15} {t:>7,}  {m:>9,}  ok {ok}")
print(f"n log2 n = {600 * math.log2(600):,.0f}   n - 1 = 599")
