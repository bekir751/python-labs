def matching_numbers():
    result = []
    for number in range(100, 1000):
        hundreds, remainder = divmod(number, 100)
        tens, ones = divmod(remainder, 10)
        if hundreds + tens + ones == hundreds * tens * ones:
            result.append(number)
    return result


if __name__ == "__main__":
    try:
        print(*matching_numbers())
    except (ValueError, EOFError) as error:
        print(f"Ошибка ввода: {error}")
