import math
import sys

def rectangle_area(width, height):
    return width * height

def triangle_area(base, height):
    return base * height / 2

def circle_area(radius):
    return math.pi * radius ** 2

def cylinder_areas(radius, height):
    side = 2 * math.pi * radius * height
    return side, side + 2 * circle_area(radius)

def main():
    figure = input("Фигура: ").strip()
    if figure not in {"rectangle", "triangle", "circle", "cylinder"}:
        print("Неизвестная фигура")
        return 1
    try:
        x = float(input())
        args = [x] if figure == "circle" else [x, float(input())]
        if any(not math.isfinite(v) or v <= 0 for v in args):
            raise ValueError
    except ValueError:
        print("Ошибка: размеры должны быть конечными и положительными")
        return 1
    if figure == "cylinder":
        side, full = cylinder_areas(*args)
        print(f"Боковая: {side:.2f}; полная: {full:.2f}")
    else:
        func = {"rectangle": rectangle_area, "triangle": triangle_area, "circle": circle_area}[figure]
        print(f"Площадь: {func(*args):.2f}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
