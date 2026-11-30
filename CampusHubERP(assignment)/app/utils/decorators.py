"""Decorators for service logging and execution-time measurement."""
from functools import wraps
from time import perf_counter
from app.utils.logger import logger


def log_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        logger.info("Function Started: %s", func.__name__)
        try:
            return func(*args, **kwargs)
        except Exception:
            logger.exception("Error while running %s", func.__name__)
            raise
        finally:
            logger.info("Function Completed: %s", func.__name__)
    return wrapper


def time_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            elapsed = perf_counter() - start
            logger.info("Execution time for %s: %.6f seconds", func.__name__, elapsed)
    return wrapper
