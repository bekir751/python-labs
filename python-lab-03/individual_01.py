def vertical(name):
    if not name.strip():
        raise ValueError("введите название клуба")
    return "\n".join(name)


if __name__ == "__main__":
    try:
        print(vertical(input("Название клуба: ")))
    except (ValueError, EOFError) as error:
        print(f"Ошибка ввода: {error}")
