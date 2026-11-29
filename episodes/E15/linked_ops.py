# Exam question 4: a singly linked list with head and tail. Count hops and notes.
class Node:
    def __init__(self, value, next=None):
        self.value, self.next = value, next

head = tail = None
for v in "ABCDE":                       # build A B C D E
    node = Node(v)
    if tail is None:
        head = tail = node
    else:
        tail.next = node
        tail = node

def show(label, hops, notes):
    out, cur = [], head
    while cur:
        out.append(cur.value)
        cur = cur.next
    print(f"{label:<12}{' '.join(out):<12} hops {hops} notes {notes}")

show("start", 0, 0)
head = Node("X", head)                  # 1. insert X at the front
show("push X", 0, 2)
prev, hops = head, 0                    # 2. delete C: walk to B
while prev.next.value != "C":
    prev, hops = prev.next, hops + 1
prev.next = prev.next.next
show("delete C", hops, 1)
tail.next = Node("Y")                   # 3. append Y with the tail
tail = tail.next
show("append Y", 0, 2)
prev, hops = head, 0                    # 4. delete the last: walk to E
while prev.next is not tail:
    prev, hops = prev.next, hops + 1
prev.next, tail = None, prev
show("delete last", hops, 2)
