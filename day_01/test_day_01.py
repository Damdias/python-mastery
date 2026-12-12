from algorithm import first_unique_char
from task import Employee, aggregate_employees


def employee(
    emp_id: int, department: str, salary: int, active: bool = True
) -> Employee:
    return {
        "id": emp_id,
        "department": department,
        "salary": salary,
        "active": active,
    }


SAMPLE = [
    employee(1, "IT", 8000),
    employee(2, "HR", 5000),
    employee(3, "IT", 6000),
    employee(4, "HR", 4000, active=False),
    employee(5, "Finance", 7000),
    employee(6, "IT", 9000),
    employee(7, "Finance", 3000),
]


def test_sample_data() -> None:
    print(SAMPLE)
    assert aggregate_employees(SAMPLE) == {
        "IT": {
            "employee_count": 3,
            "total_salary": 23000,
            "average_salary": 7666.67,
            "min_salary": 6000,
            "max_salary": 9000,
        },
        "HR": {
            "employee_count": 1,
            "total_salary": 5000,
            "average_salary": 5000.0,
            "min_salary": 5000,
            "max_salary": 5000,
        },
        "Finance": {
            "employee_count": 2,
            "total_salary": 10000,
            "average_salary": 5000.0,
            "min_salary": 3000,
            "max_salary": 7000,
        },
    }


def test_empty_input() -> None:
    assert aggregate_employees([]) == {}


def test_all_employees_inactive() -> None:
    employees = [
        employee(1, "IT", 8000, active=False),
        employee(2, "HR", 5000, active=False),
    ]

    assert aggregate_employees(employees) == {}


def test_single_employee() -> None:
    summary = aggregate_employees([employee(1, "IT", 8000)])["IT"]

    assert summary["min_salary"] == 8000
    assert summary["max_salary"] == 8000
    assert summary["average_salary"] == 8000


def test_zero_salary() -> None:
    employees = [employee(1, "IT", 0), employee(2, "IT", 1000)]

    assert aggregate_employees(employees) == {
        "IT": {
            "employee_count": 2,
            "total_salary": 1000,
            "average_salary": 500.0,
            "min_salary": 0,
            "max_salary": 1000,
        }
    }


def test_generator_input_matches_list_input() -> None:
    stream = (item for item in SAMPLE)

    assert aggregate_employees(stream) == aggregate_employees(SAMPLE)


def test_departments_are_aggregated_independently() -> None:
    it = [employee(1, "IT", 8000), employee(3, "IT", 6000)]
    hr = [employee(2, "HR", 5000)]

    combined = aggregate_employees([it[0], hr[0], it[1]])

    assert combined == aggregate_employees(it) | aggregate_employees(hr)


def test_first_unique_char():
    assert first_unique_char("swiss") == "w"
    assert first_unique_char("leetcode") == "l"
    assert first_unique_char("aabbcc") is None
    assert first_unique_char("") is None
    assert first_unique_char("a") == "a"
    assert first_unique_char("aabbcdd") == "c"
    assert first_unique_char("aA") == "a"
