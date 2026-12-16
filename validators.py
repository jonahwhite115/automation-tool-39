from typing import List, Optional

def validate_game_config(settings: dict) -> bool:
    """Validate gaming environment configuration settings.

    Args:
        settings: Dictionary containing game launch parameters.

    Returns:
        bool: True if configuration is valid, False otherwise.
    """
    required_keys: List[str] = ['resolution', 'fps_limit', 'render_api']
    return all(key in settings for key in required_keys)

def sanitize_input_string(user_input: Optional[str]) -> str:
    """Clean user-provided gaming strings to prevent injection.

    Args:
        user_input: The raw string from the user interface.

    Returns:
        str: A cleaned and stripped string ready for engine use.
    """
    if not user_input:
        return ""
    return str(user_input).strip().replace(";", "")

def check_resource_bounds(value: int, min_val: int, max_val: int) -> int:
    """Clamp numeric values within defined hardware boundaries.

    Args:
        value: Current setting value to check.
        min_val: Absolute minimum allowed.
        max_val: Absolute maximum allowed.

    Returns:
        int: The clamped value within range.
    """
    return max(min_val, min(value, max_val))