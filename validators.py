import re
from typing import Dict, Any, Optional

class GamingDataValidator:
    """Validates incoming gaming telemetry and configuration payloads."""
    
    SUPPORTED_REGIONS = {"na-east", "na-west", "eu-central", "asia-east", "sa-east"}
    HANDLE_PATTERN = re.compile(r"^[a-zA-Z0-9_]{3,16}#[0-9]{4,5}$")

    @staticmethod
    def validate_player_tag(tag: str) -> bool:
        """Check if player handle matches standard gaming tag format."""
        return bool(GamingDataValidator.HANDLE_PATTERN.match(tag))

    @classmethod
    def validate_telemetry(cls, payload: Dict[str, Any]) -> Optional[str]:
        """Validate telemetry structure and values, returning error message if invalid."""
        if not isinstance(payload, dict):
            return "Payload must be a dictionary"
            
        player_id = payload.get("player_id")
        if not player_id or not isinstance(player_id, int):
            return "Invalid or missing player_id"
            
        region = payload.get("region")
        if region not in cls.SUPPORTED_REGIONS:
            return f"Unsupported region: {region}"
            
        ping_ms = payload.get("ping_ms")
        if ping_ms is None or not (0 <= ping_ms <= 1000):
            return "Ping must be between 0 and 1000 ms"
            
        fps = payload.get("fps")
        if fps is not None and not (15 <= fps <= 360):
            return "FPS value out of realistic range"
            
        return None

    @staticmethod
    def sanitize_chat_message(message: str, max_length: int = 256) -> str:
        """Trim and clean chat messages for automation input."""
        if not isinstance(message, str):
            return ""
        cleaned = re.sub(r"[\x00-\x1f\x7f-\x9f]", "", message)
        return cleaned.strip()[:max_length]