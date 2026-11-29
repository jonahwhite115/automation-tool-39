import functools
import time
from typing import Callable, Any, Dict

# Cache for repeated game state calculations to improve frame processing
_memoization_cache: Dict[tuple, Any] = {}

def memoize_game_state(func: Callable) -> Callable:
    """Decorator to cache function results based on arguments."""
    @functools.wraps(func)
    def wrapper(*args: Any) -> Any:
        if args not in _memoization_cache:
            _memoization_cache[args] = func(*args)
        return _memoization_cache[args]
    return wrapper

def clear_cache() -> None:
    """Clears the internal memory buffer for new game sessions."""
    _memoization_cache.clear()

def batch_process_coordinates(coords: list, scale_factor: float) -> list:
    """Optimized vector scaling using list comprehension for performance."""
    return [(x * scale_factor, y * scale_factor) for x, y in coords]

class PerformanceTracker:
    """Context manager to monitor latency in game operations."""
    def __init__(self, operation_name: str):
        self.name = operation_name
        self.start_time = 0.0

    def __enter__(self):
        self.start_time = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        elapsed = (time.perf_counter() - self.start_time) * 1000
        print(f"Operation '{self.name}' completed in {elapsed:.2f}ms")