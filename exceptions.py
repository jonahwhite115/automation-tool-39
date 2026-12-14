"""Custom exceptions for network operations and retry logic in automation-tool-39."""

class NetworkError(Exception):
    """Base exception raised for network-related failures during gaming automation."""
    pass

class RateLimitError(NetworkError):
    """Raised when the remote server indicates a rate limit has been reached."""
    def __init__(self, message: str, retry_after: int = 5):
        super().__init__(message)
        self.retry_after = retry_after

class ConnectionTimeoutError(NetworkError):
    """Raised when a network operation exceeds the allowed time limit."""
    pass

class MaxRetriesExceededError(NetworkError):
    """Raised when all retry attempts for a network operation have failed."""
    def __init__(self, message: str, attempts: int):
        super().__init__(message)
        self.attempts = attempts
