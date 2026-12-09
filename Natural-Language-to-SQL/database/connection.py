import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

# Load environment variables
load_dotenv()

# Read database credentials
DATABASE_URL = URL.create(
    drivername="postgresql+psycopg",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST", "localhost"),
    port=int(os.getenv("DB_PORT", 5432)),
    database=os.getenv("DB_NAME", "nl_to_sql"),
)

# Create database engine
engine = create_engine(DATABASE_URL, pool_pre_ping=True)


# Test database connection
def test_connection():

    try:
        with engine.connect() as connection:

            result = connection.exec_driver_sql(
                "SELECT current_database(), current_user"
            )

            database, user = result.fetchone()

            print("Database connected successfully!")
            print("Database:", database)
            print("User:", user)

    except Exception as e:
        print("Database connection failed!")
        print(e)


if __name__ == "__main__":
    test_connection()
