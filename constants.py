from typing import Final, Dict, List

# Configuration constants for gaming automation tool

DEFAULT_POLLING_RATE: Final[float] = 0.5
MAX_RETRIES: Final[int] = 3
TIMEOUT_SECONDS: Final[int] = 30

GAME_PROCESS_NAMES: Final[List[str]] = [
    "game.exe",
    "launcher.exe",
    "overlay.exe"
]

INPUT_MAPPING: Final[Dict[str, int]] = {
    "ACTION_JUMP": 32,      # Space key
    "ACTION_FIRE": 1,       # Left mouse button
    "ACTION_RELOAD": 82,    # R key
    "ACTION_INTERACT": 69   # E key
}

SCREEN_RESOLUTION: Final[Dict[str, int]] = {
    "width": 1920,
    "height": 1080
}

def get_version() -> str:
    """Return the current version of the automation tool."""
    return "1.2.0"