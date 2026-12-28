# Gaming automation tool constants and default configurations

DEFAULT_TIMEOUT = 30
MAX_RETRIES = 3
POLL_INTERVAL = 1.5

# Game window detection parameters
DEFAULT_WINDOW_TITLE = "Game Client"
CONFIDENCE_THRESHOLD = 0.85

# Supported automation action types
ACTION_CLICK = "click"
ACTION_KEY_PRESS = "key_press"
ACTION_WAIT = "wait"
ACTION_DRAG = "drag"

# Error codes specific to automation execution
ERR_WINDOW_NOT_FOUND = 1001
ERR_ELEMENT_MISSING = 1002
ERR_TIMEOUT_REACHED = 1003

# Default screen regions for HUD parsing
REGION_MINIMAP = (0, 0, 200, 200)
REGION_INVENTORY = (800, 500, 1100, 800)
REGION_CHAT = (0, 700, 400, 900)
