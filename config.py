import os
from dataclasses import dataclass

@dataclass
class GameConfig:
    resolution_width: int = 1920
    resolution_height: int = 1080
    target_fps: int = 60
    auto_loot: bool = True
    safe_mode: bool = False
    screenshot_dir: str = "screenshots"

class ConfigManager:
    def __init__(self, config_path: str = "config.json") -> None:
        self.config_path = config_path
        self.config = GameConfig()
        self._ensure_directories()

    def _ensure_directories(self) -> None:
        if not os.path.exists(self.config.screenshot_dir):
            os.makedirs(self.config.screenshot_dir)

    def get_settings(self) -> GameConfig:
        return self.config

    def update_setting(self, key: str, value: any) -> bool:
        if hasattr(self.config, key):
            setattr(self.config, key, value)
            return True
        return False

settings = ConfigManager().get_settings()
