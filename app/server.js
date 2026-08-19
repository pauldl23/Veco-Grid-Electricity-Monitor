const express = require('express');
const cors = require('cors');
const path = require('path');
const app = express();
const port = 3000;

app.use(cors());
app.use(express.static(path.join(__dirname, 'public')));

// Mock data representing the output from your Python Anomaly Detection model
const gridAnomalies = [
    { id: 1, timestamp: "18:00", location: "Banilad Substation", voltage: 220.1, anomaly_score: 0.85, status: "Critical" },
    { id: 2, timestamp: "19:00", location: "Banilad Substation", voltage: 235.5, anomaly_score: 0.12, status: "Normal" },
    { id: 3, timestamp: "19:30", location: "Mandaue Feeder 1", voltage: 205.8, anomaly_score: 0.92, status: "Critical" },
    { id: 4, timestamp: "20:00", location: "Talamban Substation", voltage: 240.2, anomaly_score: 0.05, status: "Normal" }
];

// Mock data for the ML Forecast
const powerForecast = {
    date: "Tomorrow",
    predicted_peak_kw: 3450,
    recommended_action: "Send Time-of-Use conservation alerts to consumers in high-risk zones.",
    confidence: "94%"
};

// API Endpoints
app.get('/api/anomalies', (req, res) => {
    res.json(gridAnomalies);
});

app.get('/api/forecast', (req, res) => {
    res.json(powerForecast);
});

app.listen(port, () => {
    console.log(`VECO Prototype API running at http://localhost:${port}`);
});
