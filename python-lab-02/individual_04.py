def sine_integral(x):
    if not -1 <= x <= 1:
        raise ValueError("аргумент должен принадлежать [-1, 1]")
    term = x
    total = 0.0
    count = 0
    while abs(term) > 1e-10:
        if count == 1000:
            raise ValueError("достигнут предел числа слагаемых")
        total += term
        odd = 2 * count + 1
        term *= -x * x * odd / ((odd + 1) * (odd + 2) ** 2)
        count += 1
    return total, count, abs(term)


if __name__ == "__main__":
    try:
        value, count, bound = sine_integral(float(input("x: ")))
        print(f"{value:.10f}")
        print(f"Число членов: {count}")
        print(f"Оценка остатка: {bound:.3e}")
    except (ValueError, EOFError) as error:
        print(f"Ошибка ввода: {error}")
