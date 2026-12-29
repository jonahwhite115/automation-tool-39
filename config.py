import json
import os
from typing import Any, Dict

DEFAULT_CONFIG = {
    "window_width": 1280,
    "window_height": 720,
    "target_fps": 60,
    "overlay_enabled": True,
    "log_level": "INFO"
}

def load_config(filepath: str = "config.json") -> Dict[str, Any]:
    """
    Loads configuration from file, falling back to defaults.
    Returns merged dictionary of settings.
    """
    config = DEFAULT_CONFIG.copy()

    if os.path.exists(filepath):
        try:
            with open(filepath, "r") as f:
                user_data = json.load(f)
                config.update(user_data)
        except (json.JSONDecodeError, IOError) as e:
            print(f"Warning: Failed to load {filepath}: {e}. Using defaults.")
    
    return config

def save_config(data: Dict[str, Any], filepath: str = "config.json") -> None:
    """
    Persists provided settings dictionary to disk.
    """
    try:
        with open(filepath, "w") as f:
            json.dump(data, f, indent=4)
    except IOError as e:
        print(f"Error: Could not save configuration: {e}")