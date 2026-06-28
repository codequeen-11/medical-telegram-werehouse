"""
Telegram Scraper

Task 1 - Extract messages from Ethiopian medical Telegram channels.
"""

import asyncio
from datetime import datetime

from src.storage import save_json, download_image
from src.config import IMAGE_DIR

from src.telegram_client import create_client
from src.config import CHANNELS, MESSAGE_DIR
from src.logger import logger
from src.storage import save_json
from src.utils import sanitize_channel_name


async def scrape_channel(client, channel: str, limit: int = 100):
    """
    Scrape messages from a single Telegram channel.

    Returns:
        List[dict]
    """

    logger.info(f"Scraping channel: {channel}")

    entity = await client.get_entity(channel)

    messages = []

    async for message in client.iter_messages(entity, limit=limit):
        image_path = await download_image(
    client,
    message,
    sanitize_channel_name(channel),
    IMAGE_DIR
)
        if image_path:
         logger.info(
        f"Downloaded image for message {message.id}"
    )

        message_data = {
            "message_id": message.id,
            "channel_name": channel,
            "message_date": message.date.isoformat(),
            "message_text": message.message or "",
            "views": message.views or 0,
            "forwards": message.forwards or 0,
            "has_media": message.media is not None,
            "image_path": image_path,
        }

        messages.append(message_data)

    logger.info(
        f"Collected {len(messages)} messages from {channel}"
    )

    return messages


async def main():

    client = create_client()

    async with client:

        for channel in CHANNELS:

            try:

                messages = await scrape_channel(
                    client,
                    channel,
                    limit=100,
                )

                today = datetime.now().strftime("%Y-%m-%d")

                output_file = (
                    MESSAGE_DIR
                    / today
                    / f"{sanitize_channel_name(channel)}.json"
                )

                save_json(messages, output_file)

                logger.info(
                    f"Saved {len(messages)} messages to {output_file}"
                )

            except Exception as e:

                logger.error(
                    f"Failed to scrape {channel}: {e}"
                )



if __name__ == "__main__":
    asyncio.run(main())

