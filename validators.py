import re

class ValidationError(Exception):
    """Custom exception for input validation failures in gaming automation."""
    pass

def validate_game_input(data: dict) -> bool:
    """
    Validates core input structure for automation tasks.
    Ensures 'action' and 'delay' fields meet constraints.
    """
    required_keys = {'action', 'delay'}
    
    # Check for missing keys
    if not all(key in data for key in required_keys):
        raise ValidationError(f"Missing required input keys: {required_keys - data.keys()}")

    # Validate action pattern (alphanumeric underscore)
    if not re.match(r"^[a-z0-9_]+$", data['action']):
        raise ValidationError(f"Invalid action identifier: {data['action']}")

    # Validate delay constraints
    if not isinstance(data['delay'], (int, float)) or not (0 < data['delay'] <= 60):
        raise ValidationError("Delay must be a float/int between 0 and 60 seconds")

    return True

def process_safe_input(raw_data: dict):
    """
    Main wrapper to validate input before processing tasks.
    """
    try:
        if validate_game_input(raw_data):
            return True
    except ValidationError as e:
        # Log validation failure logic would go here
        return False
    return False