from collections.abc import Iterable
from typing import TypedDict


class Employee(TypedDict):
    id: int
    department: str
    salary: int
    active: bool


class DepartmentSummary(TypedDict):
    employee_count: int
    total_salary: int
    average_salary: float
    min_salary: int
    max_salary: int


def aggregate_employees(
    employees: Iterable[Employee],
) -> dict[str, DepartmentSummary]:

    summary: dict[str, DepartmentSummary] = {}
    for emp in employees:
        if not emp["active"]:
            continue

        department = emp["department"]
        salary = emp["salary"]

        if department not in summary:
            summary[department] = DepartmentSummary(
                employee_count=0,
                total_salary=0,
                min_salary=salary,
                max_salary=salary,
                average_salary=0,
            )

        item = summary[department]
        item["employee_count"] += 1
        item["total_salary"] += salary
        item["min_salary"] = min(item["min_salary"], salary)
        item["max_salary"] = max(item["max_salary"], salary)

    for item in summary.values():
        item["average_salary"] = round(item["total_salary"] / item["employee_count"], 2)

    return summary
