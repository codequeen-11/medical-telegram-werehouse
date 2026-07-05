from sqlalchemy import text


def initialize_database(engine):

    with engine.begin() as conn:

        conn.execute(text("""
            CREATE SCHEMA IF NOT EXISTS raw;
        """))

        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS raw.telegram_messages (

                message_id BIGINT NOT NULL,

                channel_name TEXT NOT NULL,

                message_date TIMESTAMPTZ,

                message_text TEXT,

                views INTEGER,

                forwards INTEGER,

                has_media BOOLEAN,

                image_path TEXT,

                PRIMARY KEY (
                    message_id,
                    channel_name
                )
            );
        """))

    print("Database initialized successfully.")


-- from sqlalchemy import text

-- def initialize_database(engine):
--     """
--     Create the raw schema and tables.
--     """

--     print("Initializing database...")

--     with engine.begin() as conn:

--         conn.execute(text("""
--             CREATE SCHEMA IF NOT EXISTS raw;
--         """))

--         conn.execute(text("""
--             CREATE TABLE IF NOT EXISTS raw.telegram_messages (
--                 message_id BIGINT NOT NULL,
--                 channel_name TEXT NOT NULL,
--                 message_date TIMESTAMPTZ,
--                 message_text TEXT,
--                 views INTEGER,
--                 forwards INTEGER,
--                 has_media BOOLEAN,
--                 image_path TEXT,
--                 PRIMARY KEY (message_id, channel_name)
--             );
--         """))

--     print("Database initialized successfully.")  
    