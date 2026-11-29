# Exam question 5: push 1..5 in order, pop whenever you like.
# Can a given pop sequence be produced?
def possible(order, pops):
    stack, nxt, depth = [], 0, 0
    for want in pops:
        while want not in stack and nxt < len(order):
            stack.append(order[nxt])        # push until want is pushed
            nxt += 1
            depth = max(depth, len(stack))
        if stack[-1] != want:
            return False, want, stack[-1], depth
        stack.pop()
    return True, None, None, depth

order = [1, 2, 3, 4, 5]
for pops in ([3, 2, 5, 4, 1], [3, 1, 2, 5, 4]):
    ok, want, top, depth = possible(order, pops)
    seq = " ".join(map(str, pops))
    if ok:
        print(seq, "-> possible, max depth", depth)
    else:
        print(seq, f"-> impossible: wants {want}, top is {top}")
