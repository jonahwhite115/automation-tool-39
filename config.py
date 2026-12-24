import json
import os

DEFAULT_SETTINGS = {
    "game_window_name": "GrandQuest Online",
    "detection_confidence": 0.8,
    "ui_scaling": 1.0,
    "performance_mode": True,
    "directories": {
        "templates": "./assets/templates",
        "screenshots": "./debug/captures"
    },
    "hotkeys": {
        "pause_auto": "ctrl+p",
        "emergency_exit": "f12"
    }
}

class ConfigLoader:
    """Manages application settings for the gaming automation tool."""

    def __init__(self, config_file="settings.json"):
        self.path = config_file
        self.data = self._load_and_merge()

    def _load_and_merge(self):
        """Combines local json file with built-in defaults."""
        final_config = DEFAULT_SETTINGS.copy()
        
        if not os.path.exists(self.path):
            return final_config

        try:
            with open(self.path, 'r', encoding='utf-8') as f:
                user_settings = json.load(f)
                for key, val in user_settings.items():
                    if isinstance(val, dict) and key in final_config:
                        final_config[key].update(val)
                    else:
                        final_config[key] = val
        except (json.JSONDecodeError, OSError):
            # Fallback to defaults on corrupt or locked files
            pass
        
        return final_config

    def get(self, key, default=None):
        """Returns value for specific setting key."""
        return self.data.get(key, default)

    def save_current(self):
        """Writes the current runtime configuration back to disk."""
        with open(self.path, 'w', encoding='utf-8') as f:
            json.dump(self.data, f, indent=4)