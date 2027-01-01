import time
import random
import logging
from functools import wraps

logger = logging.getLogger('automation.helpers')

def with_retry(max_attempts=3, base_delay=1.0, backoff_factor=2.0, exceptions=(Exception,)):
    """
    decorator providing exponential backoff for game server communication.
    handles intermittent connection drops common in online gaming tools.
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            attempts = 0
            current_delay = base_delay

            while attempts < max_attempts:
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    attempts += 1
                    if attempts >= max_attempts:
                        logger.error(f'exhausted {max_attempts} retries for {func.__name__}: {e}')
                        raise e

                    # apply exponential backoff with a small random jitter
                    jitter = random.uniform(0, 0.2)
                    sleep_time = current_delay + jitter

                    logger.warning(
                        f'retry {attempts}/{max_attempts} for {func.__name__} '
                        f'after error: {e}. sleeping {sleep_time:.2f}s'
                    )

                    time.sleep(sleep_time)
                    current_delay *= backoff_factor

            return func(*args, **kwargs)
        return wrapper
    return decorator