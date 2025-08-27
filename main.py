def calc(a, b, op):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        return a / b
    else:
        return "Invalid operator"


add = calc(5, 3, "+")
minus = calc(5, 3, "-")
multiply = calc(5, 3, "*")
divide = calc(5, 2, "/")
print(
    add,
    minus,
    multiply,
    divide
)