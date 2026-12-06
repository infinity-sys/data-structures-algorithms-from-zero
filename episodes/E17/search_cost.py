# Count the looks for every parcel, then time big lists.
import csv, time
from bisect import bisect_left
from linear_search import linear_search
from binary_search import binary_search

rows = list(csv.DictReader(open("../../data/packages.csv")))
file_order = [r["tracking"] for r in rows]
srt = sorted(file_order)
lin = [linear_search(file_order, t)[1] for t in file_order]
bin_ = [binary_search(srt, t)[1] for t in srt]
print(f"linear  avg {sum(lin)/len(lin):.1f}  max {max(lin)}")
print(f"binary  avg {sum(bin_)/len(bin_):.1f}  max {max(bin_)}")

def best(f, reps=5):
    ts = []
    for _ in range(reps):
        t0 = time.perf_counter(); f(); ts.append(time.perf_counter() - t0)
    return min(ts) * 1000

for n in [600, 60_000, 600_000]:
    a = list(range(0, 2 * n, 2))          # sorted even numbers
    miss = [2 * k + 1 for k in range(0, n, n // 100)]   # 100 odd: not there
    t_lin = best(lambda: [x in a for x in miss])
    t_bin = best(lambda: [bisect_left(a, x) for x in miss])
    print(f"n={n:<7,} 100 misses  in {t_lin:8.3f} ms  bisect {t_bin:.3f} ms  x{t_lin / t_bin:,.0f}")
