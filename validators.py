from typing import Any, Dict, Optional

class GameInputValidator:
    """Validates player commands and configuration payloads for automation-tool-39."""
    
    SUPPORTED_COMMANDS = {"move", "attack", "defend", "inventory", "cast"}
    MAX_COORD = 9999
    MIN_COORD = 0

    @staticmethod
    text_command(raw_input: str) -> Optional[str]:
        """Sanitize and validate raw text command from game socket."""
        if not isinstance(raw_input, str):
            return None
        cleaned = raw_input.strip().lower()
        if cleaned in GameInputValidator.SUPPORTED_COMMANDS:
            return cleaned
        return None

    @staticmethod
    payload(data: Dict[str, Any]) -> bool:
        """Validate incoming game state action payload structure."""
        if not isinstance(data, dict):
            return False
            
        action = data.get("action")
        if action not in GameInputValidator.SUPPORTED_COMMANDS:
            return False
            
        coordinates = data.get("coordinates")
        if coordinates:
            if not isinstance(coordinates, tuple) or len(coordinates) != 2:
                return False
            x, y = coordinates
            if not (GameInputValidator.MIN_COORD <= x <= GameInputValidator.MAX_COORD):
                return False
            if not (GameInputValidator.MIN_COORD <= y <= GameInputValidator.MAX_COORD):
                return False
                
        return True
