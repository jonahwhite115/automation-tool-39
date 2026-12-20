import time
import functools
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger('automation-tool-39')

def retry_network_operation(max_retries=3, delay=2.0, backoff=2.0):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            current_delay = delay
            for attempt in range(1, max_retries + 1):
                try:
                    return func(*args, **kwargs)
                except (ConnectionError, TimeoutError) as e:
                    if attempt == max_retries:
                        logger.error(f'Operation {func.__name__} failed after {max_retries} attempts.')
                        raise e
                    logger.warning(f'Attempt {attempt} failed for {func.__name__}: {e}. Retrying in {current_delay}s...')
                    time.sleep(current_delay)
                    current_delay *= backoff
            return None
        return wrapper
    return decorator

@retry_network_operation(max_retries=3, delay=1.0)
def fetch_game_server_status(endpoint_url):
    import urllib.request
    with urllib.request.urlopen(endpoint_url, timeout=5) as response:
        return response.status == 200
