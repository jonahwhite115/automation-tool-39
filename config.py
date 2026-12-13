import json
import os
from typing import Any, Dict

DEFAULT_CONFIG = {
    "fps_limit": 60,
    "auto_login": True,
    "server_region": "us-east",
    "macro_delay": 150
}

def load_configuration(filepath: str) -> Dict[str, Any]:
    """Loads json config from disk or returns defaults if missing."""
    config = DEFAULT_CONFIG.copy()
    
    if not os.path.exists(filepath):
        return config
        
    try:
        with open(filepath, 'r') as f:
            user_config = json.load(f)
            config.update(user_config)
    except (json.JSONDecodeError, IOError):
        pass
        
    return config

def save_configuration(filepath: str, config: Dict[str, Any]) -> None:
    """Persists current configuration state to local json file."""
    with open(filepath, 'w') as f:
        json.dump(config, f, indent=4)