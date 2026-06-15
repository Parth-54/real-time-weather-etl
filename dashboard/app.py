import streamlit as st
import sqlite3
import pandas as pd
import time
import sys
import os

# Add parent directory to path to import config
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from config.config import DB_PATH

st.set_page_config(page_title="Real-Time Weather Dashboard", layout="wide")
st.title("Real-Time Weather Dashboard")

# Create containers for live updates
chart_container = st.empty()
dataframe_container = st.empty()

while True:
    conn = sqlite3.connect(DB_PATH)
    
    # Fetch the latest 50 rows, ordered by the internal row ID (newest first)
    df = pd.read_sql_query("SELECT * FROM weather ORDER BY rowid DESC LIMIT 50", conn)
    
    conn.close()

    # Reverse the dataframe so charts display oldest data on the left, newest on the right
    df = df.iloc[::-1]

    with chart_container.container():
        st.subheader("Temperature (°C) Over Time")
        st.line_chart(df.set_index('timestamp')[["temp"]])
        
        st.subheader("Humidity (%) Over Time")
        st.line_chart(df.set_index('timestamp')[["humidity"]])
        
        st.subheader("Wind Speed (kph) Over Time")
        st.line_chart(df.set_index('timestamp')[["wind_speed"]])

    with dataframe_container.container():
        st.subheader("Raw Data Table")
        st.dataframe(df)

    # Wait for 30 seconds before re-running the loop and fetching new data
    time.sleep(30)


    