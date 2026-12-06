import os
from typing import Dict, Any, Optional

class Config:
    """Handles configuration loading for automation-tool-39."""

    def __init__(self, env: str = "production") -> None:
        self.env: str = env
        self.settings: Dict[str, Any] = self._load_defaults()

    def _load_defaults(self) -> Dict[str, Any]:
        """Returns default gaming automation parameters."""
        return {
            "polling_rate": 0.5,
            "max_retries": 3,
            "headless": True,
            "api_key": os.getenv("GAME_API_KEY", "default_key")
        }

    def get(self, key: str, default: Optional[Any] = None) -> Any:
        """Retrieves a setting by key with an optional fallback."""
        return self.settings.get(key, default)

    def update(self, key: str, value: Any) -> None:
        """Updates a specific configuration setting."""
        self.settings[key] = value

def load_config(env: str = "development") -> Config:
    """Factory function for creating a Config instance."""
    return Config(env=env)