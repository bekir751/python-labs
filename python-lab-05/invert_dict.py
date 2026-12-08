def main():
    try:
        count = int(input())
        if count < 0:
            raise ValueError
    except ValueError:
        raise SystemExit("Ошибка: неверное количество пар") from None

    original = {}
    used_values = set()
    for _ in range(count):
        key_text = input()
        value = input().strip()
        try:
            key = int(key_text)
        except ValueError:
            print("Ошибка: ключ должен быть целым")
            continue
        if key in original or not value or value in used_values:
            print("Ошибка: пустое значение или дубликат")
            continue
        original[key] = value
        used_values.add(value)

    inverse = {value: key for key, value in original.items()}
    print(f"Словарь: {original}")
    print(f"Обратный словарь: {inverse}")


if __name__ == "__main__":
    main()
