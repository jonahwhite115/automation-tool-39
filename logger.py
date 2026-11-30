import logging
import sys
import os

def setup_game_logger(name: str) -> logging.Logger:
    """Configures a robust logger for automation tasks."""
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    try:
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        
        # Standard output stream
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)

        # File logging with directory edge case handling
        log_dir = 'logs'
        if not os.path.exists(log_dir):
            os.makedirs(log_dir, exist_ok=True)
            
        file_path = os.path.join(log_dir, f'{name}.log')
        file_handler = logging.FileHandler(file_path)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    except (PermissionError, OSError) as e:
        # Fallback to stderr if file system access fails
        print(f"Critical: Logger initialization failed: {e}", file=sys.stderr)
        logger.setLevel(logging.CRITICAL)
        
    return logger