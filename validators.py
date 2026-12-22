from typing import Dict, Any, List, Optional

def validate_inventory_capacity(inventory: Dict[str, Any], items_to_add: List[str]) -> bool:
    """
    Checks if the player inventory has sufficient slots for incoming items.
    
    Args:
        inventory: Dictionary containing current capacity and item list.
        items_to_add: List of items to be placed in inventory.
    """
    max_slots = inventory.get("capacity", 20)
    current_items = inventory.get("items", [])
    
    occupied_slots = len(current_items)
    incoming_count = len(items_to_add)
    
    return (occupied_slots + incoming_count) <= max_slots

def filter_items_by_rarity(items: List[Dict[str, Any]], min_rarity_level: int) -> List[Dict[str, Any]]:
    """
    Filters a collection of game items based on a minimum rarity threshold.
    """
    return [item for item in items if item.get("rarity_score", 0) >= min_rarity_level]

def calculate_gear_score(equipped_gear: Dict[str, Any]) -> float:
    """
    Calculates the total gear score based on levels and quality multipliers.
    """
    total_score = 0.0
    for slot, item_data in equipped_gear.items():
        if item_data:
            base_lv = item_data.get("level", 1)
            multiplier = item_data.get("quality_modifier", 1.0)
            total_score += base_lv * multiplier
            
    return round(total_score, 2)

def has_sufficient_resources(player_stats: Dict[str, int], requirements: Dict[str, int]) -> bool:
    """
    Validates if player meets all resource requirements for a game action.
    """
    for resource, amount in requirements.items():
        if player_stats.get(resource, 0) < amount:
            return False
    return True