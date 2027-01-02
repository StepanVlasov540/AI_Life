from typing import Callable

from scripts.python_core.day_02_closures import create_counted_processor, create_replacer, create_truncator
from scripts.python_core.day_02_text_pipeline import strip_text, normalize_spaces, process_text

counted_strip = create_counted_processor(strip_text)
public_counted_strip = create_counted_processor(strip_text)
private_counted_strip = create_counted_processor(strip_text)
replace_name = create_replacer("Stepan", "User")
hide_password = create_replacer("12345", "***")
truncate_text = create_truncator(25)


processors: list[Callable[[str], str]] = [
    counted_strip,
    normalize_spaces,
    replace_name,
    hide_password,
    truncate_text
]

if __name__ == "__main__":

    text = "    Hello    Stepan, password: 12345    "
    result = process_text(text, processors)
    assert result == "Hello User, password: ***"

    name = "   Stepan   "
    assert process_text(name, processors) == "User"

    password = "12345"
    assert process_text(password, processors) == "***"

    empty = ""
    assert process_text(empty, processors) == ""

    check_split = "   Python   Backend   "
    assert process_text(check_split, processors) == "Python Backend"

    long_text = "abcdefghijklmnopqrstuvwxyz"
    assert process_text(long_text, processors) == "abcdefghijklmnopqrstuvwxy"


    public_processors: list[Callable[[str], str]] = [
        public_counted_strip,
        normalize_spaces,
        replace_name,
        hide_password,
        truncate_text
    ]

    private_processors: list[Callable[[str], str]] = [
        private_counted_strip,
        normalize_spaces,

    ]

    test_text = "    Hello    Stepan, password: 12345    "

    assert process_text(test_text, private_processors) == "Hello Stepan, password: 12345"
    assert process_text(test_text, public_processors) == "Hello User, password: ***"