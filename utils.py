import time
import functools
import logging
from typing import Callable, Any

logger = logging.getLogger("automation-tool-39")

def retry_network_operation(max_retries: int = 3, delay: float = 1.5, backoff: float = 2.0) -> Callable:
    """Decorator implementing exponential backoff retry logic for network calls."""
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            current_delay = delay
            for attempt in range(1, max_retries + 1):
                try:
                    return func(*args, **kwargs)
                except (ConnectionError, TimeoutError) as e:
                    if attempt == max_retries:
                        logger.error(f"Operation {func.__name__} failed after {max_retries} attempts: {e}")
                        raise
                    
                    logger.warning(f"Attempt {attempt} for {func.__name__} failed: {e}. Retrying in {current_delay:.1f}s...")
                    time.sleep(current_delay)
                    current_delay *= backoff
            return None
        return wrapper
    return decorator

def is_valid_endpoint(url: str) -> bool:
    """Basic validation check for gaming server endpoints."""
    return bool(url and (url.startswith("http://") or url.startswith("https://")))
