from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
import pandas as pd
import joblib

# 1. Initialize App and Load Model
app = FastAPI(title="Fitch Credit Rating API")
model = joblib.load("fitch_model.pkl")

# 2. Build the "Grand Central" Homepage
@app.get("/", response_class=HTMLResponse)
def home():
    html_content = """
    <html>
        <head>
            <title>Credit Rating Simulator</title>
            <style>
                body {
                    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                    text-align: center;
                    background-color: #f4f7f6;
                    color: #333;
                    margin-top: 8%;
                }
                .container {
                    background-color: white;
                    padding: 50px;
                    border-radius: 12px;
                    box-shadow: 0px 4px 15px rgba(0,0,0,0.1);
                    display: inline-block;
                    max-width: 600px;
                }
                .button-container {
                    display: flex;
                    justify-content: center;
                    gap: 20px;
                    margin-top: 30px;
                }
                .btn {
                    padding: 15px 30px;
                    font-size: 16px;
                    font-weight: bold;
                    color: white;
                    text-decoration: none;
                    border-radius: 8px;
                    transition: 0.3s;
                    width: 200px;
                }
                .btn-visual {
                    background-color: #2e7d32; /* Green */
                }
                .btn-visual:hover {
                    background-color: #1b5e20;
                }
                .btn-api {
                    background-color: #1976d2; /* Blue */
                }
                .btn-api:hover {
                    background-color: #115293;
                }
            </style>
        </head>
        <body>
            <div class="container">
                <h1>🏢 The Wall Street ScoreMatrix</h1>
                <p>Welcome to the Corporate Credit Rating prediction engine. The machine learning model is active. How would you like to interact with the system today?</p>
                
                <div class="button-container">
                    <a href="http://localhost:8501" target="_blank" class="btn btn-visual">📊 Visual Dashboard</a>
                    
                    <a href="/docs" class="btn btn-api">⚙️ Developer API (JSON)</a>
                </div>
            </div>
        </body>
    </html>
    """
    return html_content

# 3. The Pydantic Schema
class FinancialMetrics(BaseModel):
    currentRatio: float
    debtEquityRatio: float
    netProfitMargin: float
    returnOnEquity: float
    freeCashFlowPerShare: float

# 4. The Prediction Endpoint
@app.post("/predict_rating")
def predict_rating(data: FinancialMetrics):
    input_data = pd.DataFrame([data.dict()])
    prediction = model.predict(input_data)[0]
    investment_grade = "Yes" if prediction in ["AAA", "AA", "A", "BBB"] else "No - High Yield/Junk"

    return {
        "predicted_rating": prediction,
        "investment_grade": investment_grade,
        "metrics_analyzed": data.dict()
    }