if __name__ == "__main__":
    count = int(input())
    if count <= 0:
        raise SystemExit("Ошибка: количество должно быть положительным")
    readings = []
    for _ in range(count):
        name = input().strip()
        temperature = float(input())
        readings.append((name, temperature))

    average = sum(value for _, value in readings) / count
    sorted_readings = sorted(readings, key=lambda pair: -pair[1])
    print(f"Средняя температура: {average:.2f}")
    if sorted_readings[0][1] <= average:
        print("Измерений выше среднего нет")
    for name, temperature in sorted_readings:
        if temperature <= average:
            break
        print(f"{name}: {temperature:.2f}")
