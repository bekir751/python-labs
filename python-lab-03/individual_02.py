def first_a(sentence):
    index = sentence.find("а")
    return index + 1 if index != -1 else None


if __name__ == "__main__":
    try:
        position = first_a(input("Предложение: "))
        print(position if position is not None else "Не найдено")
    except (ValueError, EOFError) as error:
        print(f"Ошибка ввода: {error}")
