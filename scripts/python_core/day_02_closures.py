from typing import Callable, Any

import pytest

from scripts.python_core.day_02_text_pipeline import strip_text


def create_truncator(max_length: int) -> Callable[[str], str]:
    if max_length <= 0:
        raise ValueError

    def truncate(content: str) -> str:
        return content[:max_length]

    return truncate



def create_replacer(
    old: str,
    new: str
) -> Callable[[str], str]:
    if old == "":
        raise ValueError("old is empty")

    def replacer(content: str) -> str:
        return content.replace(old, new)

    return replacer

hide_password = create_replacer("12345", "***")
replace_name = create_replacer("Stepan", "User")

assert hide_password("Password: 12345") == "Password: ***"
assert replace_name("Hello Stepan") == "Hello User"


def create_counted_processor(
    processor: Callable[[str], str]
) -> Callable[[str], str]:
    counter_use = 0

    def wrapper(content: str) -> str:
        nonlocal counter_use

        counter_use += 1
        func_name = getattr(processor, "__name__", "unknown")
        print(f"Name func: {func_name}, called {counter_use} times")

        return processor(content)

    return wrapper

if __name__ == "__main__":
    counted_strip = create_counted_processor(strip_text)

    assert counted_strip("  Hello  ") == "Hello"
    assert counted_strip("  Python  ") == "Python"
    assert counted_strip("  FastAPI  ") == "FastAPI"

    first = create_counted_processor(strip_text)
    second = create_counted_processor(strip_text)

    print(first(" Hello ") +
    first(" World ") +
    second(" Python ") +
    first(" FastAPI ") +
    second(" Django "))

    with pytest.raises(ValueError):
        test = create_counted_processor(create_truncator(0))

    with pytest.raises(ValueError):
        test = create_counted_processor(create_truncator(-1))

    with pytest.raises(ValueError):
        test = create_counted_processor(create_replacer("", "qwe"))
        result = test("asasdasd")

    short = create_truncator(5)
    long = create_truncator(10)

    assert short("Hello World") == "Hello"
    assert short("Hello") == "Hello"
    assert long("Hello World") == "Hello Worl"
    assert short("Hi") == "Hi"
    assert short("") == ""

    with pytest.raises(ValueError):
        zero = create_truncator(0)

    with pytest.raises(ValueError):
        negative = create_truncator(-2)