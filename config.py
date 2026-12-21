import json
import os
from typing import Any, Dict

DEFAULT_CONFIG = {
    "game_path": "C:\\Program Files\\Game",
    "refresh_rate": 60,
    "auto_clicker": True,
    "log_level": "INFO"
}

class ConfigLoader:
    """Handles loading and merging of application settings."""
    def __init__(self, config_path: str = "config.json"):
        self.path = config_path
        self.data = DEFAULT_CONFIG.copy()

    def load(self) -> Dict[str, Any]:
        """Reads json file and merges with defaults."""
        if os.path.exists(self.path):
            try:
                with open(self.path, "r") as f:
                    user_config = json.load(f)
                    self.data.update(user_config)
            except (json.JSONDecodeError, IOError):
                # Fallback to defaults if file is corrupt
                pass
        return self.data

    def save(self, config: Dict[str, Any]) -> None:
        """Persists configuration data to file."""
        with open(self.path, "w") as f:
            json.dump(config, f, indent=4)

# Singleton instance for quick access
settings = ConfigLoader().load()