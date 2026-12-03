import json
import os
from typing import Any, Dict

def load_game_data(file_path: str) -> Dict[str, Any]:
    """Loads and parses game state from json."""
    if not os.path.exists(file_path):
        return {}
    
    try:
        with open(file_path, 'r') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return {}

def save_game_data(data: Dict[str, Any], file_path: str) -> bool:
    """Persists game dictionary to local storage."""
    try:
        with open(file_path, 'w') as f:
            json.dump(data, f, indent=4)
        return True
    except IOError:
        return False

def sanitize_player_stats(stats: Dict[str, Any]) -> Dict[str, Any]:
    """Enforces data bounds for numeric stats."""
    sanitized = stats.copy()
    for key, value in sanitized.items():
        if isinstance(value, (int, float)):
            sanitized[key] = max(0, min(value, 9999))
    return sanitized