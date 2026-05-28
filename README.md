# 🏢 Corporate Credit Rating AI Dashboard

## Overview
This project is an end-to-end Machine Learning ecosystem designed to predict corporate credit ratings (AAA down to CCC/Junk) based on real-world SEC financial filings. 

The architecture features a **Microservices Design**:
1. **The Core Engine (Backend):** A FastAPI service hosting a Random Forest multiclass classification model.
2. **The Interactive Hub (Frontend):** A Streamlit dashboard allowing users to dynamically adjust financial levers (liquidity, debt, margins) and see real-time rating adjustments.

## Business Value
Credit ratings heavily dictate a company's cost of capital. By simulating how changes in debt, equity, and cash flow impact creditworthiness, corporate finance teams can optimize their capital structure before taking on new debt or issuing dividends.

## Tech Stack
* **Machine Learning:** Scikit-Learn (Random Forest Classifier), Pandas
* **Backend API:** FastAPI, Uvicorn, Pydantic (Strict Data Validation)
* **Frontend UI:** Streamlit
* **Data Source:** Real corporate financial ratios mapped to historical credit ratings.

## How to Run Locally

Because this project uses a microservices architecture, you will need to run the frontend and backend simultaneously in two separate terminal windows.

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/bxcho/corporate-credit-rating-ai.git](https://github.com/bxcho/corporate-credit-rating-ai.git)
   cd corporate-credit-rating-ai
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
3. **Train the Model (Generates the .pkl file):**
   ```bash
   python3 train_finance.py
4. **Start the Backend API (Terminal 1):**
   ```bash
   uvicorn finance_app:app --reload
5. **Start the Frontend Dashboard (Terminal 2):**
   ```bash
   streamlit run dashboard.py
6. **Access the Hub:** Open your browser and navigate to http://127.0.0.1:8000/ to access the Grand Central routing page.