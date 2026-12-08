HELP = "Команды: add, list, select N, help, exit"


def select_workers(workers, reference_year, period):
    selected = []
    for worker in workers:
        experience = reference_year - worker["year"]
        qualifies = experience > period
        if qualifies:
            selected.append((worker, experience))
    return selected


def main():
    try:
        reference_year = int(input())
    except (ValueError, EOFError):
        raise SystemExit("Ошибка: год должен быть целым числом") from None
    if not 1 <= reference_year <= 9999:
        raise SystemExit("Ошибка: год должен быть от 1 до 9999")

    workers = []
    print(HELP)
    while True:
        try:
            parts = input().split()
        except EOFError:
            break
        if not parts:
            continue
        parts[0] = parts[0].casefold()
        match parts:
            case ["exit"]:
                break
            case ["help"]:
                print(HELP)
            case ["add"]:
                name = input().strip()
                post = input().strip()
                try:
                    year = int(input())
                except ValueError:
                    print("Ошибка: год должен быть целым числом")
                    continue
                if not name or not post or not 1 <= year <= reference_year:
                    print("Ошибка: заполните поля и проверьте год приёма")
                    continue
                workers.append({"name": name, "post": post, "year": year})
                workers.sort(key=lambda item: item["name"].casefold())
                print("Запись добавлена")
            case ["list"]:
                if not workers:
                    print("Список работников пуст")
                for number, worker in enumerate(workers, 1):
                    name, post, year = worker["name"], worker["post"], worker["year"]
                    print(f"{number}. {name}, {post}, {year}")
            case ["select", text]:
                try:
                    period = int(text)
                except ValueError:
                    print("Ошибка: стаж должен быть целым числом")
                    continue
                if period < 0:
                    print("Ошибка: стаж не может быть отрицательным")
                    continue
                selected = select_workers(workers, reference_year, period)
                if not selected:
                    print("Работники с таким стажем не найдены")
                for worker, experience in selected:
                    print(f"{worker['name']}: {experience}")
            case _:
                print("Неизвестная команда или неверное число аргументов")


if __name__ == "__main__":
    main()
