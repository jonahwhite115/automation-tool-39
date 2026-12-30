import time
import functools
import logging

# Logger setup for automation-tool-39
logger = logging.getLogger(__name__)

def retry_network_op(retries=3, delay=2.0, backoff=2.0):
    """Decorator for retrying network operations with exponential backoff."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            attempt = 0
            current_delay = delay
            while attempt < retries:
                try:
                    return func(*args, **kwargs)
                except (ConnectionError, TimeoutError) as e:
                    attempt += 1
                    if attempt == retries:
                        logger.error(f"Max retries reached for {func.__name__}")
                        raise e
                    logger.warning(f"Attempt {attempt} failed: {e}. Retrying in {current_delay}s...")
                    time.sleep(current_delay)
                    current_delay *= backoff
        return wrapper
    return decorator

@retry_network_op(retries=3, delay=1.0)
def fetch_game_server_data(endpoint):
    """Example function for polling game state updates."""
    # Simulating a network call logic here
    logger.info(f"Querying game server: {endpoint}")
    return {"status": "online", "players": 42}