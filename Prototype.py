import copy
from datetime import datetime


class Employee:
    def __init__(self, name, position):
        self.name = name
        self.position = position

    def __str__(self):
        return f"{self.name} ({self.position})"


class Project:

    def __init__(self, title, description, deadline, team):
        self.title = title
        self.description = description
        self.deadline = deadline
        self.team = team  # Список сотрудников (вложенный объект)
        self.status = "Новый"

    def clone(self):
        return copy.deepcopy(self)

    def shallow_clone(self):
        return copy.copy(self)

    def update_status(self, new_status):
        self.status = new_status

    def add_team_member(self, employee):
        self.team.append(employee)

    def __str__(self):
        team_names = ", ".join([str(emp) for emp in self.team])
        return (f"Проект: '{self.title}'\n"
                f"Описание: {self.description}\n"
                f"Дедлайн: {self.deadline}\n"
                f"Статус: {self.status}\n"
                f"Команда: {team_names}")


print("Тестирование паттерна Prototype")

team = [
    Employee("Иванов Иван", "Разработчик"),
    Employee("Петров Петр", "Тестировщик")
]

original = Project(
    title="Веб-приложение",
    description="Создание интернет-магазина",
    deadline="2026-12-31",
    team=team
)

print("ОРИГИНАЛ")
print(original)
print(f"ID объекта: {id(original)}")

cloned = original.clone()
print("\nКЛОН (глубокое копирование)")
print(cloned)
print(f"ID объекта: {id(cloned)}")

print("\nИЗМЕНЯЕМ ОРИГИНАЛ ")
original.title = "Измененное веб-приложение"
original.update_status("В разработке")
original.add_team_member(Employee("Сидоров Сидор", "Дизайнер"))
original.deadline = "2027-01-15"

print("\nПОСЛЕ ИЗМЕНЕНИЯ ОРИГИНАЛА ")
print("Оригинал:")
print(original)
print(f"ID оригинала: {id(original)}")

print("\nКлон (глубокое копирование):")
print(cloned)
print(f"ID клона: {id(cloned)}")
print("\n✓ Клон не изменился - глубокое копирование защитило его от изменений!")

shallow = original.shallow_clone()
print("\nПОВЕРХНОСТНОЕ КОПИРОВАНИЕ ")
print("Поверхностная копия (до изменений):")
print(shallow)

original.team[0].name = "Иванов Иван (изменен)"

print("\nПОСЛЕ ИЗМЕНЕНИЯ ВЛОЖЕННОГО ОБЪЕКТА ")
print("Оригинал:")
print(original)

print("\nПоверхностная копия:")
print(shallow)
print("✓ Поверхностная копия изменилась - она ссылается на те же вложенные объекты!")

print("\nИТОГОВЫЙ ВЫВОД ")
print("• Глубокое копирование (clone) - полная независимость")
print("• Поверхностное копирование (shallow_clone) - общие вложенные объекты")