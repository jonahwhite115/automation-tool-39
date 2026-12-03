import re

class InputValidator:
    """
    Validates user input for game automation actions.
    """
    
    @staticmethod
    def validate_coordinates(coords: str) -> bool:
        """
        Checks if input matches format 'x,y' where x and y are positive integers.
        """
        pattern = r'^\d+,\d+$'
        return bool(re.match(pattern, coords.strip()))

    @staticmethod
    def validate_interval(value: str) -> bool:
        """
        Ensures automation interval is a reasonable positive integer.
        """
        try:
            num = int(value)
            return 0 < num <= 3600
        except ValueError:
            return False

    @staticmethod
    def validate_action_type(action: str) -> bool:
        """
        Verifies if the action is a supported game command.
        """
        allowed_actions = {'click', 'move', 'drag', 'wait'}
        return action.lower() in allowed_actions

def run_validation_check(data: dict) -> bool:
    """
    Main loop helper to process input validation rules.
    """
    v = InputValidator()
    if not v.validate_action_type(data.get('action', '')):
        return False
    if not v.validate_coordinates(data.get('coords', '0,0')):
        return False
    if not v.validate_interval(data.get('delay', '1')):
        return False
    return True