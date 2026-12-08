from string import ascii_lowercase


def operations(a, b, c, d):
    universe = set(ascii_lowercase)
    x = (a & b) | c
    complement_b = universe - b
    complement_c = universe - c
    y = (a - d) | (complement_c - complement_b)
    return x, y


if __name__ == "__main__":
    x, y = operations(set("bcho"), set("dfgovy"), set("dejk"), set("abfg"))
    print(f"X: {', '.join(sorted(x))}")
    print(f"Y: {', '.join(sorted(y))}")
