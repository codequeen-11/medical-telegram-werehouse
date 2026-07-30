"""
Load raw Telegram JSON data into PostgreSQL.
"""

import json
from pathlib import Path

from sqlalchemy import text

# from database import get_engine
from db.database import get_engine, initialize_database


# Directory containing scraped JSON files
DATA_DIR = Path("data/raw/telegram_messages")


def get_json_files():
    """
    Find all JSON files in the raw data lake.
    """
    return list(DATA_DIR.glob("*/*.json"))


def load_messages(filepath):
    """
    Read one JSON file and return a list of messages.
    """
    with open(filepath, "r", encoding="utf-8") as file:
        return json.load(file)


def insert_messages(engine, messages):
    """
    Insert messages into PostgreSQL.
    Duplicate records are ignored.
    """

    insert_query = text("""
        INSERT INTO raw.telegram_messages (
            message_id,
            channel_name,
            message_date,
            message_text,
            views,
            forwards,
            has_media,
            image_path
        )
        VALUES (
            :message_id,
            :channel_name,
            :message_date,
            :message_text,
            :views,
            :forwards,
            :has_media,
            :image_path
        )

        ON CONFLICT (message_id, channel_name)
        DO NOTHING;
    """)

    with engine.begin() as connection:
        connection.execute(insert_query, messages)


def main():

    engine = get_engine()

    files = get_json_files()

    if not files:
        print("No JSON files found.")
        return

    print(f"\nFound {len(files)} JSON files\n")

    total_messages = 0

    for file in files:

        messages = load_messages(file)

        insert_messages(engine, messages)

        print(f"Loaded {len(messages)} messages from {file.name}")

        total_messages += len(messages)

    print("\n" + "-" * 50)
    print(f"Successfully loaded {total_messages} messages.")
    print("-" * 50)


if __name__ == "__main__":
    main()