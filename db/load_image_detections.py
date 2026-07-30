
from pathlib import Path

import pandas as pd
from sqlalchemy import text

from db.database import get_engine


CSV_FILE = Path("data/processed/yolo_detections.csv")


def main():

    if not CSV_FILE.exists():
        print(f"CSV file not found: {CSV_FILE}")
        return

    df = pd.read_csv(CSV_FILE)

    print(f"Found {len(df)} detections.")

    engine = get_engine()

    insert_query = text("""
        INSERT INTO raw.image_detections (

            message_id,
            channel_name,
            detected_class,
            confidence_score,
            image_category,
            image_path

        )

        VALUES (

            :message_id,
            :channel_name,
            :detected_class,
            :confidence_score,
            :image_category,
            :image_path

        )

        ON CONFLICT (message_id)

        DO UPDATE SET

            channel_name = EXCLUDED.channel_name,
            detected_class = EXCLUDED.detected_class,
            confidence_score = EXCLUDED.confidence_score,
            image_category = EXCLUDED.image_category,
            image_path = EXCLUDED.image_path;
    """)

    with engine.begin() as conn:
        conn.execute(insert_query, df.to_dict("records"))

    print("Successfully loaded image detections into PostgreSQL!")


if __name__ == "__main__":
    main()