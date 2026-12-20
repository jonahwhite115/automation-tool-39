import time
import random
import pyautogui

def sleep_random(min_sec=1.0, max_sec=3.0):
    """Pauses execution for a randomized duration."""
    duration = random.uniform(min_sec, max_sec)
    time.sleep(duration)

def click_at(x, y, confidence=0.8):
    """Performs a click at specific screen coordinates."""
    pyautogui.click(x, y)
    sleep_random(0.5, 1.2)

def find_and_click(image_path, confidence=0.8):
    """Locates image on screen and clicks center if found."""
    location = pyautogui.locateOnScreen(image_path, confidence=confidence)
    if location:
        center = pyautogui.center(location)
        pyautogui.click(center)
        return True
    return False

def is_pixel_color(x, y, expected_rgb, tolerance=10):
    """Checks if pixel matches expected color with tolerance."""
    pixel = pyautogui.pixel(x, y)
    return all(abs(a - b) <= tolerance for a, b in zip(pixel, expected_rgb))

def log_game_action(action_name):
    """Simple timestamped logger for game loop events."""
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{timestamp}] ACTION: {action_name}")