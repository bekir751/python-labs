import math
import sys

def median(*values):
    if not values:
        return None
    for value in values:
        if type(value) not in (int, float):
            raise TypeError("Ожидаются числа, кроме bool")
        if isinstance(value, float) and not math.isfinite(value):
            raise ValueError("Ожидаются конечные числа")
    ordered = sorted(values)
    middle = len(ordered) // 2
    if len(ordered) % 2:
        return ordered[middle]
    return ordered[middle - 1] / 2 + ordered[middle] / 2

def main():
    try:
        result = median(*map(float, input("Числа: ").split()))
    except (TypeError, ValueError) as error:
        print(f"Ошибка: {error}")
        return 1
    print("Нет данных" if result is None else f"Медиана: {result}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
