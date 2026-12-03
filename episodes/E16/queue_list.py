# A queue on a Python list: back = end, front = index 0.
class ListQueue:
    def __init__(self):
        self.items = []

    def enqueue(self, x):
        self.items.append(x)         # join at the back

    def dequeue(self):
        if not self.items:
            raise IndexError("dequeue from an empty queue")
        return self.items.pop(0)     # leave from the front

    def peek(self):
        return self.items[0]

    def __len__(self):
        return len(self.items)

q = ListQueue()
for p in ["P1", "P2", "P3"]:
    q.enqueue(p)
print("front", q.peek(), "| dequeue", q.dequeue(),
      "| size", len(q))
# pop(0) shifts every item behind the front one place left
n = 600
shifts = sum(n - 1 - k for k in range(n))
print("drain", n, "parcels:", shifts, "shifts")
