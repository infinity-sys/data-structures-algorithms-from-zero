# Quicksort: pick a pivot, partition, sort each side.
def partition(a, lo, hi, stats):
    pivot = a[hi]              # the last item is the pivot
    i = lo - 1                 # end of the "smaller" part
    for j in range(lo, hi):
        stats["comps"] += 1
        if a[j] < pivot:
            i += 1
            if i != j:
                a[i], a[j] = a[j], a[i]
                stats["swaps"] += 1
    if i + 1 != hi:            # the pivot goes to its place
        a[i + 1], a[hi] = a[hi], a[i + 1]
        stats["swaps"] += 1
    return i + 1

def quicksort(a, lo, hi, stats, depth=0, show=False):
    if lo >= hi:
        return                 # 0 or 1 item: sorted
    before = stats["comps"]
    p = partition(a, lo, hi, stats)
    if show:
        n = stats["comps"] - before
        print(f"{'  ' * depth}pivot {a[p]}: {a[lo:hi + 1]} ({n})")
    quicksort(a, lo, p - 1, stats, depth + 1, show)
    quicksort(a, p + 1, hi, stats, depth + 1, show)

if __name__ == "__main__":
    tags = [49, 91, 58, 119, 103, 47, 172, 78]
    stats = {"comps": 0, "swaps": 0}
    quicksort(tags, 0, len(tags) - 1, stats, show=True)
    print("sorted", tags)
    print("comparisons", stats["comps"], " swaps", stats["swaps"])
