CREATE TABLE IF NOT EXISTS raw.image_detections (

    message_id BIGINT PRIMARY KEY,

    channel_name TEXT,

    detected_class TEXT,

    confidence_score FLOAT,

    image_category TEXT,

    image_path TEXT

);