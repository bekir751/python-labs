if __name__ == "__main__":
    total = 0
    number = int(input())
    while number != 0:
        if number > 0:
            total += number
        number = int(input())
    print(f"Сумма: {total}")
