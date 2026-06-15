import requests
from config.config import API_KEY, CITY, BASE_URL

def extract_weather():
    params = {"q": CITY, "appid": API_KEY}
    response = requests.get(BASE_URL, params=params)
    response.raise_for_status()  # Raise error for bad status codes
    data = response.json()
    if "main" not in data or "name" not in data:
        raise ValueError(f"Unexpected API response: {data}")
    return data
