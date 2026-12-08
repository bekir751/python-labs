if __name__ == "__main__":
    vowels = set("аеёиоуыэюя")
    matches = [char for char in input().casefold() if char in vowels]
    print(f"Гласных: {len(matches)}")
    print(f"Различные гласные: {sorted(set(matches))}")
