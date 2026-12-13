import logging

logger = logging.getLogger('automation-tool-39')

class GamingProcessorError(Exception):
    """Base exception for gaming automation processor errors."""
    pass

class InvalidPayloadError(GamingProcessorError):
    """Raised when game state payload is malformed or missing fields."""
    pass

class ActionExecutionError(GamingProcessorError):
    """Raised when an automated in-game action fails to execute."""
    pass

def process_game_state(payload: dict) -> bool:
    """Safely processes incoming game state data with edge case handling."""
    if not isinstance(payload, dict):
        logger.error(f'Received non-dictionary payload type: {type(payload)}')
        raise InvalidPayloadError('Payload must be a dictionary')

    required_keys = ['player_id', 'action', 'coordinates']
    for key in required_keys:
        if key not in payload:
            logger.warning(f'Missing required payload key: {key}')
            raise InvalidPayloadError(f'Missing required key: {key}')

    coords = payload.get('coordinates')
    if not isinstance(coords, (list, tuple)) or len(coords) != 2:
        logger.error(f'Invalid coordinates format: {coords}')
        raise InvalidPayloadError('Coordinates must be a 2-item list or tuple')

    try:
        execute_action(payload['action'], coords)
    except Exception as err:
        logger.exception('Unexpected error during game action execution')
        raise ActionExecutionError(f'Failed to execute action: {err}') from err

    logger.info(f'Successfully processed action {payload["action"]} for player {payload["player_id"]}')
    return True

def execute_action(action: str, coordinates: list) -> None:
    """Simulates execution of a gaming action."""
    if action == 'crash_game':
        raise RuntimeError('Simulated game engine crash')
    logger.debug(f'Executing {action} at {coordinates}')