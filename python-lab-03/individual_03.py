def remove_letters(word, position):
    if len(word) < 3 or not 1 <= position <= len(word):
        raise ValueError("слово должно содержать от трёх букв, номер должен быть в пределах слова")
    index = position - 1
    return word[:2] + word[3:], word[:index] + word[index + 1:]


if __name__ == "__main__":
    try:
        word = input("Слово: ")
        first, second = remove_letters(word, int(input("Номер буквы: ")))
        print(first)
        print(second)
    except (ValueError, EOFError) as error:
        print(f"Ошибка ввода: {error}")
