import time
import random
import logging

# Gaming automation utility functions

def click_at_coordinates(x: int, y: int, delay: float = 0.1):
    """Simulates a mouse click with randomized jitter."""
    jitter_x = x + random.randint(-2, 2)
    jitter_y = y + random.randint(-2, 2)
    logging.info(f"Clicking at {jitter_x}, {jitter_y}")
    time.sleep(delay)

def wait_for_element(check_func, timeout: int = 10, interval: float = 0.5):
    """Polls a condition until true or timeout reached."""
    start_time = time.time()
    while time.time() - start_time < timeout:
        if check_func():
            return True
        time.sleep(interval)
    return False

def calculate_cooldown_remaining(last_used: float, duration: float) -> float:
    """Calculates time remaining for ability cooldowns."""
    elapsed = time.time() - last_used
    return max(0.0, duration - elapsed)

def sanitize_input_sequence(sequence: list):
    """Ensures input sequence contains valid coordinate tuples."""
    return [item for item in sequence if isinstance(item, tuple) and len(item) == 2]