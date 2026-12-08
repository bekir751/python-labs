def year_name(year):
    if not 1984 <= year <= 2100:
        raise ValueError("год должен быть от 1984 до 2100")
    offset = year - 1984
    animals = ("мыши", "коровы", "тигра", "зайца", "дракона", "змеи",
               "лошади", "овцы", "обезьяны", "курицы", "собаки", "свиньи")
    match offset // 2 % 5:
        case 0:
            color = "зелёного"
        case 1:
            color = "красного"
        case 2:
            color = "жёлтого"
        case 3:
            color = "белого"
        case 4:
            color = "чёрного"
    if offset % 12 in (0, 1, 5, 6, 7, 8, 9, 10, 11):
        color = color[:-3] + "ой"
    return f"год {color} {animals[offset % 12]}"


if __name__ == "__main__":
    try:
        print(year_name(int(input("Год: "))))
    except (ValueError, EOFError) as error:
        print(f"Ошибка ввода: {error}")
