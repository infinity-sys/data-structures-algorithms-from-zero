# Merge sort: split in halves, sort each half, merge them back.
def merge(left, right, stats):
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        stats["comps"] += 1
        if left[i] <= right[j]:  # ties: take left
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    out += left[i:] + right[j:]  # one side is empty
    return out

def merge_sort(a, stats, depth=0, show=False):
    if len(a) <= 1:
        return list(a)  # one item is sorted
    mid = len(a) // 2
    left = merge_sort(a[:mid], stats, depth + 1, show)
    right = merge_sort(a[mid:], stats, depth + 1, show)
    before = stats["comps"]
    out = merge(left, right, stats)
    if show:
        n = stats["comps"] - before
        print(f"{'  ' * depth}merge {left} + {right}: {n}")
    return out

if __name__ == "__main__":
    tags = [49, 91, 58, 119, 103, 47, 172, 78]
    stats = {"comps": 0}
    out = merge_sort(tags, stats, show=True)
    print("sorted", out, "comparisons", stats["comps"])
