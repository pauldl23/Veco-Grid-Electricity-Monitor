-- ============================================================================
-- PostgreSQL Views for Power BI Dashboards
-- ============================================================================

-- 1. Hourly Aggregation View
-- Averages continuous variables and sums cumulative energy metrics per hour.
CREATE OR REPLACE VIEW vw_hourly_power_consumption AS
SELECT 
    date_trunc('hour', datetime) AS hour_timestamp,
    AVG(global_active_power) AS avg_global_active_power,
    AVG(global_reactive_power) AS avg_global_reactive_power,
    AVG(voltage) AS avg_voltage,
    AVG(global_intensity) AS avg_global_intensity,
    SUM(sub_metering_1) AS total_sub_metering_1,
    SUM(sub_metering_2) AS total_sub_metering_2,
    SUM(sub_metering_3) AS total_sub_metering_3,
    SUM(unmetered_power) AS total_unmetered_power
FROM household_power_consumption
GROUP BY date_trunc('hour', datetime)
ORDER BY hour_timestamp DESC;

-- 2. Daily Aggregation View
-- Averages continuous variables and sums cumulative energy metrics per day.
CREATE OR REPLACE VIEW vw_daily_power_consumption AS
SELECT 
    date_trunc('day', datetime) AS day_timestamp,
    AVG(global_active_power) AS avg_global_active_power,
    AVG(global_reactive_power) AS avg_global_reactive_power,
    AVG(voltage) AS avg_voltage,
    AVG(global_intensity) AS avg_global_intensity,
    SUM(sub_metering_1) AS total_sub_metering_1,
    SUM(sub_metering_2) AS total_sub_metering_2,
    SUM(sub_metering_3) AS total_sub_metering_3,
    SUM(unmetered_power) AS total_unmetered_power
FROM household_power_consumption
GROUP BY date_trunc('day', datetime)
ORDER BY day_timestamp DESC;

-- 3. Monthly Aggregation View
-- Averages continuous variables and sums cumulative energy metrics per month.
CREATE OR REPLACE VIEW vw_monthly_power_consumption AS
SELECT 
    date_trunc('month', datetime) AS month_timestamp,
    AVG(global_active_power) AS avg_global_active_power,
    AVG(global_reactive_power) AS avg_global_reactive_power,
    AVG(voltage) AS avg_voltage,
    AVG(global_intensity) AS avg_global_intensity,
    SUM(sub_metering_1) AS total_sub_metering_1,
    SUM(sub_metering_2) AS total_sub_metering_2,
    SUM(sub_metering_3) AS total_sub_metering_3,
    SUM(unmetered_power) AS total_unmetered_power
FROM household_power_consumption
GROUP BY date_trunc('month', datetime)
ORDER BY month_timestamp DESC;
