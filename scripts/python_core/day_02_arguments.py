from typing import Callable, Any

import pytest

from scripts.python_core.day_02_text_pipeline import process_text, strip_text, normalize_spaces

processors_list: list[Callable[[str], str]] = [
    strip_text,
    normalize_spaces,
]

def calculate_total(
    price: float,
    quantity: int,
    *,
    discount: float = 0
) -> float:
    return price * quantity - (price * discount / 100 * quantity)

def greet_user(
    username: str,
    language: str = "ru"
) -> str:
    if language == "ru":
        return f"Привет, {username}!"

    elif language == "en":
        return f"Hello, {username}!"

    raise ValueError("Неизвестный язык (ru, en)")


def sum_numbers(*args: int) -> int:
    return sum(args)


def execute_function(
    func: Callable[..., Any],
    *args: Any,
    **kwargs: Any
) -> Any:
    if not callable(func):
        raise TypeError(f"Expected callable, got {type(func)}")

    print(getattr(func, "__name__", repr(func)))
    print(args)
    print(kwargs)
    return func(*args, **kwargs)


if __name__ == "__main__":
    assert calculate_total(100, 3, discount=10) == 270

    assert sum_numbers(1, 2, 3, 4, 5, 6) == 21

    assert execute_function(calculate_total, 100, 3) == 300

    assert execute_function(
        calculate_total,
        100,
        3,
        discount=10
    ) == 270

    assert execute_function(
        calculate_total,
        price=200,
        quantity=2,
        discount=25
    ) == 300

    assert execute_function(
        greet_user,
        "Степан"
    ) == "Привет, Степан!"

    assert execute_function(
        greet_user,
        username="Stepan",
        language="en"
    ) == "Hello, Stepan!"

    assert execute_function(sum_numbers, 1, 2, 3, 4, 5) == 15

    assert execute_function(sum_numbers) == 0

    with pytest.raises(TypeError):
        execute_function(1, 2, num = "12")

    with pytest.raises(ValueError):
        execute_function(greet_user, username="asdasd", language="as")

    assert execute_function(process_text, "    Привет      мир    ", processors_list) == "Привет мир"
    assert execute_function(process_text, text="    Привет      мир    ", processors=processors_list) == "Привет мир"
    assert execute_function(process_text, "    Привет      мир    ", processors=processors_list) == "Привет мир"