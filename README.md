# automation-tool-39

A high-performance Python-based automation suite designed to streamline repetitive tasks in competitive PC gaming. It utilizes low-level input injection and image recognition to ensure consistent execution of game macros and UI workflows.

## Features

*   **Pixel-Perfect Detection:** Uses OpenCV-based template matching to trigger actions based on real-time screen states.
*   **Humanized Input Emulation:** Implements randomized jitter and latency profiles for keyboard/mouse emulation to bypass basic detection heuristics.
*   **Event-Driven Macros:** Supports complex key sequences triggered by game-specific sounds or visual indicators.
*   **Low-Overhead Engine:** Written with optimized Python loops and multi-threading to maintain a sub-5ms input response time.

## Installation

Ensure you have Python 3.9+ installed. Clone the repository and install the required dependencies:

```bash
git clone https://github.com/Developer/automation-tool-39.git
cd automation-tool-39
pip install -r requirements.txt
```

*Note: You may need to run your terminal as Administrator to allow the tool to interface with game processes.*

## Usage

Define your target patterns in the `assets/` folder and configure your automation sequence in `config.yaml`. To launch the engine, run:

```bash
python main.py --config config.yaml --mode active
```

The script will begin scanning the active window for specified UI elements. Press `Ctrl+C` in the terminal to terminate the process and release mouse control immediately.

## Disclaimer
This tool is for educational and personal automation purposes only. Always check the Terms of Service of your specific game to ensure compliance with third-party software policies.

## License
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Distributed under the MIT License. See `LICENSE` for more information.