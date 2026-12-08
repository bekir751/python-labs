if __name__ == "__main__":
    values = list(map(int, input().split()))
    if not values:
        raise SystemExit("Ошибка: список пуст")
    minimum = maximum = 0
    for index, value in enumerate(values):
        if value < values[minimum]:
            minimum = index
        if value > values[maximum]:
            maximum = index
    left, right = sorted((minimum, maximum))
    positives = sum(value > 0 for value in values[left + 1:right])
    print(f"Индекс первого минимума: {minimum}")
    print(f"Индекс первого максимума: {maximum}")
    print(f"Положительных между ними: {positives}")
