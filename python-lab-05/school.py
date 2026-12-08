def count_value(text):
    value = int(text)
    if value < 0:
        raise ValueError
    return value


def update_school(school, operation):
    name = input().strip()
    raw_count = input() if operation != "удаление" else None
    if not name or (name in school) != (operation != "добавление"):
        print(f"Ошибка: {operation}, проверьте обозначение класса")
        return
    if raw_count is None:
        del school[name]
        return
    try:
        school[name] = count_value(raw_count)
    except ValueError:
        print(f"Ошибка: {operation}, проверьте число учащихся")


def main():
    try:
        attempts = count_value(input())
    except ValueError:
        raise SystemExit("Ошибка: неверное количество классов") from None
    school = {}
    for _ in range(attempts):
        name = input().strip()
        raw_count = input()
        try:
            students = count_value(raw_count)
        except ValueError:
            print("Ошибка: неверное число учащихся")
            continue
        if not name or name in school:
            print("Ошибка: пустое или повторное обозначение класса")
            continue
        school[name] = students

    for operation in ("изменение", "добавление", "удаление"):
        update_school(school, operation)
    print(f"Классы: {dict(sorted(school.items()))}")
    print(f"Всего учащихся: {sum(school.values())}")


if __name__ == "__main__":
    main()
