"""
PostgreSQL Data Migration & Loading Script.

Transitions cleaned_household_power_consumption.csv into a strongly-typed
relational PostgreSQL database table using psycopg2.
"""

import os
import psycopg2
from psycopg2 import sql

# Database connection configuration (adjust as needed for your local instance)
DB_CONFIG = {
    "dbname": os.getenv("PGDATABASE", "electricity_db"),
    "user": os.getenv("PGUSER", "postgres"),
    "password": os.getenv("PGPASSWORD", "postgre"),
    "host": os.getenv("PGHOST", "localhost"),
    "port": os.getenv("PGPORT", "5432"),
}

CSV_PATH = os.path.abspath(os.path.join("..", "..", "data", "processed", "cleaned_household_power_consumption.csv"))
SCHEMA_PATH = os.path.abspath(os.path.join("..", "sql", "schema.sql"))


def apply_schema(cursor):
    """Executes the DDL schema SQL script."""
    print(f"Applying schema from '{SCHEMA_PATH}'...")
    with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
        schema_sql = f.read()
    cursor.execute(schema_sql)
    print("Schema applied successfully.")


def bulk_copy_csv(cursor, csv_path: str):
    """Fast bulk insertion using PostgreSQL COPY command."""
    print(f"Bulk loading records from '{csv_path}'...")
    with open(csv_path, "r", encoding="utf-8") as f:
        # Skip header row because table columns match the CSV structure
        cursor.copy_expert(
            """
            COPY household_power_consumption (
                datetime,
                global_active_power,
                global_reactive_power,
                voltage,
                global_intensity,
                sub_metering_1,
                sub_metering_2,
                sub_metering_3,
                unmetered_power
            )
            FROM STDIN WITH (FORMAT CSV, HEADER TRUE);
            """,
            f
        )
    print("Bulk copy finished.")


def main():
    print("Connecting to PostgreSQL...")
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        conn.autocommit = True
        with conn.cursor() as cur:
            # 1. Apply Schema
            apply_schema(cur)

            # 2. Ingest Data
            bulk_copy_csv(cur, CSV_PATH)

            # 3. Verify Row Count
            cur.execute("SELECT COUNT(*) FROM household_power_consumption;")
            count = cur.fetchone()[0]
            print(f"\nVerification: Total rows inserted into database = {count:,}")

            # 4. Preview Query
            cur.execute("SELECT * FROM household_power_consumption ORDER BY datetime ASC LIMIT 3;")
            sample_rows = cur.fetchall()
            print("\nSample Data (First 3 rows):")
            for row in sample_rows:
                print(row)

        conn.close()
        print("\nDatabase migration completed successfully!")

    except psycopg2.OperationalError as e:
        print("\n[Notice] Could not connect to local PostgreSQL instance.")
        print(f"Details: {e}")
        print("Please ensure your local PostgreSQL server is running or configure connection details in DB_CONFIG.")


if __name__ == "__main__":
    main()
