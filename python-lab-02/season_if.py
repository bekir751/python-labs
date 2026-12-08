if __name__ == "__main__":
    month = int(input())
    if month in (12, 1, 2):
        print("Зима")
    elif 3 <= month <= 5:
        print("Весна")
    elif 6 <= month <= 8:
        print("Лето")
    elif 9 <= month <= 11:
        print("Осень")
    else:
        print("Ошибка: номер месяца")
