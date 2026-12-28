import json
import os

DEFAULT_CONFIG = {
    "resolution": [1920, 1080],
    "fps_limit": 60,
    "pixel_tolerance": 10,
    "auto_retry": True,
    "hotkeys": {
        "start_bot": "f5",
        "stop_bot": "f6",
        "emergency_exit": "ctrl+q"
    }
}

def load_config(file_path="config.json"):
    """
    Loads user settings from a JSON file and merges them with defaults.
    If the file does not exist, it creates one using the default values.
    """
    if not os.path.exists(file_path):
        save_config(DEFAULT_CONFIG, file_path)
        return DEFAULT_CONFIG

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            user_settings = json.load(f)
    except (json.JSONDecodeError, IOError):
        return DEFAULT_CONFIG

    # Deep merge would be better for nested dicts, but simple update works for this scope
    config = DEFAULT_CONFIG.copy()
    for key, value in user_settings.items():
        if isinstance(value, dict) and key in config:
            config[key].update(value)
        else:
            config[key] = value
            
    return config

def save_config(config, file_path="config.json"):
    """Persists current configuration to the local disk."""
    try:
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(config, f, indent=4)
    except IOError as e:
        print(f"Critical: Failed to save configuration: {e}")

if __name__ == "__main__":
    # Quick test of configuration loading
    settings = load_config()
    print(f"Active resolution: {settings['resolution']}")
    print(f"Stop hotkey: {settings['hotkeys']['stop_bot']}")