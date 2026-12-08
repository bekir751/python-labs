from string import ascii_lowercase


def calculate(a, b, c, d):
    universe = set(ascii_lowercase)
    if not (a | b | c | d) <= universe:
        raise ValueError("допустимы только строчные латинские буквы")
    return (a & c) | (b & c), (a - b) | (d - c)


def format_set(values):
    return "{" + ", ".join(sorted(values)) + "}"


if __name__ == "__main__":
    try:
        a, b, c, d = set("befkt"), set("fijpy"), set("jkly"), set("ijstuyz")
        x, y = calculate(a, b, c, d)
        print(f"X = {format_set(x)}")
        print(f"Y = {format_set(y)}")
    except (ValueError, EOFError) as error:
        print(f"Ошибка ввода: {error}")
