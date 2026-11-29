# E14 exercise: evaluate a postfix expression with a stack.
def evaluate(tokens):
    stack, depth = [], 0
    for tok in tokens:
        if tok in "+-*":
            right = stack.pop()        # first pop = right side
            left = stack.pop()         # second pop = left side
            if tok == "+":
                stack.append(left + right)
            elif tok == "-":
                stack.append(left - right)
            else:
                stack.append(left * right)
        else:
            stack.append(int(tok))     # a number: push it
        depth = max(depth, len(stack))
        print(f"{tok:>2}  stack {stack}")
    return stack.pop(), depth

value, depth = evaluate("5 1 2 + 4 * + 3 -".split())
print("value", value, "| max depth", depth)
