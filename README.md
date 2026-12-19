# Automation-Tool-39

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

Automation-Tool-39 is a high-performance Python framework designed to streamline resource gathering and inventory management in modern MMORPGs. It leverages low-level input simulation and computer vision to execute complex grinding cycles without requiring direct memory access or API hooks.

## Key Features

*   **OpenCV Pattern Matching:** Accurately identifies UI elements, loot nodes, and enemy health bars using real-time screen analysis with adjustable confidence thresholds.
*   **Adaptive Pathfinding:** Utilizes a customizable waypoint system that incorporates randomized movement offsets and variable delays to mimic human input patterns.
*   **Multi-Client Management:** Includes a built-in socket server to synchronize actions across multiple game instances, allowing for coordinated group activities or shared trade tasks.
*   **Non-Invasive Input:** Emulates keyboard and mouse signals at the driver level to ensure compatibility with games that employ basic anti-cheat polling.

## Installation

Ensure you have Python 3.9+ installed on your system. It is recommended to use a virtual environment.

```bash
git clone https://github.com/Developer/automation-tool-39.git
cd automation-tool-39
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`
pip install -r requirements.txt
```

## Quick Start

The following example demonstrates how to initialize the controller and start a basic resource-checking loop:

```python
from core.controller import GameBot

# Initialize the engine for a specific game window
bot = GameBot(target_window="Aetheria Online")

# Execute a gathering sequence
if bot.locate_ui_element("inventory_full_icon"):
    bot.teleport_to_base()
    bot.deposit_items()
else:
    bot.navigate_to_waypoint("iron_mine_alpha")
    bot.interact_with_node("ore_vein")
```

## License

This project is licensed under the MIT License - see the LICENSE file for details.