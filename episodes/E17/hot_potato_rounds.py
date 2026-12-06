# E16 "Your turn": pass the parcel 3 places, remove the front.
from collections import deque

q = deque(f"P{k}" for k in range(1, 8))
removed = []
rnd = 0
while len(q) > 1:
    rnd += 1
    q.rotate(-3)              # 3 front parcels -> the back
    gone = q.popleft()        # remove the front
    removed.append(gone)
    print(f"round {rnd}: out {gone}  left", " ".join(q))
print("removed", " ".join(removed), "| last", q[0])
