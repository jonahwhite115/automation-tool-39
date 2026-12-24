import logging
import sys
from datetime import datetime

# Configure gaming automation logging system
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] (%(name)s) %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout)
    ]
)

class AutomationLogger:
    def __init__(self, name: str):
        self.logger = logging.getLogger(name)

    def log_action(self, action: str, status: str, details: str = "") -> None:
        try:
            if not action or not status:
                raise ValueError("Action and status cannot be empty")
            
            message = f"Action: {action} | Status: {status}"
            if details:
                message += f" | Details: {details}"
            
            if status.lower() == "failed":
                self.logger.error(message)
            elif status.lower() == "warning":
                self.logger.warning(message)
            else:
                self.logger.info(message)
                
        except ValueError as e:
            self.logger.error(f"Logging configuration error: {str()}")
        except Exception as e:
            self.logger.critical(f"Unexpected error in logging system: {str(e)}")

    def log_exception(self, exc: Exception, context: str = "") -> None:
        try:
            err_msg = f"Exception occurred in {context}: {type(exc).__name__} - {str(exc)}"
            self.logger.error(err_msg, exc_info=True)
        except Exception as log_err:
            print(f"Critical failure in exception logger: {log_err}", file=sys.stderr)