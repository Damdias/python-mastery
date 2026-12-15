# Multi-Tenant Duplicate Document Detection Engine

Difficulty: Intermediate · Streaming · Hash tables · RAG ingestion

## Business scenario

Your enterprise RAG application receives thousands of documents from multiple customers.

Before generating embeddings, you must detect duplicate document content to avoid unnecessary processing, embedding costs and vector storage.

However, documents belonging to different tenants must be treated independently.

```text
Incoming document stream
Iterable containing documents from multiple tenants
Content normalization
Normalize case and whitespace
Tenant-specific duplicate lookup
Composite dictionary key
Classification
Identify original document or duplicate
Unique document
Continue to embedding
Duplicate document
Skip embedding
```

## Input dataset

```python
documents = [
    {
        "id": 101,
        "tenant_id": "T001",
        "content": "Python is powerful",
    },
    {
        "id": 102,
        "tenant_id": "T001",
        "content": "  Python is powerful  ",
    },
    {
        "id": 103,
        "tenant_id": "T002",
        "content": "Python is powerful",
    },
    {
        "id": 104,
        "tenant_id": "T001",
        "content": "PYTHON IS POWERFUL",
    },
    {
        "id": 105,
        "tenant_id": "T001",
        "content": "Python supports generators",
    },
    {
        "id": 106,
        "tenant_id": "T002",
        "content": "Python  is powerful",
    },
    {
        "id": 107,
        "tenant_id": "T001",
        "content": "Python supports generators",
    },
```

## Business requirements

For every document:
1. Normalize content using casefold() and collapse consecutive whitespace into a single space.
2. Ignore empty content after normalization.
3. Check whether identical normalized content has already appeared for the same tenant.
4. If unique, remember its document ID and yield a unique result.
5. If duplicated, yield a duplicate result containing the ID of the first matching document.
6. Preserve input order and yield results lazily.
For this exercise, normalization deliberately ignores case and whitespace differences. A real document system may need different rules depending on whether capitalization and formatting are meaningful.

## Expected output

| Document ID | Tenant | Status | Original ID |
| --- | --- | --- | --- |
| 101 | T001 | Unique | 101 |
| 102 | T001 | Duplicate | 101 |
| 103 | T002 | Unique | 103 |
| 104 | T001 | Duplicate | 101 |
| 105 | T001 | Unique | 105 |
| 106 | T002 | Duplicate | 103 |
| 107 | T001 | Duplicate | 105 |
| 108 | T001 | Skipped | None |

## Implementation skeleton

Create day_03/task.py.

```python
from collections.abc import Iterable, Iterator
from typing import TypedDict, Literal


class Document(TypedDict):
    id: int
    tenant_id: str
    content: str


class DetectionResult(TypedDict):
    document_id: int
    tenant_id: str
    status: Literal["unique", "duplicate", "skipped"]
    original_id: int | None


def normalize_content(content: str) -> str:
    # TODO: Normalize case and whitespace
    ...


def detect_duplicates(
    documents: Iterable[Document],
) -> Iterator[DetectionResult]:
    # TODO: Implement duplicate detection
    ...
```

## Technical constraints

### Implementation checklist

- [ ] Support list and generator inputs.
- [ ] Process the input iterable only once.
- [ ] Use a dictionary with a composite tuple key.
- [ ] Keep the first matching document ID.
- [ ] Isolate duplicate detection by tenant.
- [ ] Do not mutate input documents.
- [ ] Do not retain original document dictionaries.
- [ ] Yield each result immediately.
- [ ] Handle empty and whitespace-only content.
- [ ] Do not use external libraries.

## Target complexity

Unlike yesterday's transaction processor, exact duplicate detection must remember previously encountered unique content.

| Measurement | Target |
| --- | --- |
| Document traversals | One |
| Expected dictionary operations per document | O(1) |
| Expected time | O(n + L) |
| Retained state | O(k + U) |

Where:

- n is the number of documents.
- L is the total input content length.
- k is the number of unique tenant-content combinations.
- U is the total length of retained normalized content.

This assumes bounded-size tenant IDs and ordinary hash-table behaviour. There is also temporary memory proportional to the size of the current document during normalization.

Do not claim the memory complexity is O(1) simply because you use a generator. Remember yesterday's lesson: generators can retain growing internal state.

## Test scenarios

| Scenario | Expected behaviour |
| --- | --- |
| Same tenant and content | Duplicate |
| Different tenant, same content | Unique |
| Different capitalization | Duplicate |
| Additional whitespace | Duplicate |
| Empty content | Skipped |
| Empty iterable | No results |
| Generator input | Same result as list |
| Repeated duplicates | Always reference the first document |

## Algorithm Challenge

### Longest Consecutive Sequence

Medium

Hash tables · Sets · Sequence detection

Given an unsorted list of integers, return the length of the longest sequence of consecutive integer values.

The integers do not need to be adjacent in the original list.

### Example

```python
numbers = [100, 4, 200, 1, 3, 2]
```

```text
100  4  200  1  3  2

Longest consecutive sequence
1  2  3  4
```

Expected result

```text
4
```

### Function skeleton

```python
def longest_consecutive(numbers: list[int]) -> int:
    # Your implementation
    ...


assert longest_consecutive([100, 4, 200, 1, 3, 2]) == 4

assert longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9

assert longest_consecutive([]) == 0

assert longest_consecutive([5]) == 1

assert longest_consecutive([1, 1, 1]) == 1

assert longest_consecutive([-3, -2, -1, 0, 1]) == 5

assert longest_consecutive([10, 20, 30]) == 1

assert longest_consecutive([1, 2, 3, 10, 11, 12, 13]) == 4
```

### Technical requirements

- Do not sort the input.
- Do not modify the original list.
- Support negative numbers and duplicates.
- Use a hash-based data structure.
- Avoid repeatedly traversing the same consecutive sequence.

Expected time complexity: O(n)

Auxiliary space: O(n)
