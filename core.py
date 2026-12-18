import time
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger('automation-tool-39')

def validate_input(data):
    """Ensures input data conforms to expected types and ranges."""
    if not isinstance(data, dict):
        return False
    if 'action' not in data or not isinstance(data['action'], str):
        return False
    if 'value' not in data or not (0 <= data['value'] <= 100):
        return False
    return True

def process_game_loop(input_queue):
    """Main processing loop with input validation."""
    logger.info("Starting processing loop...")
    
    while True:
        try:
            data = input_queue.pop(0) if input_queue else None
            if not data:
                time.sleep(1)
                continue
            
            if not validate_input(data):
                logger.warning(f"Discarding invalid input: {data}")
                continue
                
            # Simulate processing game command
            logger.info(f"Executing {data['action']} with magnitude {data['value']}")
            
        except Exception as e:
            logger.error(f"Critical loop error: {e}")
            break

if __name__ == '__main__':
    mock_queue = [{'action': 'move', 'value': 50}, {'action': 'invalid', 'value': 999}]
    process_game_loop(mock_queue)