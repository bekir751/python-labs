HELP = "Команды: add, list, select, help, exit"


def select_students(students):
    return [student for student in students if sum(student["marks"]) > 20]


def main():
    students = []
    print(HELP)
    while True:
        try:
            command = input().strip().casefold()
            match command:
                case "exit":
                    break
                case "help":
                    print(HELP)
                case "add":
                    name = input("Фамилия и инициалы: ").strip()
                    group = input("Группа: ").strip()
                    marks = list(map(int, input("Пять оценок: ").split()))
                    if len(name.split()) < 2 or not group or len(marks) != 5:
                        raise ValueError("проверьте имя, группу и количество оценок")
                    if any(mark < 2 or mark > 5 for mark in marks):
                        raise ValueError("оценки должны быть от 2 до 5")
                    students.append({"name": name, "group": group, "marks": marks})
                    students.sort(key=lambda student: student["group"].casefold())
                    print("Запись добавлена")
                case "list":
                    if not students:
                        print("Список студентов пуст")
                    for number, student in enumerate(students, 1):
                        print(f"{number}. {student['name']}, группа {student['group']}, оценки {student['marks']}")
                case "select":
                    selected = select_students(students)
                    if not selected:
                        print("Совпадений нет")
                    for student in selected:
                        print(f"{student['name'].split()[0]}, {student['group']}")
                case _:
                    print("Неизвестная команда или неверное число аргументов")
        except EOFError:
            break
        except ValueError as error:
            print(f"Ошибка ввода: {error}")


if __name__ == "__main__":
    main()
