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

    if batch_size < 1:
        raise ValueError("Batch size can't be zero or negative")

    filter_list = (
        transaction
        for transaction in transactions
        if transaction["status"] == "Completed"
    )

    temp_tups = []
    iterate_count = 0
    while record := next(filter_list, False):
        temp_tups.append(record)
        iterate_count += 1
        if iterate_count == batch_size:
            iterate_count = 0
            yield tuple(
                (transaction["id"], transaction["account"], transaction["amount"])
                for transaction in temp_tups
            )
            temp_tups.clear()

    if temp_tups:
        yield tuple(
            (transaction["id"], transaction["account"], transaction["amount"])
            for transaction in temp_tups
        )
    return []
