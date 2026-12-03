import logging
from logging.handlers import RotatingFileHandler
import os

def setup_logger(name: str = 'automation-tool', log_file: str = 'app.log'):
    """Initializes a rotating file logger for the automation tool."""
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    # Prevent duplicate handlers if re-initialized
    if not logger.handlers:
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )

        # Rotate files at 5MB, keep 3 backups
        handler = RotatingFileHandler(
            log_file,
            maxBytes=5*1024*1024,
            backupCount=3
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)

        # Also output to console for easier debugging
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)

    return logger

# Global logger instance for the tool
logger = setup_logger()