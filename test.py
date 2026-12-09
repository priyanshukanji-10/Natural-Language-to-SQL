import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="nl_to_sql",
    user="postgres",
    password="Priyanshu10",
    port="5432",
)

print("Database connected successfully!")

conn.close()
