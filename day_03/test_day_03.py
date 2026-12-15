from collections.abc import Iterator
from copy import deepcopy
from typing import Literal

from task import DetectionResult, Document, detect_duplicates, normalize_content


def document(doc_id: int, content: str, tenant_id: str = "T001") -> Document:
    return {"id": doc_id, "tenant_id": tenant_id, "content": content}


def result(
    document_id: int,
    status: Literal["unique", "duplicate", "skipped"],
    original_id: int | None,
    tenant_id: str = "T001",
) -> DetectionResult:
    return {
        "document_id": document_id,
        "tenant_id": tenant_id,
        "status": status,
        "original_id": original_id,
    }


SAMPLE = [
    document(101, "Python is powerful"),
    document(102, "  Python is powerful  "),
    document(103, "Python is powerful", "T002"),
    document(104, "PYTHON IS POWERFUL"),
    document(105, "Python supports generators"),
    document(106, "Python  is powerful", "T002"),
    document(107, "Python supports generators"),
]


def test_sample_data() -> None:
    assert list(detect_duplicates(SAMPLE)) == [
        result(101, "unique", 101),
        result(102, "duplicate", 101),
        result(103, "unique", 103, "T002"),
        result(104, "duplicate", 101),
        result(105, "unique", 105),
        result(106, "duplicate", 103, "T002"),
        result(107, "duplicate", 105),
    ]


def test_normalize_content_casefolds_and_collapses_whitespace() -> None:
    assert normalize_content("  Python \t IS\n\npowerful  ") == "python is powerful"
    assert normalize_content("Straße") == "strasse"


def test_same_tenant_and_content_is_duplicate() -> None:
    documents = [document(1, "Python"), document(2, "Python")]

    assert list(detect_duplicates(documents)) == [
        result(1, "unique", 1),
        result(2, "duplicate", 1),
    ]


def test_same_content_for_different_tenant_is_unique() -> None:
    documents = [document(1, "Python"), document(2, "Python", "T002")]

    assert list(detect_duplicates(documents)) == [
        result(1, "unique", 1),
        result(2, "unique", 2, "T002"),
    ]


def test_different_capitalization_is_duplicate() -> None:
    documents = [document(1, "Python"), document(2, "PYTHON")]

    assert list(detect_duplicates(documents))[1] == result(2, "duplicate", 1)


def test_additional_whitespace_is_duplicate() -> None:
    documents = [
        document(1, "Python is powerful"),
        document(2, "  Python \t is\n powerful  "),
    ]

    assert list(detect_duplicates(documents))[1] == result(2, "duplicate", 1)


def test_empty_and_whitespace_only_content_is_skipped() -> None:
    documents = [document(1, ""), document(2, "  \t\n "), document(3, "")]

    assert list(detect_duplicates(documents)) == [
        result(1, "skipped", None),
        result(2, "skipped", None),
        result(3, "skipped", None),
    ]


def test_empty_iterable_yields_no_results() -> None:
    assert list(detect_duplicates([])) == []


def test_generator_input_matches_list_input() -> None:
    stream = (item for item in SAMPLE)

    assert list(detect_duplicates(stream)) == list(detect_duplicates(SAMPLE))


def test_repeated_duplicates_reference_first_document() -> None:
    documents = [document(1, "Python"), document(2, "Python"), document(3, "Python")]

    assert list(detect_duplicates(documents)) == [
        result(1, "unique", 1),
        result(2, "duplicate", 1),
        result(3, "duplicate", 1),
    ]


def test_input_is_iterated_only_once() -> None:
    class CountingDocuments:
        iterations = 0

        def __iter__(self) -> Iterator[Document]:
            self.iterations += 1
            return iter(SAMPLE)

    documents = CountingDocuments()
    list(detect_duplicates(documents))

    assert documents.iterations == 1


def test_results_are_yielded_lazily() -> None:
    consumed: list[int] = []

    def stream() -> Iterator[Document]:
        for item in SAMPLE:
            consumed.append(item["id"])
            yield item

    results = detect_duplicates(stream())
    assert consumed == []

    assert next(results) == result(101, "unique", 101)
    assert consumed == [101]


def test_input_documents_are_not_mutated() -> None:
    documents = deepcopy(SAMPLE)

    list(detect_duplicates(documents))

    assert documents == SAMPLE


# =============================================================================
# Algorithm tests
# Finish the task first, then uncomment the block below (select it, Cmd+/).
# =============================================================================

# from algorithm import longest_consecutive
#
#
# def test_longest_consecutive_example() -> None:
#     assert longest_consecutive([100, 4, 200, 1, 3, 2]) == 4
#
#
# def test_longest_consecutive_with_repeated_value() -> None:
#     assert longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9
#
#
# def test_longest_consecutive_empty_list() -> None:
#     assert longest_consecutive([]) == 0
#
#
# def test_longest_consecutive_single_number() -> None:
#     assert longest_consecutive([5]) == 1
#
#
# def test_longest_consecutive_all_duplicates() -> None:
#     assert longest_consecutive([1, 1, 1]) == 1
#
#
# def test_longest_consecutive_negative_numbers() -> None:
#     assert longest_consecutive([-3, -2, -1, 0, 1]) == 5
#
#
# def test_longest_consecutive_no_adjacent_values() -> None:
#     assert longest_consecutive([10, 20, 30]) == 1
#
#
# def test_longest_consecutive_picks_longest_sequence() -> None:
#     assert longest_consecutive([1, 2, 3, 10, 11, 12, 13]) == 4
#
#
# def test_longest_consecutive_does_not_modify_input() -> None:
#     numbers = [100, 4, 200, 1, 3, 2]
#
#     longest_consecutive(numbers)
#
#     assert numbers == [100, 4, 200, 1, 3, 2]
