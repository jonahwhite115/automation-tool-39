import time
from typing import List, Dict, Optional

def calculate_macro_timing(actions: List[str], delay: float = 0.5) -> List[Dict[str, float]]:
    """
    Calculate execution timestamps for a sequence of gaming macros.

    Args:
        actions: List of macro action names.
        delay: Seconds between each action.

    Returns:
        A list of dictionaries containing action name and execution offset.
    """
    schedule: List[Dict[str, float]] = []
    for index, action in enumerate(actions):
        schedule.append({
            "action": action,
            "offset": index * delay
        })
    return schedule

def format_player_stats(stats: Dict[str, int]) -> str:
    """
    Convert raw player statistics into a display-ready string.

    Args:
        stats: Dictionary of attribute names and integer values.

    Returns:
        Formatted string representing the stats.
    """
    formatted: List[str] = [f"{k.capitalize()}: {v}" for k, v in stats.items()]
    return " | ".join(formatted)

def get_session_duration(start_time: float) -> str:
    """
    Determine elapsed time since session start.

    Args:
        start_time: Unix timestamp of session start.

    Returns:
        Human-readable duration string.
    """
    duration: int = int(time.time() - start_time)
    minutes: int = duration // 60
    seconds: int = duration % 60
    return f"{minutes}m {seconds}s"