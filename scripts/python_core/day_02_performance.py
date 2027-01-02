from typing import Callable, Any


def measure_time(
    func: Callable[..., Any]
) -> Callable[..., Any]:
    ...