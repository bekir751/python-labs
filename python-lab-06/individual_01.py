def read_record():
    device, room, price_text = input().strip(), input().strip(), input().strip()
    try:
        price = int(price_text)
    except ValueError:
        return None
    if not device or not room or price < 0:
        return None
    return {"device": device, "room": room, "price": price}

def sort_records(records):
    return sorted(records, key=lambda item: item["device"].casefold())

def select_records(records, room):
    return [item for item in records if item["room"].casefold() == room.casefold()]

def display_records(records):
    if not records:
        print("Совпадений нет")
    for i, record in enumerate(records, 1):
        rubles, kopecks = divmod(record["price"], 100)
        print(f"{i}. {record['device']}, {record['room']}, {rubles} руб. {kopecks:02} коп.")

def display_help():
    print("Команды: add, list, select ПОМЕЩЕНИЕ, help, exit")

def main():
    records = []
    display_help()
    while True:
        try:
            parts = input().strip().split(maxsplit=1)
            if not parts:
                continue
            command = parts[0].casefold()
            if command == "exit" and len(parts) == 1:
                break
            if command == "add" and len(parts) == 1:
                record = read_record()
                if record is None:
                    print("Ошибка записи")
                else:
                    records = sort_records([*records, record])
                    print("Запись добавлена")
            elif command == "list" and len(parts) == 1:
                display_records(records)
            elif command == "select" and len(parts) == 2:
                display_records(select_records(records, parts[1]))
            elif command == "help" and len(parts) == 1:
                display_help()
            else:
                print("Неизвестная команда")
        except EOFError:
            break

if __name__ == "__main__":
    main()
