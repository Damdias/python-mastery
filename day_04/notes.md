# Day 04: Order Transformer

## Task: Practical Engineering Task

### Business scenario

Assume an external e-commerce API returns nested order data. Your responsibility is to transform this response into a flat, normalized structure suitable for financial reporting, database ingestion or Pandas analysis.

### Sample data

```python
orders = [
    {
        "order_id": "O101",
        "status": "Completed",
        "customer": {"id": "C001", "name": "John"},
        "currency": "USD",
        "items": [
            {
                "sku": " kb-01 ",
                "quantity": 2,
                "unit_price_cents": 1200,
            },
            {
                "sku": "MS-02",
                "quantity": 1,
                "unit_price_cents": 800,
            },
        ],
    },
    {
        "order_id": "O102",
        "status": "Pending",
        "customer": {"id": "C002", "name": "Peter"},
        "currency": "USD",
        "items": [
            {
                "sku": "MN-03",
                "quantity": 1,
                "unit_price_cents": 25000,
            }
        ],
    },
    {
        "order_id": "O103",
        "status": "Completed",
        "customer": {"id": "C003", "name": "David"},
        "currency": "EUR",
        "items": [
            {
                "sku": "kb-01",
                "quantity": 3,
                "unit_price_cents": 1000,
            }
        ],
    },
    {
        "order_id": "O104",
        "status": "Completed",
        "customer": {"id": "C001", "name": "John"},
        "currency": "USD",
        "items": [],
    },
]
```

### Expected financial summary

| Currency | Revenue | Order lines |
| -------- | ------: | ----------: |
| USD      |  $32.00 |           2 |
| EUR      |  €30.00 |           1 |

Notice that currencies are aggregated separately. Combining different currencies without exchange-rate conversion would be incorrect.

### Implementation skeleton

```python
from collections.abc import Iterable
from typing import TypedDict


class Customer(TypedDict):
    id: str
    name: str


class OrderItem(TypedDict):
    sku: str
    quantity: int
    unit_price_cents: int


class Order(TypedDict):
    order_id: str
    status: str
    customer: Customer
    currency: str
    items: list[OrderItem]


class FlatOrderItem(TypedDict):
    order_id: str
    customer_id: str
    sku: str
    quantity: int
    unit_price_cents: int
    line_total_cents: int
    currency: str


class TransformationResult(TypedDict):
    rows: list[FlatOrderItem]
    unique_skus: list[str]
    revenue_by_currency: dict[str, int]


def transform_orders(
    orders: Iterable[Order],
) -> TransformationResult:
    # TODO: Filter and flatten completed orders

    # TODO: Extract unique normalized SKUs

    # TODO: Aggregate revenue by currency

    # TODO: Return the result

    ...
```

### Implementation requirements

- [ ] Process only Completed orders.
- [ ] Flatten nested order items.
- [ ] Normalize SKU using strip() and upper().
- [ ] Calculate quantity × unit_price_cents.
- [ ] Return unique SKUs in first-occurrence order.
- [ ] Aggregate revenue separately by currency.
- [ ] Support lists and generators.
- [ ] Traverse the original input only once.
- [ ] Do not mutate the original input.
- [ ] Use comprehensions where they improve readability.
- [ ] Handle empty inputs and orders without items.
- [ ] Use integer arithmetic for monetary values.

### Complexity requirements

Let:

- n = number of orders.
- m = total number of items in completed orders.
- k = number of unique SKUs.
- c = number of currencies.

| Measure               | Target          |
| --------------------- | --------------- |
| Expected time         | O(n + m)        |
| Space including output | O(m + k + c)   |

These targets assume bounded string lengths and ordinary hash-table performance.

You may traverse the transformed rows more than once, but you must not traverse the original input more than once because it may be a generator.

### Test cases

| Test scenario                | Expected result                |
| ---------------------------- | ------------------------------ |
| Original dataset             | 3 flat records                 |
| Pending orders               | Excluded                       |
| Duplicate SKUs               | Only one unique entry          |
| Lowercase and whitespace     | Normalized SKU                 |
| Multiple currencies          | Separate totals                |
| Empty input                  | Empty collections              |
| Completed order with no items | No records generated          |
| Generator input              | Same result as list input      |
| Input mutation check         | Original data unchanged        |

## Algorithm: Longest Substring Without Repeating Characters

Given a string `s`, return the length of its longest substring containing no repeated characters.

A substring must contain contiguous characters from the original string.

### Example 1

```python
s = "abcabcbb"
```

Output: `3`

The longest valid substring can be `"abc"`.

### Example 2

```python
s = "pwwkew"
```

Output: `3`

The substring `"wke"` is valid.

### Implementation skeleton

```python
def longest_unique_substring(s: str) -> int:
    # Your implementation

    ...
```

### Test cases

```python
assert longest_unique_substring("abcabcbb") == 3
assert longest_unique_substring("bbbbb") == 1
assert longest_unique_substring("pwwkew") == 3
assert longest_unique_substring("") == 0
assert longest_unique_substring("abcdef") == 6
assert longest_unique_substring("abba") == 2
assert longest_unique_substring("dvdf") == 3
assert longest_unique_substring("tmmzuxt") == 5
assert longest_unique_substring("a b a") == 3
```

### Constraints

Do not generate all possible substrings. Do not sort the input. Use a set or dictionary and maintain window boundaries.

| Measure         | Target       |
| --------------- | ------------ |
| Expected time   | O(n)         |
| Auxiliary space | O(min(n, σ)) |

σ = character alphabet size

### Algorithm hints

Do not implement both approaches initially. Start with the set-based sliding window.
