from database import get_engine
from sqlalchemy import text

engine = get_engine()

# print("Connected successfully!")
with engine.connect() as conn:
    print("Current Database:")
    print(conn.execute(text("SELECT current_database();")).scalar())

    print("Current User:")
    print(conn.execute(text("SELECT current_user;")).scalar())