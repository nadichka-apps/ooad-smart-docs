"""Function decorators (Python's @ syntax). These are not yet the GoF Decorator pattern."""

from __future__ import annotations

from typing import Callable, TypeVar
from functools import wraps
from time import perf_counter, sleep

T = TypeVar("T")


def timed(func: Callable[..., T]) -> Callable[..., T]:
    """Measure how long each call takes; keep the last duration (seconds) in ``wrapper.last_duration``.

    TODO: implement. Keep the name and docstring of ``func`` (functools.wraps).
    """
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            wrapper.last_duration = perf_counter() - start
    wrapper.last_duration = None
    return wrapper


def retry(times: int = 3, exceptions: tuple[type[BaseException], ...] = (Exception,), delay: float = 0.0):
    """Call the function up to ``times`` times while it raises one of ``exceptions``.

    The last exception is re-raised. Exceptions not in ``exceptions`` are not retried.
    ``times < 1`` is a ValueError. TODO: implement (a decorator with arguments).
    """
    if times < 1:
        raise ValueError("times must be at least 1")
    def decorate(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(times):
                try:
                    return func(*args, **kwargs)
                except exceptions:
                    if attempt == times - 1:
                        raise
                    if delay > 0:
                        sleep(delay)
        return wrapper
    return decorate
