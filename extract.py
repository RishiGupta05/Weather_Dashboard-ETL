import requests
import json
import os
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()  # loads .env into os.environ

RAPIDAPI_KEY  = os.getenv("RAPIDAPI_KEY")
RAPIDAPI_HOST = os.getenv("RAPIDAPI_HOST", "weather-api167.p.rapidapi.com")
CITY          = os.getenv("CITY", "Kanpur,IN")

def extract_weather():
    if not RAPIDAPI_KEY:
        raise EnvironmentError(
            "RAPIDAPI_KEY not set. Add it to your .env file."
        )

    url = "https://weather-api167.p.rapidapi.com/api/weather/current"

    querystring = {
        "place": CITY,
        "units": "metric",   # metric = °C
        "lang":  "en",
        "mode":  "json"
    }

    headers = {
        "x-rapidapi-key":  RAPIDAPI_KEY,
        "x-rapidapi-host": RAPIDAPI_HOST,
        "Content-Type":    "application/json",
        "Accept":          "application/json"
    }

    response = requests.get(url, headers=headers, params=querystring)

    if response.status_code != 200:
        print(f"Error: {response.status_code} - {response.text}")
        return None

    data = response.json()

    # Guard: check for API-level errors
    if "cod" in data and str(data["cod"]) not in ("200", ""):
        print(f"API error: {data}")
        return None

    print(f"Extracted weather for {CITY} at {datetime.now()}")
    return data

if __name__ == "__main__":
    raw = extract_weather()
    print(json.dumps(raw, indent=2))
