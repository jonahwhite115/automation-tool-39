"""Custom exceptions for automation-tool-39 gaming framework."""

from typing import Optional


class AutomationError(Exception):
    """Base exception class for all gaming automation errors."""

    def __init__(self, message: str, error_code: Optional[int] = None) -> None:
        super().__init__(message)
        self.message: str = message
        self.error_code: Optional[int] = error_code


class GameProcessNotFoundError(AutomationError):
    """Raised when the target game process cannot be located in system memory."""

    def __init__(self, process_name: str) -> None:
        super().__init__(f"Game process not found: {process_name}", error_code=1001)
        self.process_name: str = process_name


class PixelColorMismatchError(AutomationError):
    """Raised when expected screen pixel color does not match actual color."""

    def __init__(self, x: int, y: int, expected: str, actual: str) -> None:
        details = f"At ({x}, {y}): expected {expected}, got {actual}"
        super().__init__(f"Pixel color mismatch: {details}", error_code=2001)
        self.x: int = x
        self.y: int = y
        self.expected: str = expected
        self.actual: str = actual


class MacroExecutionError(AutomationError):
    """Raised when a recorded sequence of inputs fails during execution."""

    def __init__(self, step_index: int, reason: str) -> None:
        super().__init__(f"Macro failed at step {step_index}: {reason}", error_code=3001)
        self.step_index: int = step_index
        self.reason: str = reason
