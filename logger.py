import logging
import sys
from typing import Optional

class GameLogger:
    """Custom logger implementation for automation-tool-39 game monitoring."""

    def __init__(self, name: str, level: int = logging.INFO) -> None:
        self.logger: logging.Logger = logging.getLogger(name)
        self.logger.setLevel(level)
        
        handler: logging.StreamHandler = logging.StreamHandler(sys.stdout)
        formatter: logging.Formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        )
        handler.setFormatter(formatter)
        self.logger.addHandler(handler)

    def info(self, message: str) -> None:
        """Log an informational message."""
        self.logger.info(message)

    def error(self, message: str, exc_info: Optional[bool] = False) -> None:
        """Log an error message with optional traceback."""
        self.logger.error(message, exc_info=exc_info)

    def debug(self, message: str) -> None:
        """Log a debug message for development purposes."""
        self.logger.debug(message)

def get_logger(name: str = "automation-tool") -> GameLogger:
    """Factory function to retrieve a configured logger instance."""
    return GameLogger(name)