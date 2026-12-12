import logging
import os
from typing import Optional

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger('automation-tool-39')

def get_env_var(key: str, default: Optional[str] = None) -> str:
    """Fetch environment variables with fallback."""
    value = os.getenv(key, default)
    if value is None:
        logger.warning(f"Environment variable {key} not found, using default.")
        return ""
    return value

def validate_path(path: str) -> bool:
    """Verify file system path existence for game assets."""
    return os.path.exists(path) and os.access(path, os.R_OK)

def sanitize_filename(name: str) -> str:
    """Clean string to prevent filesystem errors."""
    return "".join(c for c in name if c.isalnum() or c in (' ', '.', '_')).strip()

def format_log_message(msg: str, level: str = 'INFO') -> str:
    """Standardize log formatting across the tool."""
    return f"[{level.upper()}] {msg}"

def cleanup_temp_files(directory: str) -> int:
    """Remove temporary build files to save space."""
    count = 0
    if not os.path.exists(directory):
        return count
    
    for item in os.listdir(directory):
        item_path = os.path.join(directory, item)
        if os.path.isfile(item_path) and item.endswith('.tmp'):
            os.remove(item_path)
            count += 1
    return count