class AutomationError(Exception):
    """Base exception for automation-tool-39."""
    pass

class ConnectionTimeoutError(AutomationError):
    """Raised when game client fails to respond."""
    pass

class ConfigurationError(AutomationError):
    """Raised when user settings are invalid."""
    pass

class MemoryAccessError(AutomationError):
    """Raised during failed game memory read operations."""
    pass

class ProcessNotFoundError(AutomationError):
    """Raised when the target game process is missing."""
    pass

def handle_automation_error(exc: Exception) -> None:
    """Standardized exception formatting for logs."""
    if isinstance(exc, AutomationError):
        print(f"[!] Automation Error: {exc}")
    else:
        print(f"[!] Unexpected System Error: {exc}")