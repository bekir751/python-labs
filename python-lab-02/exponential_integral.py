from math import log

EULER_GAMMA = 0.5772156649015329


if __name__ == "__main__":
    x = float(input())
    if not 0.1 <= x <= 1:
        raise SystemExit("Ошибка: x вне [0.1, 1]")
    term = x
    terms = 1
    total = term
    while abs(term) / 3 > 1e-10:
        term *= x * terms / (terms + 1) ** 2
        terms += 1
        total += term
    result = EULER_GAMMA + log(x) + total
    print(f"Ei = {result:.10f}")
    print(f"Членов: {terms}")
    print(f"Оценка остатка: {abs(term) / 3:.3e}")
