# Day 01: Employee Salary Aggregator

You have previously implemented a basic employee salary aggregator using `defaultdict`. Today, we will make the problem more challenging by supporting streaming input, filtering and additional aggregation metrics.

## Today's task

Implement `aggregate_employees` to summarize salaries by department.

## Sample data

```python
employees = [
    {"id": 1, "department": "IT", "salary": 8000, "active": True},
    {"id": 2, "department": "HR", "salary": 5000, "active": True},
    {"id": 3, "department": "IT", "salary": 6000, "active": True},
    {"id": 4, "department": "HR", "salary": 4000, "active": False},
    {"id": 5, "department": "Finance", "salary": 7000, "active": True},
    {"id": 6, "department": "IT", "salary": 9000, "active": True},
    {"id": 7, "department": "Finance", "salary": 3000, "active": True},
]
```

## Business requirements

For each department, calculate the following metrics using **only active employees**:

- Employee count
- Total salary
- Average salary
- Minimum salary
- Maximum salary

Round the average to two decimal places. Assume valid employee records with non-negative integer salaries.

## Expected output

| Department | Count | Total | Average |  Min |  Max |
| ---------- | ----: | ----: | ------: | ---: | ---: |
| IT         |     3 | 23000 | 7666.67 | 6000 | 9000 |
| HR         |     1 |  5000 |    5000 | 5000 | 5000 |
| Finance    |     2 | 10000 |    5000 | 3000 | 7000 |

## Test scenarios

| Scenario               | Expected behaviour             |
| ---------------------- | ------------------------------ |
| Empty input            | Empty dictionary               |
| All employees inactive | Empty dictionary               |
| Single employee        | Min, max and average are equal |
| Zero salary            | Valid salary                   |
| Generator input        | Same result as list input      |
| Multiple departments   | Independent aggregation        |

## Implementation skeleton

```python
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
    # Your implementation
    ...
```
