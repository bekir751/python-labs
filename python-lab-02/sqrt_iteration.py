from math import sqrt


def approximate_sqrt(value):
    if value == 0:
        return 0.0, 0
    estimate = max(1.0, value)
    for iteration in range(1, 1001):
        next_estimate = (estimate + value / estimate) / 2
        if abs(next_estimate - estimate) <= 1e-10:
            return next_estimate, iteration
        estimate = next_estimate
    raise SystemExit("Ошибка: предел итераций")


if __name__ == "__main__":
    value = float(input())
    if not 0 <= value <= 1_000_000:
        raise SystemExit("Ошибка: a вне [0, 1000000]")
    estimate, iterations = approximate_sqrt(value)
    print(f"Корень: {estimate:.12f}")
    print(f"Итераций: {iterations}")
    print(f"Расхождение: {abs(estimate - sqrt(value)):.3e}")
