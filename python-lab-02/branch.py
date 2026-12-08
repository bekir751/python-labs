from math import cos, sin


def main():
    x = float(input())
    if not -100 <= x <= 100:
        raise SystemExit("Ошибка: x вне [-100, 100]")
    if x <= 0:
        value = 2 * x ** 2 + cos(x)
    elif x < 5:
        value = x + 1
    else:
        value = sin(2 * x) - x ** 2
    print(f"y = {value:.6f}")


if __name__ == "__main__":
    main()
