import logging
import sys
from pathlib import Path

def setup_logger(name: str, log_dir: str = 'logs') -> logging.Logger:
    """Configures a standardized logger for automation-tool-39."""
    path = Path(log_dir)
    path.mkdir(exist_ok=True)

    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )

    # Console output
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # File output
    file_path = path / f"{name}.log"
    file_handler = logging.FileHandler(file_path)
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    return logger

def format_game_event(player_id: str, event_type: str, metadata: dict) -> str:
    """Formats gaming events for consistent logging."""
    meta_str = ', '.join([f"{k}={v}" for k, v in metadata.items()])
    return f"Player: {player_id} | Event: {event_type} | Data: [{meta_str}]"