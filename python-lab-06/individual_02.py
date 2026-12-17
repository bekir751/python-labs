from math import isfinite, prod

def calc_all(*args, operation="sum"):
    if operation not in ("sum", "mul"):
        raise ValueError("Неизвестная операция")
    for value in args:
        if type(value) not in (int, float):
            raise TypeError("Требуются числа")
        if not isfinite(value) or abs(value) > 10 ** 6:
            raise ValueError("Число вне диапазона")
    if not args:
        return None
    return sum(args) if operation == "sum" else prod(args)

def main():
    for args, operation in [((), "sum"), ((2, 3, 4), "mul"), ((-2, 5), "sum"), ((0, 7), "mul"), ((2.5,), "sum")]:
        print(args, operation, calc_all(*args, operation=operation))

if __name__ == "__main__":
    main()
