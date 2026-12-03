# A queue on a fixed array that wraps around (a ring buffer).
class RingQueue:
    def __init__(self, cap):
        self.slots = [None] * cap
        self.front = 0
        self.size = 0

    def enqueue(self, x):
        if self.size == len(self.slots):
            raise OverflowError("queue is full")
        back = (self.front + self.size) % len(self.slots)
        self.slots[back] = x
        self.size += 1

    def dequeue(self):
        if self.size == 0:
            raise IndexError("queue is empty")
        x = self.slots[self.front]
        self.slots[self.front] = None
        self.front = (self.front + 1) % len(self.slots)
        self.size -= 1
        return x

def show(op, q):
    cells = " ".join(s or "." for s in q.slots)
    print(f"{op:<11} [{cells}] front {q.front} size {q.size}")

q = RingQueue(4)
for op in ["+A", "+B", "+C", "-", "-", "+D", "+E", "+F", "+G"]:
    try:
        if op == "-":
            show("dequeue " + q.dequeue(), q)
        else:
            q.enqueue(op[1]); show("enqueue " + op[1], q)
    except OverflowError as e:
        print("enqueue", op[1], "->", e)
