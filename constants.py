import os

# Configuration constants for automation-tool-39 (gaming niche)

APP_NAME = "automation-tool-39"
VERSION = "1.0.0"

# Default screen capture resolution
DEFAULT_SCREEN_WIDTH = 1920
DEFAULT_SCREEN_HEIGHT = 1080

# Timing and polling intervals (in seconds)
DEFAULT_POLL_INTERVAL = 0.5
ACTION_TIMEOUT = 10.0
RETRY_DELAY = 1.0
MAX_RETRIES = 3

# Color thresholds for pixel matching (RGB)
PIXEL_MATCH_TOLERANCE = 10
COLOR_ACCENT = (255, 204, 0)
COLOR_BACKGROUND = (24, 24, 24)

# File paths and directories
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOGS_DIR = os.path.join(BASE_DIR, "logs")
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
CONFIG_FILE = os.path.join(BASE_DIR, "settings.json")

# Game state identifiers
STATE_IDLE = "idle"
STATE_RUNNING = "running"
STATE_PAUSED = "paused"
STATE_ERROR = "error"

# Keybind mappings
DEFAULT_HOTKEYS = {
    "start": "f1",
    "pause": "f2",
    "stop": "f3",
    "screenshot": "f4"
}
