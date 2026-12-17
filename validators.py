import logging

# Input validation for gaming automation inputs
def validate_game_input(data: dict) -> bool:
    """
    Ensures user provided inputs for coordinates and delay exist 
    and are within reasonable bounds for the automation tool.
    """
    required_fields = ['x', 'y', 'delay']
    
    try:
        # Check for missing keys
        if not all(key in data for key in required_fields):
            logging.error("Missing required input parameters")
            return False

        # Validate coordinate constraints
        if not (0 <= data['x'] <= 3840 and 0 <= data['y'] <= 2160):
            logging.error("Coordinates out of screen bounds")
            return False

        # Validate timing constraint
        if not (0.1 <= data['delay'] <= 60.0):
            logging.error("Delay value outside permissible range")
            return False

        return True
    except (TypeError, ValueError) as e:
        logging.error(f"Data validation error: {e}")
        return False

def sanitize_input_string(value: str) -> str:
    """
    Removes potentially malicious characters from input strings.
    """
    return ''.join(char for char in value if char.isalnum())
