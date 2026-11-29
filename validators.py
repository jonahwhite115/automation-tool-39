def validate_input_config(data):
    """Validates gaming automation configuration inputs."""
    required_fields = ['macro_id', 'delay', 'iterations']
    
    # ensure all keys exist
    if not all(field in data for field in required_fields):
        return False, "Missing mandatory configuration fields"

    # type and range validation for macros
    if not isinstance(data['macro_id'], int) or data['macro_id'] < 0:
        return False, "macro_id must be a non-negative integer"

    # delay sanity check
    if not isinstance(data['delay'], (int, float)) or not (0.01 <= data['delay'] <= 60.0):
        return False, "delay must be a float between 0.01 and 60.0 seconds"

    # iteration count sanity check
    if not isinstance(data['iterations'], int) or not (1 <= data['iterations'] <= 10000):
        return False, "iterations must be an integer between 1 and 10000"

    return True, "validation successful"

def process_event_loop(config_queue):
    """Main processing loop with input sanitization."""
    while True:
        task = config_queue.get()
        if task is None:
            break

        is_valid, msg = validate_input_config(task)
        if not is_valid:
            print(f"Validation error: {msg}")
            continue

        # proceed with execution logic here
        print(f"Executing macro {task['macro_id']}...")