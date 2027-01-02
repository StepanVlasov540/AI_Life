from functools import wraps
from typing import Callable, Any

from scripts.python_core.day_02_arguments import calculate_total, sum_numbers, greet_user
from scripts.python_core.day_02_text_pipeline import process_text, strip_text, replace_tabs, normalize_spaces, \
    normalize_newlines

processors_list: list[Callable[[str], str]] = [
    strip_text,
    replace_tabs,
    normalize_spaces,
    normalize_newlines
]


def create_logged_function(
    func: Callable[..., Any]
) -> Callable[..., Any]:
    if not callable(func):
        raise TypeError("Expected func")

    counter = 0

    @wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        nonlocal counter
        counter += 1
        print(f"Function: {getattr(func, "__name__", "unknown")}, \nnumber call: {counter}")
        result = func(*args, **kwargs)
        print(f"result - {result}\n")

        return result

    return wrapper


if __name__ == "__main__":

    logged_total = create_logged_function(calculate_total)
    logged_greet = create_logged_function(greet_user)
    logged_sum = create_logged_function(sum_numbers)

    assert logged_total(100, 3) == 300

    assert logged_total(100, 3, discount=10) == 270

    assert logged_greet("Степан") == "Привет, Степан!"

    assert logged_sum(1, 2, 3, 4) == 10

    assert logged_total(price=200, quantity=2) == 400

    logged_process_text = create_logged_function(process_text)
    result = logged_process_text(
        "   Hello      Python    ",
        processors_list
    )
    assert result == "Hello Python"