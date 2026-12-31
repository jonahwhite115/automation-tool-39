class AutomationToolError(Exception):
    """Base exception for all automation-tool-39 errors."""
    pass


class ROMLoadError(AutomationToolError):
    """Raised when a game ROM fails to load or parse."""
    def __init__(self, rom_path: str, reason: str):
        self.rom_path = rom_path
        self.reason = reason
        super().__init__(f"Failed to load ROM '{rom_path}': {reason}")


class EmulatorProcessError(AutomationToolError):
    """Raised when the emulator subprocess crashes or fails to start."""
    def __init__(self, emulator_name: str, exit_code: int):
        self.emulator_name = emulator_name
        self.exit_code = exit_code
        super().__init__(f"Emulator '{emulator_name}' exited with code {exit_code}")


class MacroExecutionError(AutomationToolError):
    """Raised when an automated input macro encounters an invalid state."""
    def __init__(self, macro_name: str, step: int, message: str):
        self.macro_name = macro_name
        self.step = step
        super().__init__(f"Macro '{macro_name}' failed at step {step}: {message}")


class StateValidationError(AutomationToolError):
    """Raised when game state validation against expected memory fails."""
    def __init__(self, expected: str, actual: str):
        self.expected = expected
        self.actual = actual
        super().__init__(f"State mismatch: expected {expected}, got {actual}")
