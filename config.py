import json
import os
from typing import Any, Dict

DEFAULT_CONFIG = {
    "polling_rate": 0.5,
    "game_path": "C:\\Games\\Example",
    "auto_save": True,
    "log_level": "INFO"
}

def load_config(config_path: str = "config.json") -> Dict[str, Any]:
    """Loads configuration from file with fallback defaults."""
    config = DEFAULT_CONFIG.copy()
    
    if os.path.exists(config_path):
        try:
            with open(config_path, "r") as f:
                user_config = json.load(f)
                config.update(user_config)
        except (json.JSONDecodeError, IOError):
            pass
            
    return config

def save_config(data: Dict[str, Any], config_path: str = "config.json") -> None:
    """Persists configuration data to disk."""
    with open(config_path, "w") as f:
        json.dump(data, f, indent=4)

if __name__ == "__main__":
    # Example usage for automation-tool-39
    current_cfg = load_config()
    print(f"Active config: {current_cfg}")