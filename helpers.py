import random
import time
from typing import Tuple

def calculate_relative_point(base: Tuple[int, int], offset: Tuple[int, int]) -> Tuple[int, int]:
    """Calculates target coordinates using a base position and an offset."""
    return (base[0] + offset[0], base[1] + offset[1])

def color_match_with_tolerance(color1: Tuple[int, int, int], color2: Tuple[int, int, int], tolerance: int = 15) -> bool:
    """Compares two RGB colors within a given threshold for game state detection."""
    return all(abs(color1[i] - color2[i]) <= tolerance for i in range(3))

def sleep_with_jitter(base_seconds: float, variance: float = 0.15) -> None:
    """Applies a randomized delay to mimic human behavior in automation."""
    min_val = base_seconds * (1 - variance)
    max_val = base_seconds * (1 + variance)
    time.sleep(random.uniform(min_val, max_val))

def get_capture_region(center_x: int, center_y: int, radius: int) -> Tuple[int, int, int, int]:
    """Generates a bounding box region for localized screen processing."""
    left = max(0, center_x - radius)
    top = max(0, center_y - radius)
    width = radius * 2
    height = radius * 2
    return (left, top, width, height)

def clamp_to_screen(x: int, y: int, width: int, height: int) -> Tuple[int, int]:
    """Ensures mouse coordinates remain within the valid game window area."""
    clamped_x = max(0, min(x, width - 1))
    clamped_y = max(0, min(y, height - 1))
    return (clamped_x, clamped_y)

def generate_random_click_point(rect: Tuple[int, int, int, int]) -> Tuple[int, int]:
    """Provides a random coordinate within a UI element's bounding box."""
    x, y, w, h = rect
    return (random.randint(x, x + w), random.randint(y, y + h))