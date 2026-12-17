from functools import lru_cache

def factorial(number):
    if number < 0:
        raise ValueError("Ожидается неотрицательное число")
    return 1 if number == 0 else number * factorial(number - 1)

def fib_plain(number):
    return number if number < 2 else fib_plain(number - 1) + fib_plain(number - 2)

@lru_cache(maxsize=None)
def fib_cached(number):
    return number if number < 2 else fib_cached(number - 1) + fib_cached(number - 2)

def fib_iterative(number):
    previous, current = 0, 1
    for _ in range(number):
        previous, current = current, previous + current
    return previous

def main():
    try:
        n = int(input("n от 0 до 20: "))
        if not 0 <= n <= 20:
            raise ValueError
    except ValueError:
        print("Ошибка: допустимы целые числа от 0 до 20")
        return 1
    fib_cached.cache_clear()
    values = (fib_plain(n), fib_cached(n), fib_iterative(n))
    print(f"Факториал: {factorial(n)}")
    print("Фибоначчи:", *values)
    print(f"Результаты совпали: {values[0] == values[1] == values[2]}")
    print(f"Кеш: {fib_cached.cache_info()}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
