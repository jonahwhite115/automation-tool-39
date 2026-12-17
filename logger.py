import logging
from logging.handlers import RotatingFileHandler
import os

def setup_logger(name: str, log_file: str = "automation.log") -> logging.Logger:
    """Initializes a rotating file logger for gaming automation tasks."""
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    # Prevent duplicate handlers if setup is called multiple times
    if not logger.handlers:
        # Format: 2023-10-27 10:00:00 - MODULE_NAME - LEVEL - MESSAGE
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')

        # Rotate at 5MB, keep 3 historical log files
        handler = RotatingFileHandler(
            log_file, 
            maxBytes=5 * 1024 * 1024, 
            backupCount=3
        )
        handler.setFormatter(formatter)
        
        # Output to console for real-time monitoring during sessions
        console = logging.StreamHandler()
        console.setFormatter(formatter)

        logger.addHandler(handler)
        logger.addHandler(console)

    return logger