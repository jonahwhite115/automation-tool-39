import json
import os
from typing import Dict, Any

DEFAULT_CONFIG = {
    "game_path": "C:/Games/Title",
    "auto_click_interval": 0.5,
    "log_level": "INFO",
    "enable_notifications": True
}

def load_config(config_path: str = "config.json") -> Dict[str, Any]:
    """Loads config from file or returns defaults."""
    config = DEFAULT_CONFIG.copy()
    
    if os.path.exists(config_path):
        try:
            with open(config_path, 'r') as f:
                user_config = json.load(f)
                config.update(user_config)
        except (json.JSONDecodeError, IOError) as e:
            print(f"Warning: failed to load config file: {e}. Using defaults.")
    
    return config

def save_config(config: Dict[str, Any], config_path: str = "config.json") -> None:
    """Persists current configuration to disk."""
    try:
        with open(config_path, 'w') as f:
            json.dump(config, f, indent=4)
    except IOError as e:
        print(f"Error: could not save configuration: {e}")