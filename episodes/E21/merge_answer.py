# The E20 "Your turn", answered: merge sort on 8 prices.
def merge(left, right, stats):
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        stats["comps"] += 1
        if left[i] <= right[j]:
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    return out + left[i:] + right[j:]

def merge_sort(a, stats, depth=0):
    if len(a) <= 1:
        return list(a)
    mid = len(a) // 2
    left = merge_sort(a[:mid], stats, depth + 1)
    right = merge_sort(a[mid:], stats, depth + 1)
    before = stats["comps"]
    out = merge(left, right, stats)
    n = stats["comps"] - before
    print(f"{'  ' * depth}merge {left} + {right}: {n}")
    return out

prices = [59, 95, 60, 98, 63, 109, 45, 78]
stats = {"comps": 0}
out = merge_sort(prices, stats)
print("sorted", out, "comparisons", stats["comps"])
