
import os
import psycopg
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

try:
    connection = psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

    print("Database connected successfully!")

    connection.close()
    print("Database connection closed.")

except Exception as error:
    print("Database connection failed!")
    print(error)
