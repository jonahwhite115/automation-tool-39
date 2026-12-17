import os

# Gaming automation configuration defaults
APP_NAME = 'automation-tool-39'

# Directories for resource and data storage
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_DIR = os.path.join(BASE_DIR, 'logs')
DATA_DIR = os.path.join(BASE_DIR, 'data')

# Timing constraints for automation loops
RETRY_DELAY_SECONDS = 5
TIMEOUT_DEFAULT = 30

# Thresholds for resource monitoring
CPU_USAGE_THRESHOLD = 85.0
MEMORY_USAGE_THRESHOLD = 90.0

# Supported gaming client paths
CLIENT_CONFIG_PATH = os.path.join(DATA_DIR, 'client_settings.json')
SCREENSHOT_PATH = os.path.join(DATA_DIR, 'captures')

# User-agent identification
HTTP_HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)',
    'Content-Type': 'application/json'
}

# Operation status codes
STATUS_SUCCESS = 0
STATUS_FAILURE = 1
STATUS_RETRY = 2