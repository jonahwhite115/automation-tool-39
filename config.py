import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"
LOGS_DIR = BASE_DIR / "logs"

class GamingConfig:
    def __init__(self):
        self.screen_width = int(os.getenv("GAME_WIDTH", 1920))
        self.screen_height = int(os.getenv("GAME_HEIGHT", 1080))
        self.fps_limit = int(os.getenv("GAME_FPS", 60))
        self.debug_mode = os.getenv("GAME_DEBUG", "False").lower() == "true"
        self.macro_delay = float(os.getenv("MACRO_DELAY", 0.1))
        self._ensure_directories()

    def _ensure_directories(self) -> None:
        ASSETS_DIR.mkdir(exist_ok=True)
        LOGS_DIR.mkdir(exist_ok=True)

    def to_dict(self) -> dict:
        return {
            "screen_width": self.screen_width,
            "screen_height": self.screen_height,
            "fps_limit": self.fps_limit,
            "debug_mode": self.debug_mode,
            "macro_delay": self.macro_delay,
        }

config = GamingConfig()
