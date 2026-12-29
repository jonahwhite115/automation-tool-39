"""
Custom exceptions for automation-tool-39 (gaming niche).
"""

class GamingAutomationError(Exception):
    """Base exception for all gaming automation errors."""
    def __init__(self, message: str, error_code: int = 1000):
        super().__init__(message)
        self.error_code = error_code
        self.message = message


class GameProcessNotFoundError(GamingAutomationError):
    """Raised when the target game process cannot be located in memory."""
    def __init__(self, process_name: str):
        super().__init__(f"Game process '{process_name}' not found or inaccessible.", 1001)
        self.process_name = process_name


class ScreenCaptureError(GamingAutomationError):
    """Raised when frame capture or screen region analysis fails."""
    def __init__(self, reason: str):
        super().__init__(f"Failed to capture screen region: {reason}", 1002)
        self.reason = reason


class PixelColorMismatchError(GamingAutomationError):
    """Raised when an expected pixel color assertion fails during state checks."""
    def __init__(self, x: int, y: int, expected: str, actual: str):
        super().__init__(f"Pixel mismatch at ({x}, {y}): expected {expected}, got {actual}", 1003)
        self.x = x
        self.y = y
        self.expected = expected
        self.actual = actual


class MacroExecutionError(GamingAutomationError):
    """Raised when a recorded sequence of inputs fails to execute properly."""
    def __init__(self, step_index: int, details: str):
        super().__init__(f"Macro execution failed at step {step_index}: {details}", 1004)
        self.step_index = step_index
        self.details = details
