def team_place(scores, target):
    if len(scores) != 20 or any(a <= b for a, b in zip(scores, scores[1:])):
        raise ValueError("нужны 20 результатов в строго убывающем порядке")
    return scores.index(target) + 1 if target in scores else None


if __name__ == "__main__":
    try:
        scores = tuple(map(int, input("Очки команд: ").split()))
        place = team_place(scores, int(input("Искомые очки: ")))
        print(f"Место: {place}" if place is not None else "Результат не найден")
    except (ValueError, EOFError) as error:
        print(f"Ошибка ввода: {error}")
