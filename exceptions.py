from typing import Optional

class AutomationError(Exception):
    """Base exception for all automation-tool-39 errors."""
    def __init__(self, message: str, code: Optional[int] = None) -> None:
        super().__init__(message)
        self.code = code

class GameProcessError(AutomationError):
    """Raised when the target game process is unreachable."""
    pass

class MemoryAccessError(AutomationError):
    """Raised when reading or writing game memory fails."""
    pass

class ConfigurationError(AutomationError):
    """Raised when the tool configuration is invalid."""
    pass

class BotLogicError(AutomationError):
    """Raised when the automation logic encounters an unexpected state."""
    pass

class APIConnectionError(AutomationError):
    """Raised when external API communication fails."""
    pass
