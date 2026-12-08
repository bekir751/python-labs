if __name__ == "__main__":
    first = set(input())
    second = set(input())
    print(f"Общие символы: {sorted(first & second)}")
