from collections.abc import Iterator
from copy import deepcopy

from task import Order, OrderItem, transform_orders


def item(sku: str, quantity: int, unit_price_cents: int) -> OrderItem:
    return {"sku": sku, "quantity": quantity, "unit_price_cents": unit_price_cents}


def order(
    order_id: str,
    customer_id: str,
    currency: str,
    items: list[OrderItem],
    status: str = "Completed",
) -> Order:
    return {
        "order_id": order_id,
        "status": status,
        "customer": {"id": customer_id, "name": "Name"},
        "currency": currency,
        "items": items,
    }


SAMPLE: list[Order] = [
    {
        "order_id": "O101",
        "status": "Completed",
        "customer": {"id": "C001", "name": "John"},
        "currency": "USD",
        "items": [
            item(" kb-01 ", 2, 1200),
            item("MS-02", 1, 800),
        ],
    },
    {
        "order_id": "O102",
        "status": "Pending",
        "customer": {"id": "C002", "name": "Peter"},
        "currency": "USD",
        "items": [item("MN-03", 1, 25000)],
    },
    {
        "order_id": "O103",
        "status": "Completed",
        "customer": {"id": "C003", "name": "David"},
        "currency": "EUR",
        "items": [item("kb-01", 3, 1000)],
    },
    {
        "order_id": "O104",
        "status": "Completed",
        "customer": {"id": "C001", "name": "John"},
        "currency": "USD",
        "items": [],
    },
]


def test_sample_data() -> None:
    assert transform_orders(SAMPLE) == {
        "rows": [
            {
                "order_id": "O101",
                "customer_id": "C001",
                "sku": "KB-01",
                "quantity": 2,
                "unit_price_cents": 1200,
                "line_total_cents": 2400,
                "currency": "USD",
            },
            {
                "order_id": "O101",
                "customer_id": "C001",
                "sku": "MS-02",
                "quantity": 1,
                "unit_price_cents": 800,
                "line_total_cents": 800,
                "currency": "USD",
            },
            {
                "order_id": "O103",
                "customer_id": "C003",
                "sku": "KB-01",
                "quantity": 3,
                "unit_price_cents": 1000,
                "line_total_cents": 3000,
                "currency": "EUR",
            },
        ],
        "unique_skus": ["KB-01", "MS-02"],
        "revenue_by_currency": {"USD": 3200, "EUR": 3000},
    }


def test_original_dataset_gives_three_rows() -> None:
    assert len(transform_orders(SAMPLE)["rows"]) == 3


def test_pending_orders_are_excluded() -> None:
    orders = [order("O1", "C1", "USD", [item("A", 1, 100)], status="Pending")]
    assert transform_orders(orders) == {
        "rows": [],
        "unique_skus": [],
        "revenue_by_currency": {},
    }


def test_duplicate_skus_give_one_unique_entry() -> None:
    orders = [
        order("O1", "C1", "USD", [item("A", 1, 100), item("A", 2, 100)]),
        order("O2", "C2", "USD", [item("A", 1, 100)]),
    ]
    assert transform_orders(orders)["unique_skus"] == ["A"]


def test_duplicate_skus_keep_every_row_and_revenue() -> None:
    # Uniqueness applies only to the unique_skus list, never to rows or revenue.
    orders = [
        order("O1", "C1", "USD", [item("A", 1, 100), item("A", 2, 100)]),
        order("O2", "C2", "USD", [item("A", 1, 100)]),
    ]
    result = transform_orders(orders)
    assert [r["order_id"] for r in result["rows"]] == ["O1", "O1", "O2"]
    assert result["revenue_by_currency"] == {"USD": 400}


def test_same_sku_in_different_currencies_is_listed_once() -> None:
    # unique_skus is global: not keyed by currency.
    orders = [
        order("O1", "C1", "USD", [item("A", 1, 100)]),
        order("O2", "C2", "EUR", [item("A", 1, 200)]),
        order("O3", "C3", "EUR", [item("B", 1, 300)]),
    ]
    result = transform_orders(orders)
    assert result["unique_skus"] == ["A", "B"]
    assert len(result["rows"]) == 3
    assert result["revenue_by_currency"] == {"USD": 100, "EUR": 500}


def test_unique_skus_keep_first_occurrence_order() -> None:
    orders = [
        order("O1", "C1", "USD", [item("B", 1, 100), item("A", 1, 100)]),
        order("O2", "C2", "USD", [item("C", 1, 100), item("B", 1, 100)]),
    ]
    assert transform_orders(orders)["unique_skus"] == ["B", "A", "C"]


def test_sku_is_stripped_and_uppercased() -> None:
    orders = [order("O1", "C1", "USD", [item("  ab-1\t", 1, 100)])]
    result = transform_orders(orders)
    assert result["rows"][0]["sku"] == "AB-1"
    assert result["unique_skus"] == ["AB-1"]


def test_multiple_currencies_have_separate_totals() -> None:
    orders = [
        order("O1", "C1", "USD", [item("A", 2, 500)]),
        order("O2", "C2", "EUR", [item("A", 1, 700)]),
        order("O3", "C3", "USD", [item("B", 1, 300)]),
    ]
    assert transform_orders(orders)["revenue_by_currency"] == {
        "USD": 1300,
        "EUR": 700,
    }


def test_empty_input() -> None:
    assert transform_orders([]) == {
        "rows": [],
        "unique_skus": [],
        "revenue_by_currency": {},
    }


def test_completed_order_without_items_generates_no_rows() -> None:
    result = transform_orders([order("O1", "C1", "USD", [])])
    assert result["rows"] == []
    assert result["unique_skus"] == []
    assert result["revenue_by_currency"] == {}


def test_line_total_is_quantity_times_unit_price() -> None:
    result = transform_orders([order("O1", "C1", "USD", [item("A", 7, 125)])])
    assert result["rows"][0]["line_total_cents"] == 875
    assert isinstance(result["rows"][0]["line_total_cents"], int)


def test_generator_input_matches_list_input() -> None:
    def generate() -> Iterator[Order]:
        yield from SAMPLE

    assert transform_orders(generate()) == transform_orders(SAMPLE)


def test_input_is_not_mutated() -> None:
    orders = deepcopy(SAMPLE)
    transform_orders(orders)
    assert orders == SAMPLE


# =============================================================================
# Algorithm tests
# Finish the task first, then uncomment the block below (select it, Cmd+/).
# =============================================================================

# from algorithm import longest_unique_substring
#
#
# def test_longest_unique_substring_examples() -> None:
#     assert longest_unique_substring("abcabcbb") == 3
#     assert longest_unique_substring("pwwkew") == 3
#
#
# def test_longest_unique_substring_all_same() -> None:
#     assert longest_unique_substring("bbbbb") == 1
#
#
# def test_longest_unique_substring_empty() -> None:
#     assert longest_unique_substring("") == 0
#
#
# def test_longest_unique_substring_all_unique() -> None:
#     assert longest_unique_substring("abcdef") == 6
#
#
# def test_longest_unique_substring_repeat_inside_window() -> None:
#     assert longest_unique_substring("abba") == 2
#     assert longest_unique_substring("dvdf") == 3
#     assert longest_unique_substring("tmmzuxt") == 5
#
#
# def test_longest_unique_substring_with_spaces() -> None:
#     assert longest_unique_substring("a b a") == 3
