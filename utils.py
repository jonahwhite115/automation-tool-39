import time
import functools
import logging

# Configure logging for automation-tool-39
logger = logging.getLogger(__name__)

def retry_on_failure(max_retries=3, delay=2):
    """Decorator for retrying network operations with exponential backoff."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            attempts = 0
            while attempts < max_retries:
                try:
                    return func(*args, **kwargs)
                except (ConnectionError, TimeoutError) as e:
                    attempts += 1
                    if attempts == max_retries:
                        logger.error(f"Final attempt {attempts} failed: {e}")
                        raise
                    
                    sleep_time = delay * (2 ** (attempts - 1))
                    logger.warning(f"Attempt {attempts} failed. Retrying in {sleep_time}s...")
                    time.sleep(sleep_time)
            return None
        return wrapper
    return decorator

@retry_on_failure(max_retries=3, delay=1)
def fetch_game_data(endpoint):
    """Example network call for gaming data updates."""
    # Placeholder for actual network logic
    logger.info(f"Requesting data from {endpoint}")
    return {"status": "success", "data": {}}