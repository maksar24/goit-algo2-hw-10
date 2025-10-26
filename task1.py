class Teacher:
    def __init__(self, first_name, last_name, age, email, can_teach_subjects):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.can_teach_subjects = set(can_teach_subjects)
        self.assigned_subjects = set()

    def __repr__(self):
        return f"{self.first_name} {self.last_name}"


# Логіка вибору найкращого викладача
def choose_best_teacher(teachers, uncovered_subjects):
    best_teacher = None
    best_covered = set()

    for teacher in teachers:
        can_cover = teacher.can_teach_subjects & uncovered_subjects
        if len(can_cover) > len(best_covered):
            best_teacher = teacher
            best_covered = can_cover
        elif len(can_cover) == len(best_covered) and len(can_cover) > 0:
            # Якщо кількість однакова — вибираємо молодшого
            if best_teacher and teacher.age < best_teacher.age:
                best_teacher = teacher
                best_covered = can_cover

    return best_teacher, best_covered


def create_schedule(subjects, teachers):
    uncovered_subjects = set(subjects)
    selected_teachers = []
    available_teachers = teachers.copy()  # Працюємо з копією, щоб не змінювати оригінал

    while uncovered_subjects:
        best_teacher, best_covered = choose_best_teacher(
            available_teachers, uncovered_subjects
        )
        if not best_teacher:
            return None

        best_teacher.assigned_subjects = best_covered
        selected_teachers.append(best_teacher)
        uncovered_subjects -= best_covered
        available_teachers.remove(best_teacher)

    return selected_teachers


if __name__ == "__main__":
    # Множина предметів
    subjects = {"Математика", "Фізика", "Хімія", "Інформатика", "Біологія"}

    # Створення списку викладачів
    teachers = [
        Teacher(
            "Олександр",
            "Іваненко",
            45,
            "o.ivanenko@example.com",
            {"Математика", "Фізика"},
        ),
        Teacher("Марія", "Петренко", 38, "m.petrenko@example.com", {"Хімія"}),
        Teacher(
            "Сергій",
            "Коваленко",
            50,
            "s.kovalenko@example.com",
            {"Інформатика", "Математика"},
        ),
        Teacher(
            "Наталія", "Шевченко", 29, "n.shevchenko@example.com", {"Біологія", "Хімія"}
        ),
        Teacher(
            "Дмитро",
            "Бондаренко",
            35,
            "d.bondarenko@example.com",
            {"Фізика", "Інформатика"},
        ),
        Teacher("Олена", "Гриценко", 42, "o.grytsenko@example.com", {"Біологія"}),
    ]

    # Виклик функції створення розкладу
    schedule = create_schedule(subjects, teachers)

    # Виведення розкладу
    if schedule:
        print("Розклад занять:")
        for teacher in schedule:
            print(
                f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}"
            )
            print(f"   Викладає предмети: {', '.join(teacher.assigned_subjects)}\n")
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")
