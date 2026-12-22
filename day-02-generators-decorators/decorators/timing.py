import time
from functools import wraps


def measure_time(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        start_time = time.perf_counter()

        try:
            return func(*args, **kwargs)

        finally:
            end_time = time.perf_counter()
            execution_time = end_time - start_time

            print(f"Execution time: {execution_time:.4f} seconds")

    return wrapper
