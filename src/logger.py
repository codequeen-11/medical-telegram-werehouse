"""
Centralized logging configuration for the Telegram scraper.
"""

import logging
from datetime import datetime
from pathlib import Path

from src.config import LOG_DIR

# Create logs directory if it doesn't exist
Path(LOG_DIR).mkdir(parents=True, exist_ok=True)

# Log file name
today = datetime.now().strftime("%Y-%m-%d")
log_file = LOG_DIR / f"scrape_{today}.log"

# Create logger
logger = logging.getLogger("telegram_scraper")
logger.setLevel(logging.INFO)

# Avoid duplicate handlers when restarting
if not logger.handlers:

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    # File handler
    file_handler = logging.FileHandler(
        log_file,
        encoding="utf-8"
    )
    file_handler.setFormatter(formatter)

    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

