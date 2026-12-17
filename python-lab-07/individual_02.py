from functools import wraps
from math import isfinite

def get_sq(width, height):
    """Вернуть площадь прямоугольника."""
    if any(not isinstance(x, (int, float)) or isinstance(x, bool) or not isfinite(x) or not 0 < x <= 10 ** 6 for x in (width, height)):
        return None
    return width * height

def func_show(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        if result is not None:
            print(f"Площадь прямоугольника: {result}")
        return result
    return wrapper

def main():
    wrapped = func_show(get_sq)
    for args in [(3, 4), (0, 5), (-1, 2), (0.5, 8), (2, 2)]:
        print("Результат:", wrapped(*args))
    print(wrapped(width=2, height=5))
    assert wrapped.__name__ == get_sq.__name__ and wrapped.__doc__ == get_sq.__doc__

if __name__ == "__main__":
    main()
