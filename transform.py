import pandas as pd
from datetime import datetime

def transform_weather(raw_data):
    if raw_data is None:
        return None

    # --- RapidAPI (weather-api167) field mapping ---
    # Note: the API has a typo "temprature" (not "temperature")
    record = {
        "city"        : raw_data["name"],
        "country"     : raw_data["sys"]["country"],
        "temperature" : raw_data["main"]["temprature"],          # °C (metric)
        "feels_like"  : raw_data["main"]["temprature_feels_like"],
        "temp_min"    : raw_data["main"]["temprature_min"],
        "temp_max"    : raw_data["main"]["temprature_max"],
        "humidity"    : raw_data["main"]["humidity"],            # %
        "pressure"    : raw_data["main"]["pressure"],            # hPa
        "wind_speed"  : raw_data["wind"]["speed"],               # m/s
        "description" : raw_data["weather"][0]["description"],
        "recorded_at" : datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }

    df = pd.DataFrame([record])

    # Data quality checks
    df["temperature"] = pd.to_numeric(df["temperature"], errors="coerce")
    df["humidity"]    = pd.to_numeric(df["humidity"],    errors="coerce")
    df.dropna(subset=["temperature"], inplace=True)

    print(f"Transformed: {df.iloc[0]['city']} — "
          f"{df.iloc[0]['temperature']}°C, "
          f"{df.iloc[0]['humidity']}% humidity, "
          f"{df.iloc[0]['description']}")
    return df

if __name__ == "__main__":
    from extract import extract_weather
    raw = extract_weather()
    df  = transform_weather(raw)
    print(df)
