import json
import os
from typing import Any, Dict, Optional

def load_game_data(file_path: str) -> Dict[str, Any]:
    """Loads and parses JSON game configuration or save data."""
    if not os.path.exists(file_path):
        return {}

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return {}

def save_game_data(file_path: str, data: Dict[str, Any]) -> bool:
    """Saves serialized game state to a persistent file."""
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)
        return True
    except IOError:
        return False

def validate_player_stats(stats: Dict[str, Any], required_keys: list) -> bool:
    """Verifies existence of required keys in player stats dict."""
    return all(key in stats for key in required_keys)

def sanitize_name(name: str) -> str:
    """Removes special characters from player or entity names."""
    return "".join(char for char in name if char.isalnum() or char in "_-")