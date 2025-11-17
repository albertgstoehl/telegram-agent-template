"""Environment configuration."""
import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# Required configuration
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
if not TELEGRAM_BOT_TOKEN:
    raise ValueError("TELEGRAM_BOT_TOKEN not set in environment")

# User authorization (comma-separated list of Telegram user IDs)
ALLOWED_USER_IDS_STR = os.getenv("ALLOWED_USER_IDS")
if not ALLOWED_USER_IDS_STR:
    raise ValueError("ALLOWED_USER_IDS not set in environment")
ALLOWED_USER_IDS = [uid.strip() for uid in ALLOWED_USER_IDS_STR.split(",")]

# Optional configuration with defaults
DATA_DIR = Path(os.getenv("DATA_DIR", "./data"))
DATA_DIR.mkdir(parents=True, exist_ok=True)

# Claude credentials read from ~/.claude/.credentials.json automatically
# No need to configure here
