class AutomationError(Exception):
    """Base exception for the automation tool."""
    pass

class GameProcessError(AutomationError):
    """Raised when the game process is unreachable."""
    pass

class ConfigurationError(AutomationError):
    """Raised when required config settings are missing."""
    pass

class InputInjectionError(AutomationError):
    """Raised when keyboard or mouse input fails."""
    pass

def handle_automation_exception(e: Exception):
    """Log and identify specific error types for recovery."""
    if isinstance(e, GameProcessError):
        print(f"Critical: Game process lost: {e}")
    elif isinstance(e, ConfigurationError):
        print(f"Warning: Invalid configuration provided: {e}")
    elif isinstance(e, InputInjectionError):
        print(f"Error: Failed to simulate inputs: {e}")
    else:
        print(f"Unexpected system error occurred: {e}")

if __name__ == '__main__':
    # Validation of exception types
    try:
        raise GameProcessError("Game client not found")
    except AutomationError as err:
        handle_automation_exception(err)