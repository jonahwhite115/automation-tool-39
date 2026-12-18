import time
import random
import pyautogui

def sleep_random(min_sec=1.0, max_sec=3.0):
    """Wait for a random duration to simulate human input."""
    time.sleep(random.uniform(min_sec, max_sec))

def click_element(x, y, confidence=0.8):
    """Perform a mouse click at specific coordinates."""
    pyautogui.click(x, y)
    sleep_random(0.5, 1.2)

def get_screen_center():
    """Calculate the center of the primary display."""
    width, height = pyautogui.size()
    return width // 2, height // 2

def type_chat_message(message, delay=0.1):
    """Type a message into the game chat box."""
    pyautogui.press('enter')
    sleep_random(0.2, 0.4)
    pyautogui.write(message, interval=delay)
    pyautogui.press('enter')

def take_screenshot_region(region):
    """Capture a portion of the screen for analysis."""
    return pyautogui.screenshot(region=region)

def wait_for_pixel_color(x, y, target_color, timeout=10):
    """Poll screen until a specific pixel color matches."""
    start_time = time.time()
    while time.time() - start_time < timeout:
        if pyautogui.pixel(x, y) == target_color:
            return True
        time.sleep(0.5)
    return False