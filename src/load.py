import sqlite3
import os
from config.config import DB_PATH

def load_weather(data):
    # Create data directory if it doesn't exist
    db_dir = os.path.dirname(DB_PATH)
    if db_dir and not os.path.exists(db_dir):
        os.makedirs(db_dir, exist_ok=True)
    
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS weather (
            city TEXT,
            temp REAL,
            humidity REAL,
            wind_speed REAL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cur.execute("""
        INSERT INTO weather (city, temp, humidity, wind_speed) 
        VALUES (?, ?, ?, ?)
    """, (data["city"], data["temp"], data["humidity"], data["wind_speed"]))

    conn.commit()
    conn.close()
