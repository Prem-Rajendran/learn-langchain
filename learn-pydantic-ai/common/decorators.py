import time
from collections.abc import Callable
from functools import wraps
from typing import ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")


def timer(func: Callable[P, R]) -> Callable[P, R]:
    @wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        start = time.perf_counter()

        try:
            return func(*args, **kwargs)
        finally:
            elapsed = time.perf_counter() - start
            print(f"[{func.__name__}] Duration: {elapsed:.4f}s")

    return wrapper


def pretty_print(message: str):
    def pretty_print_decorator(func: Callable[P, R]) -> Callable[P, R]:
        @wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            if message:
                print("=" * 60)
                print({message})
            print("=" * 60)
            print("")
            try:
                return func(*args, **kwargs)
            finally:
                print("")
                print("=" * 60)

        return wrapper

    return pretty_print_decorator
