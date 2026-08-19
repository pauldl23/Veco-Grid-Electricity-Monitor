-- ============================================================================
-- PostgreSQL Relational Schema: Household Electric Power Consumption
-- ============================================================================

-- 1. Create Database (Run if database does not already exist)
-- CREATE DATABASE electricity_db;
-- \c electricity_db;

-- 2. Drop table if exists
DROP TABLE IF EXISTS household_power_consumption CASCADE;

-- 3. Create strongly-typed Table Schema
CREATE TABLE household_power_consumption (
    datetime TIMESTAMP WITHOUT TIME ZONE PRIMARY KEY,
    global_active_power DOUBLE PRECISION NOT NULL,
    global_reactive_power DOUBLE PRECISION NOT NULL,
    voltage DOUBLE PRECISION NOT NULL,
    global_intensity DOUBLE PRECISION NOT NULL,
    sub_metering_1 DOUBLE PRECISION NOT NULL,
    sub_metering_2 DOUBLE PRECISION NOT NULL,
    sub_metering_3 DOUBLE PRECISION NOT NULL,
    unmetered_power DOUBLE PRECISION NOT NULL
);

-- 4. Create Indexes for Optimized Time-Series and Metric Queries
CREATE INDEX idx_power_datetime ON household_power_consumption (datetime DESC);
CREATE INDEX idx_power_active ON household_power_consumption (global_active_power);

-- 5. Add Column Comments for Schema Clarity
COMMENT ON TABLE household_power_consumption IS 'Minute-by-minute household electric power consumption data (2007)';
COMMENT ON COLUMN household_power_consumption.datetime IS 'Timestamp of measurement in minute intervals (YYYY-MM-DD HH:MI:SS)';
COMMENT ON COLUMN household_power_consumption.global_active_power IS 'Household global minute-averaged active power in kilowatts (kW)';
COMMENT ON COLUMN household_power_consumption.global_reactive_power IS 'Household global minute-averaged reactive power in kilowatts (kW)';
COMMENT ON COLUMN household_power_consumption.voltage IS 'Minute-averaged voltage in volts (V)';
COMMENT ON COLUMN household_power_consumption.global_intensity IS 'Household global minute-averaged current intensity in amperes (A)';
COMMENT ON COLUMN household_power_consumption.sub_metering_1 IS 'Kitchen active energy in watt-hours (Wh)';
COMMENT ON COLUMN household_power_consumption.sub_metering_2 IS 'Laundry room active energy in watt-hours (Wh)';
COMMENT ON COLUMN household_power_consumption.sub_metering_3 IS 'Electric water-heater and air-conditioner active energy in watt-hours (Wh)';
COMMENT ON COLUMN household_power_consumption.unmetered_power IS 'Unmetered active energy consumed by remaining appliances in watt-hours (Wh)';
