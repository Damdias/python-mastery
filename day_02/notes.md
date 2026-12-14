# Memory-Efficient Financial Transaction Processor

## Task

Difficulty: Intermediate · Streaming · Batch processing

### Business scenario

You are developing a financial transaction ingestion service.

The application receives millions of transactions from an external system. Instead of loading all transactions into memory, you need to normalize completed transactions and deliver them to a database writer in fixed-size batches.

1. **Transaction stream**: Potentially millions of records
2. **Filter completed transactions**: Ignore pending and failed transactions
3. **Normalize records**: Convert dictionaries into immutable tuples
4. **Batch processor**: Maintain a bounded list of records
5. **Downstream database writer**: Consume one batch at a time

### Input dataset

```python
transactions = [
    {"id": 101, "account": "A001", "amount": 5000, "status": "Completed"},
    {"id": 102, "account": "A002", "amount": 3000, "status": "Pending"},
    {"id": 103, "account": "A001", "amount": 2000, "status": "Completed"},
    {"id": 104, "account": "A003", "amount": 8000, "status": "Failed"},
    {"id": 105, "account": "A002", "amount": 4000, "status": "Completed"},
    {"id": 106, "account": "A003", "amount": 6000, "status": "Completed"},
    {"id": 107, "account": "A001", "amount": 1000, "status": "Completed"},
]
```

For this exercise, assume that monetary amounts are integer minor units (such as cents), not floating-point values, and that all input records are structurally valid.

### Business requirements

Process only completed transactions. Convert each accepted record into the following tuple format:

```python
(transaction_id, account, amount)
```

Return batches lazily using a generator. Each batch must be a tuple containing transaction tuples. The final batch may contain fewer records than the specified batch size.

### Expected output

```python
for batch in process_transactions(transactions, batch_size=2):
    print(batch)
```

```text
((101, "A001", 5000), (103, "A001", 2000))
((105, "A002", 4000), (106, "A003", 6000))
((107, "A001", 1000),)
```

### Interactive example

Batch size

Incoming transactions: 101, 102, 103, 104, 105, 106, 107

**Batch 1** (2 records)

```python
(101, "A001", 5000)
(103, "A001", 2000)
```

**Batch 2** (2 records)

```python
(105, "A002", 4000)
(106, "A003", 6000)
```

**Batch 3** (1 records)

```python
(107, "A001", 1000)
```

- Accepted: 5
- Rejected: 2
- Batches: 3

### Implementation skeleton

Create `day_02/task.py`.

```python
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
    # Your implementation
    ...
```

### Technical constraints

#### Implementation checklist

- [ ] Support both list and generator inputs.
- [ ] Traverse the original iterable only once.
- [ ] Do not modify the original transactions.
- [ ] Do not store all completed transactions in memory.
- [ ] Use a list as the temporary batch buffer.
- [ ] Yield any remaining records at the end.
- [ ] Raise ValueError for batch_size <= 0.
- [ ] Preserve the original transaction order.
- [ ] Do not yield empty batches.

#### Target complexity

- Time complexity: O(n), where n = total transactions
- Auxiliary space: O(b), where b = batch size

The space target applies to the processor itself, assuming the caller consumes batches without retaining all previous batches.

### Test cases

| Scenario                       | Expected behaviour        |
| ------------------------------ | ------------------------- |
| Original dataset, batch size 2 | Three batches: 2, 2, 1    |
| Batch size 1                   | Five individual batches   |
| Batch size 100                 | One batch of five records |
| Empty input                    | No batches                |
| All transactions failed        | No batches                |
| Generator input                | Same output as list input |
| Exactly divisible batch size   | No additional empty batch |
| Batch size 0                   | ValueError                |
| Negative batch size            | ValueError                |

Example verification:

```python
result = list(process_transactions(transactions, 2))
assert result == [
    ((101, "A001", 5000), (103, "A001", 2000)),
    ((105, "A002", 4000), (106, "A003", 6000)),
    ((107, "A001", 1000),),
]
```

### Expert design questions

When you submit your implementation, explain:

1. Why did we choose a list for the temporary buffer?
2. Why do we convert the batch into a tuple before yielding it?
3. Why is this implementation suitable for processing 10 million transactions?
4. What happens to memory consumption if the caller converts the entire generator into a list?

This task is directly applicable to batch embedding generation, vector database ingestion and large-scale RAG document processing.

## Algorithm challenge

### Two Sum

Easy

Arrays · Hash tables · Interview preparation

Given a list of integers and a target integer, return the indices of two distinct elements whose sum equals the target.

### Example

```python
numbers = [2, 7, 11, 15]
target = 9
```

Expected result

```python
(0, 1)
```

### Function skeleton

Create `day_02/algorithm.py`.

```python
def two_sum(
    numbers: list[int],
    target: int,
) -> tuple[int, int] | None:
    # Your implementation
    ...
```

### Test cases

```python
assert two_sum([2, 7, 11, 15], 9) == (0, 1)
assert two_sum([3, 2, 4], 6) == (1, 2)
assert two_sum([3, 3], 6) == (0, 1)
assert two_sum([-3, 4, 3, 90], 0) == (0, 2)
assert two_sum([1, 2, 3], 100) is None
assert two_sum([], 10) is None
assert two_sum([5], 10) is None
assert two_sum([0, 4, 3, 0], 0) == (0, 3)
```

### Technical requirements

- Do not use nested loops.
- Do not sort or modify the original list.
- Support duplicate numbers and negative numbers.
- Do not use the same element twice.
- Return indices in ascending order.
- If multiple valid pairs exist, return any valid pair.
