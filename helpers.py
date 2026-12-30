import time
import functools
import logging

logger = logging.getLogger("automation-tool-39")

def retry_network_operation(max_retries=3, initial_delay=1.0, backoff_factor=2.0):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            delay = initial_delay
            for attempt in range(1, max_retries + 1):
                try:
                    return func(*args, **kwargs)
                except (ConnectionError, TimeoutError, OSError) as e:
                    if attempt == max_retries:
                        logger.error(f"Operation {func.__name__} failed after {max_retries} attempts: {e}")
                        raise
                    logger.warning(f"Attempt {attempt} for {func.__name__} failed: {e}. Retrying in {delay}s...")
                    time.sleep(delay)
                    delay *= backoff_factor
            return None
        return wrapper
    return decorator

def handle_api_response(response):
    if response.status_code == 429:
        retry_after = int(response.headers.get("Retry-After", 5))
        logger.info(f"Rate limited in gaming API. Waiting for {retry_after} seconds.")
        time.sleep(retry_after)
        return False
    return response.status_code < 400
