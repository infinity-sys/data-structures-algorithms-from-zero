# E15 answer: a first-in, first-out line from two stacks.
inbox, outbox, moves = [], [], 0

def enqueue(x):
    inbox.append(x)                  # push onto the inbox

def dequeue():
    global moves
    if not outbox:                   # only when the outbox is empty
        while inbox:
            outbox.append(inbox.pop())   # move one item across
            moves += 1
    return outbox.pop()

def show(op):
    print(f"{op:<12} in {inbox} out {outbox}")

for p in ["P1", "P2", "P3"]:
    enqueue(p); show("enqueue " + p)
show("dequeue " + dequeue())
enqueue("P4"); show("enqueue P4")
show("dequeue " + dequeue())
show("dequeue " + dequeue())
print("moves", moves)
