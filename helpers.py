import json
import os
from typing import Any, Dict

DEFAULT_CONFIG = {
    "window_width": 1920,
    "window_height": 1080,
    "max_fps": 60,
    "auto_login": False,
    "region": "us-east"
}

def load_config(file_path: str = "config.json") -> Dict[str, Any]:
    """Loads configuration from disk with fallback to defaults."""
    config = DEFAULT_CONFIG.copy()
    
    if not os.path.exists(file_path):
        return config

    try:
        with open(file_path, 'r') as f:
            user_data = json.load(f)
            config.update(user_data)
    except (json.JSONDecodeError, IOError):
        pass

    return config

def save_config(config: Dict[str, Any], file_path: str = "config.json") -> None:
    """Persists current configuration dictionary to disk."""
    try:
        with open(file_path, 'w') as f:
            json.dump(config, f, indent=4)
    except IOError:
        pass