import requests
import json
from datetime import datetime

RAPIDAPI_KEY  = "a7276c9280mshed5f631ce8dc900p1a10c1jsne348311de412"
RAPIDAPI_HOST = "weather-api167.p.rapidapi.com"
CITY          = "Kanpur,IN"   # format: "City,CountryCode"

def extract_weather():
    url = "https://weather-api167.p.rapidapi.com/api/weather/current"

    querystring = {
        "place": CITY,
        "units": "metric",   # use metric so temp is already in °C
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
    print(json.dumps(raw, indent=2))   # peek at raw data
