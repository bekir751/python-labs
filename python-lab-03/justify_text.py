def justify(text, width):
    words = text.split(" ")
    words = [word for word in words if word]
    total_letters = sum(map(len, words))
    quotient, remainder = divmod(width - total_letters, len(words) - 1)
    parts = [words[0]]
    for number, word in enumerate(words[1:]):
        spaces = quotient + (number < remainder)
        parts.extend((" " * spaces, word))
    return "".join(parts)


if __name__ == "__main__":
    text = input()
    width = int(input())
    if text != text.strip(" ") or any(
        char != " " and char.isspace() for char in text
    ):
        raise SystemExit("Ошибка: допустимы только пробелы между словами")
    if len(text.split()) < 2:
        raise SystemExit("Ошибка: нужно не менее двух слов")
    if not len(text) <= width <= 10000:
        raise SystemExit("Ошибка: недопустимая длина")
    print(justify(text, width))
