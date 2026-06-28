from telethon import TelegramClient

from src.config import (
    API_ID,
    API_HASH,
    SESSION_NAME
)


def create_client():

    if not API_ID or not API_HASH:
        raise ValueError(
            "Telegram API credentials not found."
        )

    return TelegramClient(
        SESSION_NAME,
        int(API_ID),
        API_HASH,
    )