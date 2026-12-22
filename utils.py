import json
import os
from typing import Dict, Any, Optional

def load_game_state(file_path: str) -> Dict[str, Any]:
    """Loads game state from a JSON file."""
    if not os.path.exists(file_path):
        return {}
    
    try:
        with open(file_path, 'r') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return {}

def save_game_state(data: Dict[str, Any], file_path: str) -> bool:
    """Persists game state to a JSON file."""
    try:
        with open(file_path, 'w') as f:
            json.dump(data, f, indent=4)
        return True
    except IOError:
        return False

def sanitize_player_name(name: str) -> str:
    """Removes non-alphanumeric characters for filenames."""
    return "".join(char for char in name if char.isalnum())

def format_session_duration(seconds: float) -> str:
    """Converts raw seconds into readable timestamps."""
    minutes, seconds = divmod(int(seconds), 60)
    hours, minutes = divmod(minutes, 60)
    return f"{hours:02}:{minutes:02}:{seconds:02}"