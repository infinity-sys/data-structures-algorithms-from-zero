# The E18 "Your turn", answered: bubble vs selection on 5 prices.
a = [107, 89, 68, 69, 64]

def bubble(a):
    a, rows, comps, swaps = list(a), [], 0, 0
    for p in range(len(a) - 1):
        swapped = False
        for j in range(len(a) - 1 - p):
            comps += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swaps += 1
                swapped = True
        rows.append(list(a))
        if not swapped:
            break
    return rows, comps, swaps

def selection(a):
    a, rows, comps, swaps = list(a), [], 0, 0
    for i in range(len(a) - 1):
        m = i
        for j in range(i + 1, len(a)):
            comps += 1
            if a[j] < a[m]:
                m = j
        if m != i:
            a[i], a[m] = a[m], a[i]
            swaps += 1
        rows.append(list(a))
    return rows, comps, swaps

if __name__ == "__main__":
    b, bc, bs = bubble(a)
    s, sc, ss = selection(a)
    print("pass  bubble                 selection")
    for k, (x, y) in enumerate(zip(b, s), 1):
        print(f"{k:<4}  {str(x):<22} {y}")
    print(f"comparisons  {bc:>2} vs {sc}")
    print(f"swaps        {bs:>2} vs {ss}")
