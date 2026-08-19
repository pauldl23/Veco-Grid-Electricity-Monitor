# VECO Grid Alert Prototype & Analytics

This project is an end-to-end data analytics and machine learning pipeline, designed as a technical demonstration for a Business Intelligence and Solutions Specialist role. It processes raw power consumption data, builds predictive models, and serves insights through both a Power BI dashboard and an operational web application.

## 🗂 Project Structure

```text
/
├── app/               # Node.js backend and Vanilla CSS frontend dashboard
│   ├── public/        # Static files (index.html, index.css)
│   └── server.js      # Express API 
├── scripts/           # Core ETL, SQL, and ML logic
│   ├── etl/           # Data preprocessing and PostgreSQL loading scripts
│   ├── ml/            # ARIMA forecasting and Isolation Forest anomaly detection
│   └── sql/           # PostgreSQL schema and BI Views
├── data/              # (Ignored in Git) Raw and processed CSV datasets
├── models/            # (Ignored in Git) Serialized .pkl ML models
└── Dashboard.pbix     # Power BI Visualization File
```

## 🚀 How to Run the App Locally

The operational prototype dashboard is built with a lightweight Node.js/Express backend that serves an animated, glassmorphism frontend.

1. Navigate to the `app` directory:
   ```bash
   cd app
   ```
2. Install the dependencies:
   ```bash
   npm install
   ```
3. Start the server:
   ```bash
   node server.js
   ```
4. Open your browser and navigate to: **http://localhost:3000**

## 🧠 Machine Learning Pipelines
The ML scripts in `scripts/ml/` analyze historical grid data using:
- **Time-Series Forecasting**: Uses ARIMA to predict peak load and global active power consumption up to 30 days into the future.
- **Anomaly Detection**: Uses an Isolation Forest algorithm to detect critical voltage drops and power spikes that could indicate grid instability or faulty meter readings.

## 📊 Business Value
This repository demonstrates two distinct delivery mechanisms for intelligence:
1. **Strategic Oversight (Power BI)**: Aggregates millions of rows of data via PostgreSQL views to provide executives with monthly trends and high-level KPIs.
2. **Operational Execution (Web App)**: Acts on ML outputs to trigger real-time, high-priority alerts to grid maintenance operators in the field.
