def library(loans, threshold):
    if threshold < 0:
        raise ValueError("порог должен быть неотрицательным")
    counts = {}
    for title in loans:
        if not title.strip():
            raise ValueError("название не может быть пустым")
        counts[title] = counts.get(title, 0) + 1
    counts = dict(sorted(counts.items()))
    filtered = {title: count for title, count in counts.items() if count > threshold}
    peak = max(counts.values(), default=0)
    leaders = [title for title, count in counts.items() if count == peak]
    return counts, filtered, leaders


if __name__ == "__main__":
    try:
        size = int(input("Число выдач: "))
        if size < 0:
            raise ValueError("число выдач должно быть неотрицательным")
        loans = [input("Название: ").strip() for _ in range(size)]
        counts, filtered, leaders = library(loans, int(input("Порог: ")))
        print(counts or "Нет данных")
        print(filtered or "Совпадений нет")
        print(", ".join(leaders) or "Нет данных")
    except (ValueError, EOFError) as error:
        print(f"Ошибка ввода: {error}")
