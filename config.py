import json
import os
from typing import Any, Dict

DEFAULT_CONFIG = {
    "fps_limit": 144,
    "auto_clicker": False,
    "log_level": "INFO",
    "window_mode": "borderless"
}

def load_config(filepath: str = "config.json") -> Dict[str, Any]:
    """Loads config from file or returns defaults."""
    if not os.path.exists(filepath):
        return DEFAULT_CONFIG

    try:
        with open(filepath, "r") as f:
            user_config = json.load(f)
            # Merge with defaults to ensure all keys exist
            return {**DEFAULT_CONFIG, **user_config}
    except (json.JSONDecodeError, IOError):
        return DEFAULT_CONFIG

def save_config(config: Dict[str, Any], filepath: str = "config.json") -> None:
    """Saves current configuration to disk."""
    with open(filepath, "w") as f:
        json.dump(config, f, indent=4)