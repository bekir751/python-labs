def read_batches(batches):
    for batch in batches:
        yield from batch

def above_threshold(values, threshold):
    for value in values:
        if value > threshold:
            yield value

def main():
    stream = above_threshold(read_batches([[18, 22], [], [20, 25, 21]]), 20)
    first, rest = next(stream), list(stream)
    print(f"Первое значение: {first}")
    print(f"Остаток: {rest}")
    print(f"Повторный обход: {list(stream)}")
    assert first == 22 and rest == [25, 21]
    assert next(stream, None) is None
    assert next(above_threshold([1, 2], 2), None) is None

if __name__ == "__main__":
    main()
