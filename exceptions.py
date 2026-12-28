import time
import functools
import logging
from typing import Callable, Any

logger = logging.getLogger('automation-tool-39')

class NetworkError(Exception):
    """Custom exception for gaming network operations."""
    pass

def retry_operation(max_attempts: int = 3, delay: float = 1.0):
    """Decorator for retrying network operations with exponential backoff."""
    def decorator(func: Callable):
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            last_exception = None
            current_delay = delay
            
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except (ConnectionError, TimeoutError, NetworkError) as e:
                    last_exception = e
                    logger.warning(f"Attempt {attempt} failed: {e}. Retrying in {current_delay}s...")
                    
                    if attempt < max_attempts:
                        time.sleep(current_delay)
                        current_delay *= 2
                    else:
                        logger.error("Max retries reached.")
            
            raise last_exception
        return wrapper
    return decorator