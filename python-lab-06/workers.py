def read_worker(reference_year):
    name, post = input().strip(), input().strip()
    try:
        year = int(input())
    except ValueError:
        return None
    if not name or not post or not 1 <= year <= reference_year:
        return None
    return {"name": name, "post": post, "year": year}

def sort_workers(workers):
    return sorted(workers, key=lambda worker: worker["name"].casefold())

def select_workers(workers, reference_year, period):
    return [w for w in workers if reference_year - w["year"] > period]

def display_workers(workers):
    if not workers:
        print("Нет записей")
    for number, worker in enumerate(workers, 1):
        print(f"{number}. {worker['name']}, {worker['post']}, {worker['year']}")

def display_help():
    print("Команды: add, list, select N, help, exit")

def main():
    try:
        year = int(input("Отчётный год: "))
        if not 1 <= year <= 9999:
            raise ValueError
    except ValueError:
        print("Ошибка: неверный год")
        return 1
    records = []
    display_help()
    while True:
        try:
            parts = input().split(maxsplit=1)
            if not parts:
                continue
            command = parts[0].casefold()
            if command == "exit" and len(parts) == 1:
                return 0
            if command == "help" and len(parts) == 1:
                display_help()
            elif command == "add" and len(parts) == 1:
                record = read_worker(year)
                if record is None:
                    print("Ошибка записи")
                else:
                    records = sort_workers([*records, record])
                    print("Запись добавлена")
            elif command == "list" and len(parts) == 1:
                display_workers(records)
            elif command == "select" and len(parts) == 2:
                try:
                    period = int(parts[1])
                    if period < 0:
                        raise ValueError
                except ValueError:
                    print("Ошибка стажа")
                    continue
                display_workers(select_workers(records, year, period))
            else:
                print("Неизвестная команда")
        except EOFError:
            return 0

if __name__ == "__main__":
    raise SystemExit(main())
