import os
import joblib
import pandas as pd
import psycopg2

DB_CONFIG = {
    "dbname": os.getenv("PGDATABASE", "electricity_db"),
    "user": os.getenv("PGUSER", "postgres"),
    "password": os.getenv("PGPASSWORD", "postgre"),
    "host": os.getenv("PGHOST", "localhost"),
    "port": os.getenv("PGPORT", "5432"),
}

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
MODELS_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, "..", "..", "models"))
PROCESSED_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, "..", "..", "data", "processed"))

def generate_forecast():
    print("Loading ARIMA model...")
    model = joblib.load(os.path.join(MODELS_DIR, "arima_forecaster.pkl"))
    
    print("Generating 30-day forecast...")
    forecast = model.forecast(steps=30)
    
    # forecast is a Pandas Series. Let's convert it to a DataFrame for saving.
    df_forecast = forecast.reset_index()
    # The index might be named 'index' or something else, let's rename columns clearly
    df_forecast.columns = ['forecast_date', 'predicted_global_active_power']
    
    forecast_path = os.path.join(PROCESSED_DIR, "forecast.csv")
    df_forecast.to_csv(forecast_path, index=False)
    print(f"Forecast saved to {forecast_path}")

def generate_anomalies():
    print("Loading Isolation Forest model...")
    model = joblib.load(os.path.join(MODELS_DIR, "isolation_forest.pkl"))
    
    print("Fetching historical data to detect anomalies...")
    conn = psycopg2.connect(**DB_CONFIG)
    query = """
        SELECT hour_timestamp, avg_voltage, avg_global_intensity
        FROM vw_hourly_power_consumption
        ORDER BY hour_timestamp ASC;
    """
    df = pd.read_sql_query(query, conn, index_col='hour_timestamp')
    conn.close()
    
    df.index = pd.to_datetime(df.index)
    df = df.dropna()
    
    print("Detecting anomalies...")
    features = df[['avg_voltage', 'avg_global_intensity']]
    df['anomaly_score'] = model.predict(features)
    
    # -1 is anomaly, 1 is normal. Let's just output the anomalies.
    anomalies = df[df['anomaly_score'] == -1].copy()
    
    anomalies_path = os.path.join(PROCESSED_DIR, "anomalies.csv")
    anomalies.to_csv(anomalies_path, index=True)
    print(f"Anomalies saved to {anomalies_path}")

if __name__ == "__main__":
    generate_forecast()
    generate_anomalies()
