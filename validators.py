import logging

# Input validation for gaming automation actions

def validate_game_input(data: dict) -> bool:
    """Checks if input data contains required gaming parameters."""
    required_fields = ['action_id', 'intensity', 'duration']
    
    try:
        for field in required_fields:
            if field not in data:
                logging.error(f"Missing field: {field}")
                return False
        
        if not (0 <= data['intensity'] <= 100):
            logging.error("Intensity must be between 0 and 100")
            return False
            
        if not isinstance(data['duration'], (int, float)) or data['duration'] <= 0:
            logging.error("Duration must be a positive number")
            return False
            
        return True
    except Exception as e:
        logging.error(f"Validation failure: {e}")
        return False

def sanitize_input(data: dict) -> dict:
    """Ensures input data conforms to expected types."""
    return {
        "action_id": str(data.get("action_id", "unknown")),
        "intensity": int(data.get("intensity", 0)),
        "duration": float(data.get("duration", 1.0))
    }