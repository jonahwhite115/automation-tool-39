import json
import os
from typing import Any, Dict

DEFAULT_CONFIG = {
    "fps_limit": 60,
    "auto_loot": True,
    "keybind_path": "keybinds.json",
    "debug_mode": False
}

def load_config(config_path: str = "config.json") -> Dict[str, Any]:
    """
    Loads configuration from file or returns defaults if file missing.
    """
    config = DEFAULT_CONFIG.copy()
    
    if os.path.exists(config_path):
        try:
            with open(config_path, 'r') as f:
                user_config = json.load(f)
                config.update(user_config)
        except (json.JSONDecodeError, IOError):
            print(f"Warning: Could not parse {config_path}, using defaults.")
    
    return config

def save_config(config: Dict[str, Any], config_path: str = "config.json") -> None:
    """
    Persists configuration dictionary to local disk.
    """
    try:
        with open(config_path, 'w') as f:
            json.dump(config, f, indent=4)
    except IOError as e:
        print(f"Error saving configuration: {e}")