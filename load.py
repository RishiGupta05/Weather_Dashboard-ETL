import sqlite3
import pandas as pd

DB_PATH = "weather.db"

def load_weather(df):
    if df is None or df.empty:
        print("Nothing to load.")
        return

    conn = sqlite3.connect(DB_PATH)

    df.to_sql(
        name      = "weather_records",
        con       = conn,
        if_exists = "append",   # adds rows — doesn't overwrite!
        index     = False
    )

    # Verify it saved correctly
    count = pd.read_sql("SELECT COUNT(*) as total FROM weather_records", conn)
    print(f"Loaded! Total records in DB: {count['total'][0]}")
    conn.close()

def read_all():
    import os
    if not os.path.exists(DB_PATH):
        return pd.DataFrame()   # DB doesn't exist yet
    conn = sqlite3.connect(DB_PATH)
    try:
        df = pd.read_sql("SELECT * FROM weather_records ORDER BY recorded_at", conn)
    except Exception:
        df = pd.DataFrame()     # table doesn't exist yet
    finally:
        conn.close()
    return df

if __name__ == "__main__":
    from extract   import extract_weather
    from transform import transform_weather
    raw = extract_weather()
    df  = transform_weather(raw)
    load_weather(df)
    print(read_all())
