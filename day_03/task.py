from collections.abc import Iterable, Iterator
from typing import Literal, TypedDict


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
    return " ".join(content.split()).casefold()


def detect_duplicates(
    documents: Iterable[Document],
) -> Iterator[DetectionResult]:
    first_ids: dict[tuple[str, str], int] = {}
    for document in documents:
        document_id = document["id"]
        tenant_id = document["tenant_id"]
        normalized = normalize_content(document["content"])
        status: Literal["unique", "duplicate", "skipped"]
        if not normalized:
            status = "skipped"
            original_id = None
        else:
            key = (tenant_id, normalized)
            original_id = first_ids.get(key)
            if original_id is None:
                first_ids[key] = document_id
                original_id = document_id
                status = "unique"
            else:
                status = "duplicate"

        yield {
            "document_id": document_id,
            "tenant_id": tenant_id,
            "status": status,
            "original_id": original_id,
        }
