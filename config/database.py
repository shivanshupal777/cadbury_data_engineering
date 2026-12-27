import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL

load_dotenv()

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT", "3306")
DB_NAME = os.getenv("DB_NAME")


def get_engine():
    try:
        DATABASE_URL = URL.create(
            drivername = "mysql+pymysql",
            username= DB_USER,
            password= DB_PASSWORD,
            host = DB_HOST,
            port = DB_PORT,
            database= DB_NAME
        )
        engine = create_engine(DATABASE_URL)
        print(f"Connected to MySQL database: {DB_NAME}")
        return engine
    except Exception as e:
        print(f"Database connection failed: {e}")
        raise
