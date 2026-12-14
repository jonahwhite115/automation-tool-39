from typing import Dict, Final

# gaming data structure constants for automation-tool-39
MAX_RETRY_ATTEMPTS: Final[int] = 3
DEFAULT_TIMEOUT: Final[float] = 30.0

# mapping of game platform internal codes
PLATFORM_MAP: Final[Dict[str, str]] = {
    'STEAM': 'steam_v1',
    'EPIC': 'epic_games_launcher',
    'GOG': 'gog_galaxy',
    'BATTLENET': 'blizzard_launcher'
}

# status codes for automation state machine
STATUS_CODES: Final[Dict[int, str]] = {
    100: 'INITIALIZING',
    200: 'SYNCING',
    201: 'PROCESSING',
    400: 'ERROR_AUTH',
    404: 'ERROR_NOT_FOUND',
    500: 'ERROR_CRITICAL'
}

# performance settings for resource management
MEMORY_LIMIT_MB: Final[int] = 1024
CPU_CORE_AFFINITY: Final[int] = 2

def get_platform_id(platform_name: str) -> str:
    """Retrieve internal ID for a given platform name."""
    return PLATFORM_MAP.get(platform_name.upper(), 'unknown')

def is_success(code: int) -> bool:
    """Validate if automation status indicates successful completion."""
    return 200 <= code < 300