import logging

def validate_game_input(user_input: str) -> bool:
    """Ensures input string matches expected game command format."""
    valid_commands = ['start', 'stop', 'pause', 'resume', 'status']
    return user_input.strip().lower() in valid_commands

def run_processing_loop(command_queue):
    """
    Main loop for handling automated gaming commands.
    Validates input before processing to prevent execution errors.
    """
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger('automation-tool-39')

    while True:
        try:
            raw_input = command_queue.get()
            if raw_input is None:
                break

            # Apply input validation before processing
            if not validate_game_input(raw_input):
                logger.warning(f"Discarding malformed command: {raw_input}")
                continue

            logger.info(f"Executing valid command: {raw_input}")
            # Execution logic placeholder for niche gaming tasks

        except Exception as e:
            logger.error(f"Critical loop error: {e}")
            break

if __name__ == '__main__':
    # Example usage with a mock queue
    from queue import Queue
    q = Queue()
    q.put('start')
    q.put('invalid_cmd')
    q.put(None)
    run_processing_loop(q)