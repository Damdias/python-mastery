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
    complete_orders = (
        (order, item)
        for order in orders
        if order["status"] == "Completed"
        for item in order["items"]
    )
    result: TransformationResult = {
        "revenue_by_currency": {},
        "rows": [],
        "unique_skus": [],
    }
    unique_skus: dict[str, None] = {}
    # TODO: Aggregate revenue by currency
    for order, item in complete_orders:
        # TODO: Extract unique normalized SKUs
        sku = item["sku"].strip().upper()
        unique_skus[sku] = None
        row: FlatOrderItem = {
            "order_id": order["order_id"],
            "customer_id": order["customer"]["id"],
            "sku": sku,
            "quantity": item["quantity"],
            "unit_price_cents": item["unit_price_cents"],
            "line_total_cents": item["quantity"] * item["unit_price_cents"],
            "currency": order["currency"],
        }
        result["rows"].append(row)
        result["revenue_by_currency"][order["currency"]] = (
            result["revenue_by_currency"].get(order["currency"], 0)
            + row["line_total_cents"]
        )

    result["unique_skus"] = list(unique_skus)
    # TODO: Return the result

    return result
