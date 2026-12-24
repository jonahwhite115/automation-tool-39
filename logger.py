import logging
from logging.handlers import RotatingFileHandler
import os

def setup_logger(name: str, log_file: str = "gaming_automation.log") -> logging.Logger:
    """Configure and return a logger with rotation for gaming automation."""
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    
    # Prevent duplicate handlers if setup is called multiple times
    if logger.hasHandlers():
        return logger
        
    log_dir = "logs"
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)
        
    file_path = os.path.join(log_dir, log_file)
    
    # Setup rotating file handler (5MB per file, max 3 backup files)
    file_handler = RotatingFileHandler(
        file_path, maxBytes=5 * 1024 * 1024, backupCount=3, encoding="utf-8"
    )
    file_handler.setLevel(logging.INFO)
    
    # Setup console handler for real-time monitoring
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    
    # Define log format suitable for debugging gaming automation
    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)
    
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    return logger

# Global logger instance for gaming automation
game_logger = setup_logger("automation-tool-39")
