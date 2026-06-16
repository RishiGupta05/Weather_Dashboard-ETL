from extract   import extract_weather
from transform import transform_weather
from load      import load_weather
from datetime  import datetime

def run_pipeline():
    print(f"--- ETL started at {datetime.now()} ---")

    # Step 1: Extract
    raw = extract_weather()
    if raw is None:
        print("Extract failed. Stopping.")
        return

    # Step 2: Transform
    df = transform_weather(raw)
    if df is None:
        print("Transform failed. Stopping.")
        return

    # Step 3: Load
    load_weather(df)

    print("--- ETL complete ---")

if __name__ == "__main__":
    run_pipeline()
