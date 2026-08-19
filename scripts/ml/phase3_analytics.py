"""
Phase 3: AI & Machine Learning Analytics

This script performs Time-Series Forecasting and Anomaly Detection on the
aggregated electricity consumption data from PostgreSQL, and exports the models.
"""

import os
import psycopg2
import pandas as pd
import joblib
from statsmodels.tsa.arima.model import ARIMA
from sklearn.ensemble import IsolationForest

# Database connection configuration
DB_CONFIG = {
    "dbname": os.getenv("PGDATABASE", "electricity_db"),
    "user": os.getenv("PGUSER", "postgres"),
    "password": os.getenv("PGPASSWORD", "postgre"),
    "host": os.getenv("PGHOST", "localhost"),
    "port": os.getenv("PGPORT", "5432"),
}

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
MODELS_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, "..", "..", "models"))
os.makedirs(MODELS_DIR, exist_ok=True)


def get_db_connection():
    return psycopg2.connect(**DB_CONFIG)


def train_arima_forecaster():
    """Trains an ARIMA model to forecast daily global active power."""
    print("Fetching daily data for Forecasting...")
    conn = get_db_connection()
    query = """
        SELECT day_timestamp, avg_global_active_power
        FROM vw_daily_power_consumption
        ORDER BY day_timestamp ASC;
    """
    df = pd.read_sql_query(query, conn, index_col='day_timestamp')
    conn.close()
    
    # Ensure datetime index is formatted correctly
    df.index = pd.to_datetime(df.index)
    
    # Drop any nulls if they exist
    df = df.dropna()

    print("Training ARIMA model (this may take a moment)...")
    # Using a simple (p, d, q) = (5, 1, 0) configuration as a baseline
    model = ARIMA(df['avg_global_active_power'], order=(5, 1, 0))
    model_fit = model.fit()

    # Save the trained model
    model_path = os.path.join(MODELS_DIR, "arima_forecaster.pkl")
    joblib.dump(model_fit, model_path)
    print(f"ARIMA model saved to: {model_path}")

    # Display an example forecast
    forecast = model_fit.forecast(steps=30)
    print("\n[Preview] Forecasted Average Global Active Power for the next 5 days:")
    print(forecast.head())
    print("-" * 50)


def train_anomaly_detector():
    """Trains an Isolation Forest model on hourly voltage and intensity."""
    print("\nFetching hourly data for Anomaly Detection...")
    conn = get_db_connection()
    query = """
        SELECT hour_timestamp, avg_voltage, avg_global_intensity
        FROM vw_hourly_power_consumption
        ORDER BY hour_timestamp ASC;
    """
    df = pd.read_sql_query(query, conn, index_col='hour_timestamp')
    conn.close()

    df.index = pd.to_datetime(df.index)
    df = df.dropna()

    print("Training Isolation Forest model...")
    # Train Isolation Forest with 1% expected contamination
    clf = IsolationForest(n_estimators=100, contamination=0.01, random_state=42)
    features = df[['avg_voltage', 'avg_global_intensity']]
    clf.fit(features)

    # Save the trained model
    model_path = os.path.join(MODELS_DIR, "isolation_forest.pkl")
    joblib.dump(clf, model_path)
    print(f"Isolation Forest model saved to: {model_path}")

    # Predict anomalies on the training set as a preview
    df['anomaly'] = clf.predict(features)
    # -1 indicates an anomaly, 1 indicates normal
    anomalies = df[df['anomaly'] == -1]
    
    print(f"\n[Preview] Detected {len(anomalies)} anomalies out of {len(df)} total hours.")
    print("Example Anomalous Hours (Possible Grid Instability):")
    print(anomalies.head())
    print("-" * 50)


if __name__ == "__main__":
    print("Starting Phase 3 Analytics Pipeline...\n")
    train_arima_forecaster()
    train_anomaly_detector()
    print("Phase 3 Pipeline completed successfully!")
