import json
import os
from typing import Dict, Any

DEFAULT_CONFIG = {
    "resolution": "1920x1080",
    "frame_rate_cap": 60,
    "auto_save_interval": 300,
    "debug_mode": False
}

def load_config(filepath: str = "config.json") -> Dict[str, Any]:
    """Loads configuration from disk or returns defaults."""
    if not os.path.exists(filepath):
        return DEFAULT_CONFIG.copy()

    try:
        with open(filepath, "r") as f:
            user_config = json.load(f)
        
        # Merge user config with defaults
        config = DEFAULT_CONFIG.copy()
        config.update(user_config)
        return config
    except (json.JSONDecodeError, IOError):
        return DEFAULT_CONFIG.copy()

def save_config(config: Dict[str, Any], filepath: str = "config.json") -> None:
    """Persists current configuration state to disk."""
    with open(filepath, "w") as f:
        json.dump(config, f, indent=4)