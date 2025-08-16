from datetime import date
from models import Employee, VacationPeriod

employees = [
    Employee(1, "Ярослав"),
    Employee(2, "Антон"),
    Employee(3, "Вероника"),
]


def create_empty_schedules():
    for emp in employees:
        emp.vacation_schedule.clear()
    print(f"[{date.today()}] Созданы пустые графики отпусков")


def send_reminders():
    for emp in employees:
        if not emp.vacation_schedule:
            print(f"[{date.today()}] Напоминание отправлено {emp.name}")


def close_and_assign_defaults():
    for emp in employees:
        if not emp.vacation_schedule:
            emp.vacation_schedule = [
                VacationPeriod(start=date(date.today().year, 9, 1),
                               end=date(date.today().year, 9, 14)),
                VacationPeriod(start=date(date.today().year, 7, 1),
                               end=date(date.today().year, 7, 14)),
            ]
            print(f"[{date.today()}] {emp.name} получил дефолтный график")
    print(f"[{date.today()}] Приём графиков закрыт")
