import logging

logger = logging.getLogger(__name__)

class ValidationError(Exception):
    """Custom exception for gaming automation edge cases."""
    pass

def validate_game_state(state: dict) -> bool:
    """Ensures game state dictionary contains required keys and valid types."""
    required_keys = {'session_id', 'player_coords', 'status'}
    
    try:
        if not isinstance(state, dict):
            raise ValidationError("State must be a dictionary")
        
        if not required_keys.issubset(state.keys()):
            missing = required_keys - state.keys()
            raise ValidationError(f"Missing required keys: {missing}")
            
        if not isinstance(state.get('player_coords'), (list, tuple)):
            raise ValidationError("Invalid player coordinates format")
            
        return True
    except ValidationError as e:
        logger.error(f"Game state validation failed: {e}")
        return False
    except Exception as e:
        logger.critical(f"Unexpected error during state validation: {e}")
        return False

def sanitize_input(user_input: str) -> str:
    """Strips control characters and limits length for gaming inputs."""
    if not isinstance(user_input, str):
        return ""
    
    # Limit input to prevent buffer overflows or malformed command injections
    clean_input = ''.join(char for char in user_input if char.isprintable())
    return clean_input[:256].strip()