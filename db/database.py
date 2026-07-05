from pathlib import Path
import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

DATABASE_URL = (
    f"postgresql://"
    f"{os.getenv('DB_USER')}:"
    f"{os.getenv('DB_PASSWORD')}@"
    f"{os.getenv('DB_HOST')}:"
    f"{os.getenv('DB_PORT')}/"
    f"{os.getenv('DB_NAME')}"
)


def get_engine():
    return create_engine(DATABASE_URL)


def initialize_database(engine):
    """
    Create schemas and tables from schema.sql.
    """

    schema_file = Path(__file__).parent / "schema.sql"

    with open(schema_file, "r", encoding="utf-8") as f:
        sql = f.read()

    print("Initializing database...")

    with engine.begin() as conn:
        # Execute each SQL statement separately
        for statement in sql.split(";"):
            statement = statement.strip()
            if statement:
                conn.execute(text(statement))

    print("Database initialized successfully.")


# import os
# from dotenv import load_dotenv
# from sqlalchemy import create_engine

# load_dotenv()

# DATABASE_URL = (
#     f"postgresql://"
#     f"{os.getenv('DB_USER')}:"
#     f"{os.getenv('DB_PASSWORD')}@"
#     f"{os.getenv('DB_HOST')}:"
#     f"{os.getenv('DB_PORT')}/"
#     f"{os.getenv('DB_NAME')}"
# )


# def get_engine():
#     return create_engine(DATABASE_URL)