import time
import random
from typing import Any, Callable

def retry_operation(func: Callable, retries: int = 3, delay: float = 1.0) -> Any:
    """Execute function with simple linear backoff for gaming API calls."""
    last_ex = None
    for i in range(retries):
        try:
            return func()
        except Exception as e:
            last_ex = e
            time.sleep(delay * (i + 1))
    raise last_ex

def generate_jittered_delay(base: float, variance: float = 0.2) -> float:
    """Humanize wait times to avoid automated behavior detection."""
    factor = 1 + random.uniform(-variance, variance)
    return base * factor

def format_game_coords(x: int, y: int) -> dict:
    """Standardize screen coordinate formatting for input emulation."""
    return {"x": int(x), "y": int(y), "timestamp": time.time()}

def validate_response(data: Any, keys: list) -> bool:
    """Verify essential gaming data packets contain required keys."""
    if not isinstance(data, dict):
        return False
    return all(key in data for key in keys)