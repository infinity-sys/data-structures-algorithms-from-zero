# A deque: add and remove at BOTH ends in O(1).
from collections import deque

line = deque(["P1", "P2", "P3"])
line.append("P4")            # joins at the back (right)
line.appendleft("R9")        # a returned parcel goes first (left)
print("line   ", list(line))
print("popleft", line.popleft(), "| pop", line.pop())
print("now    ", list(line))
line.rotate(-1)              # front parcel moves to the back
print("rotate ", list(line))

recent = deque(maxlen=3)     # only the last 3 scans are kept
for scan in ["S1", "S2", "S3", "S4", "S5"]:
    recent.append(scan)
print("recent ", list(recent))
