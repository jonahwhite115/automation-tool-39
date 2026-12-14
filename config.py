import json
import os
from typing import Any, Dict

DEFAULT_CONFIG = {
    "fps_limit": 60,
    "auto_loot": True,
    "sensitivity": 1.5,
    "keybinds": {
        "jump": "space",
        "attack": "left_click"
    }
}

class ConfigLoader:
    """Handles loading and merging of automation tool settings."""
    
    def __init__(self, file_path: str = "config.json"):
        self.file_path = file_path
        self.settings = DEFAULT_CONFIG.copy()
        self.load()

    def load(self) -> None:
        """Loads config from disk if exists, otherwise saves defaults."""
        if not os.path.exists(self.file_path):
            self._save_defaults()
            return

        try:
            with open(self.file_path, "r") as f:
                user_config = json.load(f)
                self.settings.update(user_config)
        except (json.JSONDecodeError, IOError):
            print(f"Warning: Failed to read {self.file_path}, using defaults.")

    def _save_defaults(self) -> None:
        """Writes default configuration to the specified path."""
        try:
            with open(self.file_path, "w") as f:
                json.dump(self.settings, f, indent=4)
        except IOError as e:
            print(f"Error writing config: {e}")

    def get(self, key: str, default: Any = None) -> Any:
        """Access config values with optional fallback."""
        return self.settings.get(key, default)