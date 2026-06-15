from .extract import extract_weather
from .transform import transform_weather
from .load import load_weather
import time

def run_pipeline():
    try:
        raw = extract_weather()
        clean = transform_weather(raw)
        load_weather(clean)
        print("✅ Weather ETL executed successfully!")
    except Exception as e:
        print(f"❌ Error in ETL pipeline: {e}")

if __name__ == "__main__":
    while True:
        run_pipeline()
        time.sleep(30)   # run every 30 seconds