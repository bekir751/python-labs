if __name__ == "__main__":
    word = input()
    if not word:
        raise SystemExit("Ошибка: слово не должно быть пустым")
    midpoint = len(word) // 2
    start = (len(word) - 1) // 2
    result = word[:start] + word[midpoint + 1:]
    print(f"Результат: {result}")
