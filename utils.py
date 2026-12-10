import logging
import os
from pathlib import Path
from typing import Optional

# Configure application logging for automation-tool-39
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger('automation-tool-39')

def ensure_directory(path: str) -> bool:
    """Verify directory existence or create it."""
    try:
        p = Path(path)
        p.mkdir(parents=True, exist_ok=True)
        return True
    except OSError as e:
        logger.error(f"Failed to create directory {path}: {e}")
        return False

def get_env_variable(key: str, default: Optional[str] = None) -> str:
    """Fetch environment variable with fallback."""
    return os.getenv(key, default or "")

def sanitize_filename(name: str) -> str:
    """Remove illegal characters from gaming asset names."""
    illegal_chars = '<>:"/\\|?*'
    for char in illegal_chars:
        name = name.replace(char, '_')
    return name.strip()

def log_event(message: str, level: str = 'info') -> None:
    """Standardized logging utility for tool events."""
    levels = {'info': logging.INFO, 'error': logging.ERROR, 'debug': logging.DEBUG}
    target_level = levels.get(level.lower(), logging.INFO)
    logger.log(target_level, message)