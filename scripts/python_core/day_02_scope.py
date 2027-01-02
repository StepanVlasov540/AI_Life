import pytest
from typing import TypedDict, Callable, Any


class Document(TypedDict):
    id: int
    status: str
    chunks: int

documents_list = [
    {"id": 1, "status": "ready", "chunks": 10},
    {"id": 2, "status": "failed", "chunks": 0},
    {"id": 3, "status": "ready", "chunks": 25},
    {"id": 4, "status": "ready", "chunks": 15},
    {"id": 5, "status": "failed", "chunks": 0},
]


def analyze_documents(documents: list[Document]) -> dict[str, int | list]:
    ready_count = 0
    failed_count = 0
    total_chunks = 0
    failed_ids = []

    def handle_ready(doc: Document) -> None:
        nonlocal ready_count, total_chunks
        ready_count += 1
        total_chunks += doc["chunks"]

    def handle_failed(doc: Document) -> None:
        nonlocal failed_count
        failed_count += 1
        failed_ids.append(doc["id"])

    processors = {
        "ready" : handle_ready,
        "failed" : handle_failed
    }

    for document in documents:
        doc_status = document.get("status")
        if doc_status in processors:
            processors[doc_status](document)
        else:
            raise ValueError(f"Unknown status: {doc_status}")

    return {
        "ready_count": ready_count,
        "failed_count": failed_count,
        "total_chunks": total_chunks,
        "failed_ids": failed_ids
    }

if __name__ == "__main__":


    assert analyze_documents(documents_list) == {'ready_count': 3, 'failed_count': 2, 'total_chunks': 50, 'failed_ids': [2, 5]}

    empty_doc_list =[]

    assert analyze_documents(empty_doc_list) == {'ready_count': 0, 'failed_count': 0, 'total_chunks': 0, 'failed_ids': []}

    ready_documents = [
        {"id": 1, "status": "ready", "chunks": 10},
        {"id": 3, "status": "ready", "chunks": 25},
        {"id": 4, "status": "ready", "chunks": 15},
    ]

    assert analyze_documents(ready_documents) == {'ready_count': 3, 'failed_count': 0, 'total_chunks': 50, 'failed_ids': []}

    failed_documents = [
        {"id": 1, "status": "failed", "chunks": 10},
        {"id": 2, "status": "failed", "chunks": 0},
        {"id": 3, "status": "failed", "chunks": 25},
        {"id": 5, "status": "failed", "chunks": 0},
    ]

    assert analyze_documents(failed_documents) == {'ready_count': 0, 'failed_count': 4, 'total_chunks': 0, 'failed_ids': [1, 2, 3, 5]}
    assert analyze_documents(failed_documents) == {'ready_count': 0, 'failed_count': 4, 'total_chunks': 0, 'failed_ids': [1, 2, 3, 5]}

    value_error_document = [
        {"id": 1, "status": "stepa", "chunks": 10},
    ]

    with pytest.raises(ValueError):
        analyze_documents(value_error_document)


    """counted_strip = create_counted_processor(strip_text)
    
    assert counted_strip("  Hello  ") == "Hello"
    assert counted_strip("  Python  ") == "Python"
    assert counted_strip("  FastAPI  ") == "FastAPI"
    """