if __name__ == "__main__":
    values = list(map(int, input().split()))
    nonnegative = [value for value in values if value >= 0]
    descending = sorted(nonnegative, reverse=True)
    print(f"Исходный список: {values}")
    print(f"После фильтрации: {nonnegative}")
    print(f"После сортировки: {descending}")
