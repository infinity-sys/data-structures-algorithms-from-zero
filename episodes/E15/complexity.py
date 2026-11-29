# Exam questions 1-3, counted by the machine.
import csv

rows = list(csv.DictReader(open("../../data/packages.csv")))
n = len(rows)

def pairs(n):                 # Q1: compare every pair once
    steps = 0
    for i in range(n):
        for j in range(i + 1, n):
            steps += 1
    return steps

def halvings(n):              # Q2: halve until 1 is left
    steps = 0
    while n > 1:
        n //= 2
        steps += 1
    return steps

def doubling(n):              # Q3: array that doubles when full
    cap, size, copies, resizes = 1, 0, 0, 0
    for _ in range(n):
        if size == cap:
            copies += size
            cap *= 2
            resizes += 1
        size += 1
    return resizes, copies, cap

print("parcels n =", n)
print("Q1 pairs(5) =", pairs(5), "| pairs(n) =", pairs(n))
print("   pairs(2n) =", pairs(2 * n),
      f"| ratio {pairs(2 * n) / pairs(n):.2f}")
print("Q2 halvings(n) =", halvings(n),
      "| halvings(2n) =", halvings(2 * n))
r, c, cap = doubling(n)
print(f"Q3 {r} resizes, {c} copies, capacity {cap}")
print(f"   work {n + c} <= 3n = {3 * n}")
