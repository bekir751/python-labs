def arithmetic(start, step, count):
    if any(not isinstance(v, int) or isinstance(v, bool) for v in (start, step, count)) or abs(start) > 10**6 or abs(step) > 10**6 or not 0 <= count <= 10**6:
        yield None
        return
    for i in range(count):
        yield start + i * step

def main():
    for args in [(5, -2, 4), (0, 3, 5), (7, 0, 3), (1, 1, 0), (5, -2, -1), (True, 1, 3)]:
        print(args, list(arithmetic(*args)))

if __name__ == "__main__":
    main()
