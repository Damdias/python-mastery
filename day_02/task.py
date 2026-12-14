from collections.abc import Iterable, Iterator
from typing import TypedDict


class Transaction(TypedDict):
    id: int
    account: str
    amount: int
    status: str


TransactionRecord = tuple[int, str, int]

TransactionBatch = tuple[TransactionRecord, ...]


def process_transactions(
    transactions: Iterable[Transaction],
    batch_size: int = 100,
) -> Iterator[TransactionBatch]:

    if batch_size <= 0:
        raise ValueError("Batch size must be positive")

    buffer: list[TransactionRecord] = []

    for transaction in transactions:
        if transaction["status"] != "Completed":
            continue

        buffer.append(
            (transaction["id"], transaction["account"], transaction["amount"])
        )
        if len(buffer) == batch_size:
            yield tuple(buffer)
            buffer.clear()
    if buffer:
        yield tuple(buffer)
