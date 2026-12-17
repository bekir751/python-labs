from math import isfinite
from operator import add, sub, mul, truediv

def evaluate(expr):
    if type(expr) in (int, float) and isfinite(expr) and abs(expr) <= 10 ** 6:
        return expr
    if not isinstance(expr, list) or len(expr) != 3:
        raise ValueError("Неверная структура выражения")
    op, left, right = expr
    if not isinstance(op, str) or op not in ("+", "-", "*", "/"):
        raise ValueError("Неизвестная операция")
    return {"+": add, "-": sub, "*": mul, "/": truediv}[op](evaluate(left), evaluate(right))

def main():
    for expr in [7, ["+", 3, ["*", 2, ["-", 5, 1]]], ["/", 8, 2], ["-", 1, 3], ["*", 0, 4]]:
        print(expr, "=", evaluate(expr))

if __name__ == "__main__":
    main()
