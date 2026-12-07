import logging
import os
from typing import Optional

logger = logging.getLogger('automation-tool-39')

def get_env_variable(key: str, default: Optional[str] = None) -> str:
    """Retrieve environment variables with fallback safety."""
    value = os.getenv(key, default)
    if value is None:
        logger.warning(f"Environment variable {key} not found.")
        return ""
    return value

def validate_path(path: str) -> bool:
    """Ensure provided path exists for game assets."""
    return os.path.exists(path) and os.access(path, os.R_OK)

def format_log_entry(msg: str, level: str = "INFO") -> str:
    """Standardize log message formatting for console output."""
    return f"[{level.upper()}] | automation-tool-39 | {msg}"

def clean_temp_directory(temp_path: str) -> None:
    """Remove stale assets from the temporary game cache."""
    if not validate_path(temp_path):
        return

    for filename in os.listdir(temp_path):
        file_path = os.path.join(temp_path, filename)
        try:
            if os.path.isfile(file_path):
                os.remove(file_path)
        except OSError as e:
            logger.error(f"Cleanup failed for {file_path}: {e}")