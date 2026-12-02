import logging

def validate_game_input(data):
    """Validates player action dictionary structure and bounds."""
    required_keys = {'action_id', 'intensity', 'timestamp'}
    if not isinstance(data, dict) or not required_keys.issubset(data.keys()):
        return False
    if not (0 <= data['intensity'] <= 100):
        return False
    return True

def process_game_loop(queue):
    """Main processing loop with input validation."""
    logger = logging.getLogger('automation-tool-39')
    
    while True:
        try:
            payload = queue.get()
            if payload is None:
                break
            
            if not validate_game_input(payload):
                logger.warning(f"Invalid input rejected: {payload}")
                continue
            
            # Execution of valid automated game logic
            logger.info(f"Processing action {payload['action_id']}")
            
        except Exception as e:
            logger.error(f"Unexpected error in loop: {e}")
            continue

if __name__ == "__main__":
    # Example usage for automated game processing
    import queue
    event_queue = queue.Queue()
    event_queue.put({'action_id': 101, 'intensity': 50, 'timestamp': 123456})
    event_queue.put(None)
    process_game_loop(event_queue)