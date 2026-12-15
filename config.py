import json
import os
from typing import Any, Dict

class ConfigError(Exception):
    """Custom exception for configuration related errors within the tool."""
    pass

class ConfigLoader:
    """Handles loading and validation of gaming automation settings."""
    
    def __init__(self, config_path: str = "config.json"):
        self.config_path = config_path
        self.data: Dict[str, Any] = {}

    def load(self) -> Dict[str, Any]:
        """Loads and validates the configuration file with edge case handling."""
        if not os.path.exists(self.config_path):
            # Return defaults if file is missing to prevent automation crash
            self.data = self._get_defaults()
            return self.data

        try:
            with open(self.config_path, 'r') as f:
                content = f.read().strip()
                if not content:
                    raise ConfigError("Configuration file is empty")
                self.data = json.loads(content)
        except json.JSONDecodeError as e:
            raise ConfigError(f"Malformed JSON in config: {str(e)}")
        except PermissionError:
            raise ConfigError("Permission denied when accessing configuration file")
        except Exception as e:
            raise ConfigError(f"Unexpected error loading config: {str(e)}")

        self._validate_structure()
        return self.data

    def _get_defaults(self) -> Dict[str, Any]:
        """Hardcoded fallback values for the gaming automation suite."""
        return {
            "game_path": "C:/Games/DefaultInstance",
            "retry_attempts": 3,
            "delay_ms": 500,
            "debug_mode": False
        }

    def _validate_structure(self) -> None:
        """Ensures required parameters exist and match expected types."""
        specs = {
            "game_path": str,
            "retry_attempts": int,
            "delay_ms": (int, float),
            "debug_mode": bool
        }
        
        for key, expected_type in specs.items():
            if key not in self.data:
                self.data[key] = self._get_defaults().get(key)
            elif not isinstance(self.data[key], expected_type):
                current_type = type(self.data[key]).__name__
                raise ConfigError(f"Invalid type for {key}: expected {expected_type}, got {current_type}")

    def get(self, key: str, fallback: Any = None) -> Any:
        """Safely retrieve configuration values by key."""
        return self.data.get(key, fallback)