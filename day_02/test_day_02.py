from collections.abc import Iterator

import pytest
from task import Transaction, process_transactions


def transaction(
    txn_id: int, account: str, amount: int, status: str = "Completed"
) -> Transaction:
    return {
        "id": txn_id,
        "account": account,
        "amount": amount,
        "status": status,
    }


def sample() -> list[Transaction]:
    return [
        transaction(101, "A001", 5000),
        transaction(102, "A002", 3000, status="Pending"),
        transaction(103, "A001", 2000),
        transaction(104, "A003", 8000, status="Failed"),
        transaction(105, "A002", 4000),
        transaction(106, "A003", 6000),
        transaction(107, "A001", 1000),
    ]


def test_sample_data_with_batch_size_two() -> None:
    assert list(process_transactions(sample(), 2)) == [
        ((101, "A001", 5000), (103, "A001", 2000)),
        ((105, "A002", 4000), (106, "A003", 6000)),
        ((107, "A001", 1000),),
    ]


def test_batch_size_one() -> None:
    assert list(process_transactions(sample(), 1)) == [
        ((101, "A001", 5000),),
        ((103, "A001", 2000),),
        ((105, "A002", 4000),),
        ((106, "A003", 6000),),
        ((107, "A001", 1000),),
    ]


def test_batch_size_larger_than_input() -> None:
    assert list(process_transactions(sample(), 100)) == [
        (
            (101, "A001", 5000),
            (103, "A001", 2000),
            (105, "A002", 4000),
            (106, "A003", 6000),
            (107, "A001", 1000),
        )
    ]


def test_default_batch_size_is_one_hundred() -> None:
    transactions = [transaction(i, "A001", 1000) for i in range(101)]

    batches = list(process_transactions(transactions))

    assert [len(batch) for batch in batches] == [100, 1]


def test_empty_input() -> None:
    assert list(process_transactions([], 2)) == []


def test_all_transactions_failed() -> None:
    transactions = [
        transaction(101, "A001", 5000, status="Failed"),
        transaction(102, "A002", 3000, status="Failed"),
    ]

    assert list(process_transactions(transactions, 2)) == []


def test_generator_input_matches_list_input() -> None:
    stream = (item for item in sample())

    assert list(process_transactions(stream, 2)) == list(
        process_transactions(sample(), 2)
    )


def test_exactly_divisible_batch_size_has_no_empty_batch() -> None:
    transactions = [transaction(i, "A001", 1000) for i in range(4)]

    batches = list(process_transactions(transactions, 2))

    assert [len(batch) for batch in batches] == [2, 2]


def test_zero_batch_size_raises() -> None:
    with pytest.raises(ValueError):
        list(process_transactions(sample(), 0))


def test_negative_batch_size_raises() -> None:
    with pytest.raises(ValueError):
        list(process_transactions(sample(), -1))


def test_batches_and_records_are_tuples() -> None:
    batches = list(process_transactions(sample(), 2))

    assert batches
    for batch in batches:
        assert isinstance(batch, tuple)
        assert all(isinstance(record, tuple) for record in batch)


def test_batches_are_produced_lazily() -> None:
    pulled: list[int] = []

    def stream() -> Iterator[Transaction]:
        for item in sample():
            pulled.append(item["id"])
            yield item

    batches = process_transactions(stream(), 2)
    assert pulled == []

    assert next(batches) == ((101, "A001", 5000), (103, "A001", 2000))
    assert pulled == [101, 102, 103]


def test_input_is_traversed_once() -> None:
    class CountingTransactions:
        iterations = 0

        def __iter__(self) -> Iterator[Transaction]:
            self.iterations += 1
            return iter(sample())

    transactions = CountingTransactions()

    list(process_transactions(transactions, 2))

    assert transactions.iterations == 1


def test_input_is_not_modified() -> None:
    transactions = sample()

    list(process_transactions(transactions, 2))

    assert transactions == sample()


# =============================================================================
# Algorithm tests
# Finish the task first, then uncomment the block below (select it, Cmd+/).
# =============================================================================

# from algorithm import two_sum
#
#
# def test_two_sum_finds_pair() -> None:
#     assert two_sum([2, 7, 11, 15], 9) == (0, 1)
#
#
# def test_two_sum_pair_after_first_index() -> None:
#     assert two_sum([3, 2, 4], 6) == (1, 2)
#
#
# def test_two_sum_duplicate_numbers() -> None:
#     assert two_sum([3, 3], 6) == (0, 1)
#
#
# def test_two_sum_negative_numbers() -> None:
#     assert two_sum([-3, 4, 3, 90], 0) == (0, 2)
#
#
# def test_two_sum_no_pair() -> None:
#     assert two_sum([1, 2, 3], 100) is None
#
#
# def test_two_sum_empty_list() -> None:
#     assert two_sum([], 10) is None
#
#
# def test_two_sum_single_element() -> None:
#     assert two_sum([5], 10) is None
#
#
# def test_two_sum_zero_target() -> None:
#     assert two_sum([0, 4, 3, 0], 0) == (0, 3)
#
#
# def test_two_sum_does_not_modify_input() -> None:
#     numbers = [3, 2, 4]
#
#     two_sum(numbers, 6)
#
#     assert numbers == [3, 2, 4]
