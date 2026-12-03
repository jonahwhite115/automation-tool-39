from typing import Optional

class AutomationError(Exception):
    """Base exception class for automation-tool-39."""
    def __init__(self, message: str, code: Optional[int] = None) -> None:
        super().__init__(message)
        self.code = code

class GameSessionError(AutomationError):
    """Raised when the game process becomes unresponsive."""
    pass

class InputInjectionError(AutomationError):
    """Raised when mouse or keyboard hooks fail."""
    pass

class ConfigurationError(AutomationError):
    """Raised when JSON settings file is malformed."""
    pass

class ResourceNotFoundError(AutomationError):
    """Raised when a required image or UI element is missing."""
    def __init__(self, element_name: str) -> None:
        message = f"Required UI resource '{element_name}' could not be located."
        super().__init__(message, code=404)