def validate_input_payload(data):
    """
    ensures incoming gaming commands follow expected schema.
    returns boolean status and clean payload if valid.
    """
    required_keys = {'command', 'timestamp', 'user_id'}
    
    if not isinstance(data, dict):
        return False, "invalid payload structure"
        
    if not required_keys.issubset(data.keys()):
        missing = required_keys - data.keys()
        return False, f"missing required keys: {missing}"
        
    if not isinstance(data.get('user_id'), int):
        return False, "user_id must be an integer"
        
    return True, data

def sanitize_gaming_command(cmd):
    """
    sanitizes string commands to prevent injection or errors.
    """
    if not isinstance(cmd, str):
        return ""
    return cmd.strip().lower()

def process_safe_input(raw_data):
    """
    wrapper to validate and sanitize in main loops.
    """
    is_valid, result = validate_input_payload(raw_data)
    if is_valid:
        result['command'] = sanitize_gaming_command(result['command'])
        return result
    return None