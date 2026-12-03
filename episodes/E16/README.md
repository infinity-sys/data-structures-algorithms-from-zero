# E16 — Queues and Deques: First In, First Out (Dispatching Parcels)

Video: https://youtu.be/lsCnVayMbFI

Episode 16 of [Data Structures and Algorithms: From Zero to Hero](https://github.com/infinity-sys/data-structures-algorithms-from-zero).

## What you build
- `two_stack_queue.py` — the E15 answer: a first-in, first-out line from two stacks (inbox, outbox). P1, P2, P3 come out in arrival order with 3 moves; amortized O(1) per dequeue.
- `queue_list.py` — a queue on a Python list (back = end, front = index 0). Correct, but `pop(0)` shifts every item behind the front: draining 600 parcels costs 179700 shifts.
- `queue_cost.py` — drain n items with `list.pop(0)` versus `deque.popleft()` (best of 5 runs). Your timings will differ; the shape will not (quadratic versus linear).
- `ring_queue.py` — a ring buffer of 4 fixed slots with a front index and a size; the back is `(front + size) % capacity`; a full ring raises OverflowError.
- `deque_demo.py` — `collections.deque`: append, appendleft, pop, popleft (all O(1)), rotate, and `maxlen`.
- `dispatch.py` — Delta Courier: the 47 parcels at the hub leave in arrival order, 5 per van (10 vans, the last with 2).

## Run
From this folder in the complete repository:
```bash
python3 two_stack_queue.py
python3 queue_list.py
python3 queue_cost.py     # takes about half a minute (the 300,000-item list drain is slow on purpose)
python3 ring_queue.py
python3 deque_demo.py
python3 dispatch.py       # needs ../../data/packages.csv from the repo root
```
Standard library only. Recorded environment: Python 3.13.5, CPython, Linux x86_64. The output shown in the video is in `recorded_output.txt` (timings differ on every machine).

Delta Courier is a fictional parcel company (600 parcels, seed 1997, dataset unchanged).

## Your turn (answer in E17)
Seven parcels, P1 to P7, sit in a deque in that order. Repeat until one parcel is left: rotate the deque left by 3 (the three front parcels move to the back one by one), then remove the parcel at the front. Write the deque after every round. In which order are the parcels removed, and which parcel is left at the end? By hand first, then check it with `rotate` and `popleft`.
