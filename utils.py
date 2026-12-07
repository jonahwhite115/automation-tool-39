import time
from typing import List, Optional, Union

def format_player_stats(name: str, score: int, level: Optional[int] = None) -> str:
    """Format raw game stats into a display string."""
    level_str = f" (Lvl {level})" if level else ""
    return f"Player: {name} | Score: {score}{level_str}"

def calculate_experience_gain(base_xp: float, multiplier: float) -> int:
    """Calculate total experience points with multiplier.\"""
    return int(base_xp * multiplier)

def get_session_duration(start_time: float) -> float:
    """Return elapsed time in seconds since start_time."""
    return time.time() - start_time

def filter_active_sessions(sessions: List[dict], min_score: int) -> List[dict]:
    """Return sessions exceeding the minimum score threshold."""
    return [s for s in sessions if s.get('score', 0) >= min_score]

def normalize_input(value: Union[str, int]) -> str:
    """Convert various input types to standard string format."""
    return str(value).strip().lower()