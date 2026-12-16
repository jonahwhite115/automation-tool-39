import time
import random
from typing import Any, Callable, Optional

def sleep_random(min_sec: float = 1.0, max_sec: float = 3.0) -> None:
    """Adds jitter to automation timing to simulate human behavior."""
    time.sleep(random.uniform(min_sec, max_sec))

def retry_operation(func: Callable, retries: int = 3, delay: float = 1.0) -> Optional[Any]:
    """Executes a function with simple retry logic for network stability."""
    last_exception = None
    for i in range(retries):
        try:
            return func()
        except Exception as e:
            last_exception = e
            time.sleep(delay * (i + 1))
    print(f"Operation failed after {retries} attempts: {last_exception}")
    return None

def format_coordinates(x: int, y: int) -> dict:
    """Normalizes coordinate data for game grid interactions."""
    return {"x": int(x), "y": int(y), "timestamp": time.time()}

def validate_game_state(state: Any, required_keys: list) -> bool:
    """Verifies that the current game state contains necessary telemetry keys."""
    if not isinstance(state, dict):
        return False
    return all(key in state for key in required_keys)