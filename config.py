import json
import os
from typing import Dict, Any

DEFAULT_CONFIG = {
    "window_title": "AutomationTool39",
    "refresh_rate": 60,
    "debug_mode": False,
    "hotkey": "F12"
}

def load_config(filepath: str = "config.json") -> Dict[str, Any]:
    """Loads configuration from JSON file with hardcoded defaults."""
    config = DEFAULT_CONFIG.copy()

    if not os.path.exists(filepath):
        return config

    try:
        with open(filepath, "r") as f:
            user_config = json.load(f)
            config.update(user_config)
    except (json.JSONDecodeError, IOError):
        # Use defaults if file is corrupt or unreadable
        pass

    return config

def save_config(config: Dict[str, Any], filepath: str = "config.json") -> None:
    """Persists current configuration state to disk."""
    with open(filepath, "w") as f:
        json.dump(config, f, indent=4)