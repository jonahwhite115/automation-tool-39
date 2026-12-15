import json
import os
from typing import Dict, Any

DEFAULT_CONFIG = {
    "resolution": "1920x1080",
    "frame_rate": 60,
    "auto_clicker": False,
    "save_path": "./logs"
}

def load_config(file_path: str) -> Dict[str, Any]:
    """Loads config from JSON file with fallback to defaults."""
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

def save_config(file_path: str, config: Dict[str, Any]) -> None:
    """Saves current configuration state to disk."""
    with open(file_path, 'w') as f:
        json.dump(config, f, indent=4)