def squares(data):
    return list(map(lambda x: x * x, data))

def squares_loop(data):
    result = []
    for value in data:
        result.append(value * value)
    return result

def main():
    for data in [[-3, 0, 2], [], [4], [2, 2, -2], [1000000, -1000000]]:
        result = squares(data)
        print(data, result, result == squares_loop(data))

if __name__ == "__main__":
    main()
