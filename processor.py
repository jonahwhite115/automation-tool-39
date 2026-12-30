from typing import List, Dict, Optional

class GameStateProcessor:
    """Processes game state data for automation-tool-39."""

    def __init__(self, threshold: float = 0.5) -> None:
        self.threshold: float = threshold
        self.history: List[Dict[str, float]] = []

    def update_metrics(self, data: Dict[str, float]) -> None:
        """Stores incoming metrics and maintains history size."""
        self.history.append(data)
        if len(self.history) > 100:
            self.history.pop(0)

    def analyze_performance(self) -> Optional[float]:
        """Calculates the average metric value from history."""
        if not self.history:
            return None
        
        total = sum(d.get('fps', 0.0) for d in self.history)
        return total / len(self.history)

    def validate_state(self, current_fps: float) -> bool:
        """Checks if current performance meets threshold requirements."""
        return current_fps >= self.threshold