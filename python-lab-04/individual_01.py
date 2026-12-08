def exchange_max(values):
    if len(values) != 10:
        raise ValueError("нужно ровно десять целых чисел")
    index = 0
    for current in range(1, len(values)):
        if values[current] > values[index]:
            index = current
    result = values.copy()
    result[0], result[index] = result[index], result[0]
    return result


if __name__ == "__main__":
    try:
        print(exchange_max(list(map(int, input("Список: ").split()))))
    except (ValueError, EOFError) as error:
        print(f"Ошибка ввода: {error}")
