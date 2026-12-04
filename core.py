import logging
from validators import validate_game_input

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger('automation-tool-39')

def process_game_data(raw_data):
    """Main processing loop for incoming game telemetry."""
    while True:
        try:
            user_input = input('Enter command: ')
            if user_input.lower() in ['exit', 'quit']:
                break

            # Validate input against expected format
            is_valid, error = validate_game_input(user_input)
            
            if not is_valid:
                logger.warning(f'Invalid input detected: {error}')
                continue

            # Proceed with processing valid telemetry
            process_event(user_input)
            logger.info('Processing successful')
            
        except KeyboardInterrupt:
            break
        except Exception as e:
            logger.error(f'Unexpected error in loop: {e}')

def process_event(data):
    """Internal logic for state updates."""
    print(f'Applying: {data}')

if __name__ == '__main__':
    process_game_data({})