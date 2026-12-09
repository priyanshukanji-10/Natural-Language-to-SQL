import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()


def get_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        database=os.getenv("DB_NAME", "textsql_db"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD"),
        port=os.getenv("DB_PORT", "5432"),
    )


def execute_query(sql):
    connection = get_connection()
    cursor = None

    try:
        cursor = connection.cursor()

        # Make this transaction read-only
        cursor.execute("SET TRANSACTION READ ONLY")

        # Execute generated SQL
        cursor.execute(sql)

        columns = [desc[0] for desc in cursor.description] if cursor.description else []

        rows = cursor.fetchall() if cursor.description else []

        return {"columns": columns, "rows": rows, "row_count": len(rows)}

    except Exception:
        raise

    finally:
        if cursor is not None:
            cursor.close()

        # Roll back the read-only transaction
        connection.rollback()
        connection.close()
