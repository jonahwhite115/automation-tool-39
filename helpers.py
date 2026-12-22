import time
import random
from typing import Any, Callable

def retry_operation(func: Callable, retries: int = 3, delay: float = 1.0) -> Any:
    """Execute function with simple linear retry logic."""
    for attempt in range(retries):
        try:
            return func()
        except Exception:
            if attempt == retries - 1:
                raise
            time.sleep(delay)

def get_random_jitter(base_seconds: float, variance: float = 0.2) -> float:
    """Calculate randomized delay to evade detection."""
    jitter = base_seconds * variance
    return base_seconds + random.uniform(-jitter, jitter)

def format_timestamp(timestamp: float) -> str:
    """Convert epoch to human readable string for logging."""
    return time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(timestamp))

def validate_game_state(state: dict, required_keys: list) -> bool:
    """Ensure game state dictionary contains necessary keys."""
    return all(key in state for key in required_keys)