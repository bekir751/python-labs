if __name__ == "__main__":
    values = list(map(int, input().split()))
    if len(values) != 10:
        raise SystemExit("Ошибка: требуется ровно 10 элементов")
    total = 0
    for number in values:
        if -5 < number < 5:
            total += number
    print(f"Сумма: {total}")
    print(f"Проверка: {sum(num for num in values if abs(num) < 5)}")
