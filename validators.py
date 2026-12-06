from typing import Any, Dict, Optional

def validate_game_state(data: Dict[str, Any]) -> bool:
    """Validates player state structure for automation-tool-39."""
    required_fields = ['player_id', 'session_id', 'timestamp', 'metrics']
    if not all(field in data for field in required_fields):
        return False

    if not isinstance(data.get('metrics'), dict):
        return False

    return True

def sanitize_game_metrics(metrics: Dict[str, Any]) -> Dict[str, float]:
    """Ensures all numerical metrics are valid floats."""
    cleaned = {}
    for key, value in metrics.items():
        try:
            cleaned[key] = float(value)
        except (ValueError, TypeError):
            continue
    return cleaned

def check_session_integrity(session_id: Optional[str]) -> bool:
    """Verifies session identifier formatting requirements."""
    if not session_id or len(session_id) < 8:
        return False
    return session_id.isalnum()