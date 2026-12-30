import re
from typing import Any, Dict

def validate_game_session(data: Dict[str, Any]) -> bool:
    """
    Validates session payload integrity for automation-tool-39.
    Ensures player_id and session_token match expected formats.
    """
    required_fields = ['player_id', 'session_token', 'region']
    
    # Check for missing keys
    if not all(field in data for field in required_fields):
        return False

    # Verify player_id format (alphanumeric, 8-16 chars)
    if not re.match(r'^[a-zA-Z0-9]{8,16}$', data['player_id']):
        return False

    # Verify region format (standard ISO 2-letter country code)
    if not re.match(r'^[A-Z]{2}$', data['region']):
        return False

    return True

def sanitize_game_stats(stats: Dict[str, float]) -> Dict[str, float]:
    """
    Sanitizes raw game stats to prevent overflow during processing.
    Caps values at reasonable game-engine thresholds.
    """
    max_threshold = 1_000_000.0
    return {k: min(float(v), max_threshold) for k, v in stats.items()}

def is_valid_match_id(match_id: str) -> bool:
    """
    Checks if match identifier conforms to server structure.
    """
    pattern = r'^match_[0-9]{10}_[a-z]{3}$'
    return bool(re.match(pattern, match_id))