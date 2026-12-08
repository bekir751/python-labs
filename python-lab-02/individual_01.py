def age_phrase(age):
    if not 1 <= age <= 150:
        raise ValueError("возраст должен быть от 1 до 150")
    if 11 <= age % 100 <= 14:
        word = "лет"
    elif age % 10 == 1:
        word = "год"
    elif 2 <= age % 10 <= 4:
        word = "года"
    else:
        word = "лет"
    return f"Мне {age} {word}"


if __name__ == "__main__":
    try:
        print(age_phrase(int(input("Возраст: "))))
    except (ValueError, EOFError) as error:
        print(f"Ошибка ввода: {error}")
