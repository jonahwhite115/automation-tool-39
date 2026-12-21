import json
import os

DEFAULT_CONFIG = {
    "resolution": "1920x1080",
    "fullscreen": True,
    "vsync": False,
    "audio_volume": 80,
    "fov": 90.0
}

def load_game_config(file_path):
    """Loads game configuration from a JSON file, falling back to defaults."""
    if not os.path.exists(file_path):
        save_game_config(file_path, DEFAULT_CONFIG)
        return DEFAULT_CONFIG.copy()
        
    try:
        with open(file_path, 'r') as f:
            data = json.load(f)
            # Ensure all default keys are present
            config = DEFAULT_CONFIG.copy()
            config.update(data)
            return config
    except (json.JSONDecodeError, IOError):
        # Fallback to defaults on corruption or read error
        return DEFAULT_CONFIG.copy()

def save_game_config(file_path, config_data):
    """Saves the current game configuration dictionary to disk safely."""
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    with open(file_path, 'w') as f:
        json.dump(config_data, f, indent=4)

def format_player_stats(username, score, kd_ratio):
    """Formats player telemetry data for HUD overlay or logging."""
    clean_username = username.strip()[:24]
    return {
        "player": clean_username,
        "score": max(0, int(score)),
        "kd_ratio": round(max(0.0, float(kd_ratio)), 2)
    }
