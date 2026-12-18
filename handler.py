import time
import logging
from functools import wraps

logger = logging.getLogger("automation-tool-39")

def retry_network_operation(max_retries=3, delay=2.0, backoff=2.0):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            current_delay = delay
            for attempt in range(1, max_retries + 1):
                try:
                    return func(*args, **kwargs)
                except (ConnectionError, TimeoutError, IOError) as e:
                    if attempt == max_retries:
                        logger.error(f"Failed {func.__name__} after {max_retries} attempts: {e}")
                        raise
                    logger.warning(f"Retrying {func.__name__} (attempt {attempt}/{max_retries}) in {current_delay}s due to: {e}")
                    time.sleep(current_delay)
                    current_delay *= backoff
            return None
        return wrapper
    return decorator

class NetworkHandler:
    @retry_network_operation(max_retries=3, delay=1.5)
    def fetch_game_server_status(self, endpoint: str) -> dict:
        import urllib.request
        import json
        
        req = urllib.request.Request(
            endpoint,
            headers={"User-Agent": "AutomationTool39-GamingClient"}
        }
        with urllib.request.urlopen(req, timeout=5) as response:
            if response.status == 200:
                return json.loads(response.read().decode("utf-8"))
            raise ConnectionError(f"Unexpected status code: {response.status}")
