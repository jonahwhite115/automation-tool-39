class AutomationError(Exception):
    """Base exception class for all automation-tool-39 errors."""
    pass

class GameProcessError(AutomationError):
    """Raised when the target game process is unreachable."""
    def __init__(self, message: str, pid: int) -> None:
        self.pid = pid
        super().__init__(f"{message} (PID: {pid})")

class MemoryAccessError(AutomationError):
    """Raised when memory read or write operations fail."""
    def __init__(self, address: int, reason: str) -> None:
        self.address = address
        super().__init__(f"Access denied at {hex(address)}: {reason}")

class ConfigurationError(AutomationError):
    """Raised when tool configuration files are invalid."""
    def __init__(self, setting: str, detail: str) -> None:
        self.setting = setting
        super().__init__(f"Invalid config '{setting}': {detail}")

class ScriptExecutionError(AutomationError):
    """Raised when a game script fails to execute."""
    def __init__(self, script_name: str, exit_code: int) -> None:
        self.script_name = script_name
        self.exit_code = exit_code
        super().__init__(f"Script '{script_name}' failed with code {exit_code}")