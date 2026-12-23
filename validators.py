import re

class InputValidationError(Exception):
    """Custom exception for game automation input failures."""
    pass

def validate_coordinates(x: int, y: int):
    """Ensures screen coordinates are within valid bounds."""
    if not (0 <= x <= 3840 and 0 <= y <= 2160):
        raise InputValidationError(f"coordinates ({x}, {y}) out of screen bounds")

def validate_action_sequence(sequence: str):
    """Checks if input sequence string is valid format."""
    if not re.match(r"^[WASD]+$", sequence):
        raise InputValidationError(f"invalid command sequence: {sequence}")

def sanitize_input(data: dict):
    """Validates incoming automation payload dictionary."""
    required_keys = {'x', 'y', 'action'}
    if not all(key in data for key in required_keys):
        raise InputValidationError("missing required input fields")
    
    validate_coordinates(data['x'], data['y'])
    validate_action_sequence(data['action'])
    return True