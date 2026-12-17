from math import isfinite

def is_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and abs(value) <= 10 ** 6 and isfinite(value)

def make_adder(delta=3):
    """Вернуть функцию прибавления заданного числа."""
    if not is_number(delta):
        return None
    def add(value):
        return value + delta if is_number(value) else None
    return add

def main():
    first, second = make_adder(), make_adder(-2)
    for value in [0, 5, -4, 2.5, "ошибка", True, 1000000]:
        print(value, first(value), second(value))
    print(make_adder("x"))

if __name__ == "__main__":
    main()
