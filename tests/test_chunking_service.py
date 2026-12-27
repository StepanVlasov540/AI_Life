import pytest
from app.services.chunking_service import split_text

@pytest.mark.parametrize(
    "text, chunk_size, overlap, expected",
    [
        ("Python", 10, 2, ["Python"]),
        ("ABCDEFGHIJKL", 4, 0, ["ABCD", "EFGH", "IJKL"]),
        ("ABCDEFGHIJ", 4, 2, ["ABCD", "CDEF", "EFGH", "GHIJ"]),
        ("ABCD",4,2, ["ABCD"]),
        ("", 4, 2, 	[]),
        ("ABCDE", 4, 0, ["ABCD", "E"]),
        ("АБВГДЕ", 3, 1, ["АБВ", "ВГД", "ДЕ"])
    ],
    ids=[
        "short_text",
        "without_overlap",
        "with_overlap",
        "exact_chunk_size",
        "empty_text",
        "incomplete_last_chunk",
        "cyrillic_text"
    ]
)
def test_split_text(text, chunk_size, overlap, expected):
    result = split_text(text=text, chunk_size=chunk_size, overlap=overlap)

    assert result == expected