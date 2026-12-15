"""Constants and configuration defaults for automation-tool-39."""

from typing import Dict, Final, List

VERSION: Final[str] = "1.0.4"
DEFAULT_TIMEOUT: Final[int] = 30
MAX_RETRIES: Final[int] = 3

SUPPORTED_RESOLUTIONS: Final[List[str]] = [
    "1920x1080",
    "2560x1440",
    "3840x2160"
]

GAME_PROFILES: Final[Dict[str, Dict[str, any]]] = {
    "mmorpg_default": {
        "scan_interval_ms": 100,
        "auto_loot": True,
        "combat_assist": True,
    },
    "fps_tracker": {
        "scan_interval_ms": 16,
        "auto_loot": False,
        "combat_assist": False,
    }
}

ERROR_CODES: Final[Dict[str, int]] = {
    "SUCCESS": 0,
    "ERR_WINDOW_NOT_FOUND": 1001,
    "ERR_PIXEL_MISMATCH": 1002,
    "ERR_TIMEOUT": 1003,
}
