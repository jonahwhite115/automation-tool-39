import functools
from typing import Dict, Any, List

class DataProcessor:
    def __init__(self):
        # cache for expensive game state calculations
        self._cache: Dict[str, Any] = {}

    @functools.lru_cache(maxsize=128)
    def calculate_frame_delta(self, frame_id: int) -> float:
        """computes movement delta with memoization"""
        return float(frame_id * 0.016)

    def batch_process_entities(self, entities: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """optimized generator processing for high frequency updates"""
        return [self._transform(e) for e in entities]

    def _transform(self, entity: Dict[str, Any]) -> Dict[str, Any]:
        """lightweight entity state normalization"""
        entity['processed'] = True
        entity['ts'] = self.calculate_frame_delta(entity.get('fid', 0))
        return entity

    def clear_cache(self) -> None:
        """flush lru cache to prevent memory leaks"""
        self.calculate_frame_delta.cache_clear()