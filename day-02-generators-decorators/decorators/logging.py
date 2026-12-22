import logging
from functools import wraps


def log_execution(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        logging.info("Processing started")

        try:
            result = func(*args, **kwargs)

            logging.info("Processing completed")

            return result

        except Exception:
            logging.exception("Processing failed")
            raise

    return wrapper
