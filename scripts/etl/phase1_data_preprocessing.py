"""
Phase 1: Data Cleaning, Preprocessing & Feature Engineering
Household Electric Power Consumption Dataset

Steps performed:
1. Load the Data: Read household_power_consumption.csv with missing values ('?') mapped to NaN.
2. Format Date and Time: Combine 'Date' and 'Time' into a standard datetime column and set as index.
3. Handle Missing Values: Convert measurement columns to numeric and impute missing values using forward-fill (ffill).
4. Feature Engineering: Calculate unmetered energy consumption (Unmetered_Power).
5. Export: Save the cleaned and enriched dataset into a new CSV file.
"""

import os
import pandas as pd
import numpy as np


SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_INPUT = os.path.abspath(os.path.join(SCRIPT_DIR, "..", "..", "data", "raw", "household_power_consumption.csv"))
DEFAULT_OUTPUT = os.path.abspath(os.path.join(SCRIPT_DIR, "..", "..", "data", "processed", "cleaned_household_power_consumption.csv"))

def run_phase1_preprocessing(
    input_file: str = DEFAULT_INPUT,
    output_file: str = DEFAULT_OUTPUT
) -> pd.DataFrame:
    # -------------------------------------------------------------
    # Step 1: Load the Data
    # -------------------------------------------------------------
    print("--- Step 1: Loading Data ---")
    df = pd.read_csv(input_file, na_values="?", low_memory=False)
    print(f"Initial shape: {df.shape}")
    print(f"Missing values before cleaning:\n{df.isna().sum()}\n")

    if "index" in df.columns:
        df = df.drop(columns=["index"])

    # -------------------------------------------------------------
    # Step 2: Format Date and Time
    # -------------------------------------------------------------
    print("--- Step 2: Formatting Date and Time ---")
    df["Datetime"] = pd.to_datetime(
        df["Date"].astype(str) + " " + df["Time"].astype(str),
        format="mixed",
        dayfirst=True
    )
    df = df.drop(columns=["Date", "Time"])
    df = df.set_index("Datetime").sort_index()
    print("Datetime conversion complete. Index set to Datetime.\n")

    # -------------------------------------------------------------
    # Step 3: Handle Missing Values & Type Casting
    # -------------------------------------------------------------
    print("--- Step 3: Handling Missing Values & Data Types ---")
    numeric_columns = [
        "Global_active_power",
        "Global_reactive_power",
        "Voltage",
        "Global_intensity",
        "Sub_metering_1",
        "Sub_metering_2",
        "Sub_metering_3",
    ]

    for col in numeric_columns:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # Impute missing values using forward-fill for time-series continuity
    df = df.ffill().bfill()
    print(f"Missing values after imputation:\n{df.isna().sum()}\n")

    # -------------------------------------------------------------
    # Step 4: Feature Engineering (Unmetered Power)
    # Formula: Unmetered_Power = (Global_active_power * 1000 / 60) - (Sub_metering_1 + Sub_metering_2 + Sub_metering_3)
    # -------------------------------------------------------------
    print("--- Step 4: Feature Engineering (Unmetered Power) ---")
    active_energy_wh = df["Global_active_power"] * (1000.0 / 60.0)
    sub_metering_sum = df["Sub_metering_1"] + df["Sub_metering_2"] + df["Sub_metering_3"]
    df["Unmetered_Power"] = active_energy_wh - sub_metering_sum
    print("Calculated 'Unmetered_Power' (watt-hours per minute).\n")

    # -------------------------------------------------------------
    # Step 5: Save to New CSV
    # -------------------------------------------------------------
    print(f"--- Step 5: Saving Cleaned Data to '{output_file}' ---")
    df.to_csv(output_file, index=True)
    print(f"File successfully saved to {output_file} ({os.path.getsize(output_file) / (1024 * 1024):.2f} MB).\n")

    print("Final Preprocessed & Feature-Engineered DataFrame Head:")
    print(df.head())
    print("\nDataFrame Info:")
    print(df.info())

    return df


if __name__ == "__main__":
    preprocessed_df = run_phase1_preprocessing()
