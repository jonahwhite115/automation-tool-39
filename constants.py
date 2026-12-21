import os

# Configuration paths for gaming automation
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_DIR = os.path.join(BASE_DIR, 'logs')
CONFIG_FILE = os.path.join(BASE_DIR, 'settings.json')

# Gaming automation constants
DEFAULT_POLLING_INTERVAL = 0.5
MAX_RETRY_ATTEMPTS = 3
TIMEOUT_SECONDS = 30

# Coordinate mapping for interface elements
SCREEN_RESOLUTION = (1920, 1080)
UI_ELEMENTS = {
    'start_button': (100, 200),
    'menu_panel': (500, 500),
    'exit_btn': (1800, 50)
}

# Performance tuning values
FRAME_SKIP_COUNT = 2
IMAGE_MATCH_THRESHOLD = 0.85

# Status codes for internal communication
STATUS_IDLE = 0
STATUS_RUNNING = 1
STATUS_ERROR = 2
STATUS_PAUSED = 3

def get_config_path(filename: str) -> str:
    """Return absolute path for a given configuration file."""
    return os.path.join(BASE_DIR, 'configs', filename)