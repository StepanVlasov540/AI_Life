import re
from collections.abc import Callable

import pytest

def strip_text(content: str) -> str:
    return content.strip()


def replace_tabs(content: str) -> str:
    return content.replace("\t", " ")


def normalize_spaces(content: str) -> str:
    return re.sub(r" {2,}", " ", content)


def normalize_newlines(content: str) -> str:
    return re.sub(r"\n{3,}", "\n\n", content)

processors_list: list[Callable[[str], str]] = [
    strip_text,
    replace_tabs,
    normalize_spaces,
    normalize_newlines
]

def process_text(
    text: str,
    processors: list[Callable[[str], str]]
) -> str:

    content_text = text

    for processor in processors:
        if not callable(processor):
            raise TypeError(
                f"Expected callable, got {type(processor).__name__}"
            )
        print(getattr(processor, "__name__", "Another type"))
        content_text = processor(content_text)

    return content_text

if __name__ == "__main__":
    default_text = "   Python\t\tis    great\n\n\n\nFastAPI   is   cool   "
    assert process_text(default_text, processors_list) == (
        "Python is great\n\nFastAPI is cool"
    )

    big_space = "      фыф    фыфыы      "
    assert process_text(big_space, processors_list) == "фыф фыфыы"

    processors_list2 = []
    assert process_text(default_text, processors_list2) == default_text

    check_strip_text = "           zxczxczxc asdasdasd qweqweqwe rrtyrtyrtyr \n\nasasdasdasd "
    assert process_text(check_strip_text, processors_list) == "zxczxczxc asdasdasd qweqweqwe rrtyrtyrtyr \n\nasasdasdasd"

    processors_list3 = [
        strip_text
    ]
    assert process_text(check_strip_text, processors_list3) == "zxczxczxc asdasdasd qweqweqwe rrtyrtyrtyr \n\nasasdasdasd"

    processors_list4: list[Callable[[str], str]] = [
        strip_text,
        3,
        normalize_spaces,
        normalize_newlines
    ]

    with pytest.raises(TypeError):
        process_text(check_strip_text, processors_list4)

    text3 = "asdasdasd\n asdadasdasd\n asdasdasdasdeqweqwe\n qweqweqweqwe\n qweqweqwe\n qweqdafgds\nфывфыв"
    assert process_text(text3, processors_list) == text3

    text4 = "    Hello    Stepan, password: 12345    "
