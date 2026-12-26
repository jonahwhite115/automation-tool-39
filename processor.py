from typing import Dict, List, Optional, Any

class GameDataProcessor:
    """Processes raw telemetry and game state data for automation-tool-39."""

    def __init__(self, default_timeout: int = 30) -> None:
        """Initialize the processor with timeout settings."""
        self.default_timeout: int = default_timeout
        self.active_sessions: Dict[str, Dict[str, Any]] = {}

    def parse_payload(self, raw_data: bytes) -> Optional[Dict[str, Any]]:
        """Parse incoming raw game telemetry bytes into structured dictionaries."""
        if not raw_data:
            return None
        
        try:
            decoded_string = raw_data.decode('utf-8')
            parsed_records: Dict[str, Any] = {
                "length": len(decoded_string),
                "content": decoded_string.strip(),
                "status": "parsed"
            }
            return parsed_records
        except UnicodeDecodeError:
            return None

    def filter_events(self, events: List[Dict[str, Any]], threshold: float) -> List[Dict[str, Any]]:
        """Filter gaming event streams based on a performance threshold."""
        filtered_list: List[Dict[str, Any]] = []
        
        for event in events:
            score = event.get("score", 0.0)
            if score >= threshold:
                filtered_list.append(event)
                
        return filtered_list

    def aggregate_metrics(self, session_id: str, metrics: List[float]) -> float:
        """Calculate average metric value for an active gaming session."""
        if not metrics:
            return 0.0
            
        total = sum(metrics)
        average = total / len(metrics)
        
        self.active_sessions[session_id] = {
            "last_average": average,
            "sample_count": len(metrics)
        }
        
        return average
