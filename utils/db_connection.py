import os
import mysql.connector
from dotenv import load_dotenv

# =====================================
# LOAD .ENV FILE
# =====================================

load_dotenv()

# =====================================
# DATABASE CONFIG
# =====================================

DB_HOST = os.getenv("DB_HOST")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME")

# =====================================
# RAPID API CONFIG
# =====================================

RAPID_API_KEY = os.getenv("RAPID_API_KEY")

HEADERS = {
    "x-rapidapi-key": RAPID_API_KEY,
    "x-rapidapi-host": "cricbuzz-cricket.p.rapidapi.com"
}

# =====================================
# MYSQL CONNECTION
# =====================================

def get_connection():
    try:
        conn = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME
        )

        print("✅ MySQL Connected Successfully")
        return conn

    except mysql.connector.Error as err:
        print(f"❌ MySQL Error: {err}")
        return None

    except Exception as e:
        print(f"❌ Connection Failed: {e}")
        return None
    