import inspect
from typing import Callable, Any
from functools import wraps
import pytest

from scripts.python_core.day_02_wrappers import create_logged_function

def audit_calls(
    func: Callable[..., Any]
) -> Callable[..., Any]:
    total_calls = 0
    successful_calls = 0
    failed_calls = 0


    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        nonlocal total_calls, successful_calls, failed_calls
        print(getattr(func, "__name__", "unknown"))
        try:
            result = func(*args, **kwargs)
        except Exception as exc:
            failed_calls += 1
            print(f"{type(exc).__name__} : {exc}")
            raise
        else:
            successful_calls += 1
        finally:
            print(f"All calls: {total_calls}\nsuccessful: {successful_calls}\nfailed: {failed_calls}")
            total_calls += 1


        return result


    return wrapper

@audit_calls
def divide(a: float, b: float) -> float:
    """Делит числа"""
    return a / b

@audit_calls
def get_product_price(
    products: dict[str, float],
    product_name: str
) -> float:
    """Получает цену продукта"""
    price = products[product_name]

    return price


@create_logged_function
def calculate_delivery(
    distance: float,
    *,
    price_per_km: float = 2
) -> float:
    if distance < 0:
        raise ValueError("Distance is negative")

    return distance * price_per_km

if __name__ == "__main__":
    assert divide(10, 2) == 5
    assert divide(20, 4) == 5

    with pytest.raises(ZeroDivisionError):
        divide(10, 0)

    assert divide(100, 10) == 10

    print(f"\n\n----------------------{divide(10, 2)}")

    print(f"\n\n----------------------{divide.__wrapped__(10, 2)}")

    print(f"\n\n----------------------{divide(10, 2)}")

    print(f"info: {inspect.signature(divide)}")
    print(inspect.signature(divide, follow_wrapped=False))