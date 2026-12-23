class AutomationError(Exception):
    """Base exception for automation-tool-39 gaming framework."""
    pass


class PerformanceBottleneckError(AutomationError):
    """Raised when frame rendering or input polling exceeds threshold."""
    def __init__(self, message: str, elapsed_ms: float, limit_ms: float) -> None:
        super().__init__(f"{message}: took {elapsed_ms:.2f}ms (limit: {limit_ms:.2f}ms)")
        self.elapsed_ms = elapsed_ms
        self.limit_ms = limit_ms


class MemoryAllocationError(AutomationError):
    """Raised when asset cache exceeds allocated RAM bounds."""
    def __init__(self, resource: str, current_mb: float, max_mb: float) -> None:
        super().__init__(f"Memory limit exceeded for {resource}: {current_mb:.1f}MB / {max_mb:.1f}MB")
        self.current_mb = current_mb
        self.max_mb = max_mb


class ThreadSyncError(AutomationError):
    """Raised during game loop desynchronization across threads."""
    pass


class HookInjectionError(AutomationError):
    """Raised when memory hook or input injector fails."""
    pass
