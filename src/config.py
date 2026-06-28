from pathlib import Path
from dotenv import load_dotenv
import os

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
IMAGE_DIR = RAW_DATA_DIR / "images"
MESSAGE_DIR = RAW_DATA_DIR / "telegram_messages"
LOG_DIR = BASE_DIR / "logs"

API_ID = os.getenv("TG_API_ID")
API_HASH = os.getenv("TG_API_HASH")

SESSION_NAME = os.getenv(
    "SESSION_NAME",
    "medical_scraper"
)

# Telegram channels
CHANNELS = [
    "@CheMed123",           
    "@lobelia4cosmetics",
    "@tikvahpharma",
]