from math import isfinite, prod


def calculate(values):
    if not values or not all(map(isfinite, values)):
        raise ValueError("введите непустой список конечных чисел")
    total = 0
    min_index = max_index = 0
    for index, value in enumerate(values):
        if value < 0:
            total += value
        if value < values[min_index]:
            min_index = index
        if value > values[max_index]:
            max_index = index
    left, right = sorted((min_index, max_index))
    return total, prod(values[left + 1:right]), sorted(values)


if __name__ == "__main__":
    try:
        values = list(map(float, input("Список: ").split()))
        total, product, ordered = calculate(values)
        print(f"Исходный список: {values}")
        print(f"Сумма отрицательных: {total:g}")
        print(f"Произведение между экстремумами: {product:g}")
        print(f"Отсортированный список: {ordered}")
    except (ValueError, EOFError) as error:
        print(f"Ошибка ввода: {error}")
