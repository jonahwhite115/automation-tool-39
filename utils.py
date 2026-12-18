import json
from typing import Dict, Any, List

def load_game_config(filepath: str) -> Dict[str, Any]:
    """Load and parse gaming configuration from JSON file."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            config = json.load(f)
        return config
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid configuration format: {e}")

def normalize_player_scores(raw_scores: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Normalize player scores and stats for the automation pipeline."""
    normalized = []
    for entry in raw_scores:
        player_id = entry.get('id')
        score = entry.get('score', 0)
        if not player_id:
            continue
        
        normalized.append({
            'player_id': str(player_id),
            'score': max(0, int(score)),
            'active': bool(entry.get('active', True))
        })
    
    return sorted(normalized, key=lambda x: x['score'], reverse=True)

def filter_high_performers(scores: List[Dict[str, Any]], threshold: int = 1000) -> List[Dict[str, Any]]:
    """Filter players exceeding the specified performance threshold."""
    return [player for player in scores if player.get('score', 0) >= threshold]
