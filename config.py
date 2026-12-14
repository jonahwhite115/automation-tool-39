import json
import os

DEFAULT_CONFIG = {
    "resolution": [1920, 1080],
    "fps_cap": 60,
    "vsync": True,
    "audio_volume": 80,
    "macro_delay_ms": 50,
    "overlay_enabled": False
}

class ConfigurationError(Exception):
    """Raised when configuration loading or parsing fails."""
    pass

def load_configuration(file_path: str = "config.json") -> dict:
    """Load game automation config from disk, falling back to defaults."""
    config = DEFAULT_CONFIG.copy()
    
    if not os.path.exists(file_path):
        save_configuration(config, file_path)
        return config
        
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            user_data = json.load(f)
            if isinstance(user_data, dict):
                config.update(user_data)
    except (json.JSONDecodeError, OSError) as e:
        raise ConfigurationError(f"Failed to load config from {file_path}: {e}")
        
    return config

def save_configuration(config: dict, file_path: str = "config.json") -> None:
    """Save current configuration dictionary to disk."""
    try:
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(config, f, indent=4)
    except OSError as e:
        raise ConfigurationError(f"Failed to save config to {file_path}: {e}")
