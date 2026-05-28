import streamlit as st
import pandas as pd
import joblib

# 1. Load the Model
model = joblib.load("fitch_model.pkl")

# 2. Design the Web Page Header
st.set_page_config(page_title="Wall Street AI", page_icon="📈")
st.title("📊 Corporate Credit Rating Simulator")
st.markdown("Adjust the financial metrics below to instantly predict a company's Fitch Rating.")
st.divider()

# 3. Create the Interactive Sliders (Organized into two columns)
col1, col2 = st.columns(2)

with col1:
    st.markdown("### Liquidity & Debt")
    current_ratio = st.slider("Current Ratio", min_value=0.1, max_value=5.0, value=3.5, step=0.1)
    debt_equity = st.slider("Debt-to-Equity Ratio", min_value=0.1, max_value=6.0, value=0.2, step=0.1)
    fcf = st.slider("Free Cash Flow Per Share ($)", min_value=-5.0, max_value=15.0, value=5.5, step=0.5)

with col2:
    st.markdown("### Profitability")
    # We divide by 100 because the model was trained on decimals (e.g., 0.25), but humans read percentages (25%)
    profit_margin = st.slider("Net Profit Margin (%)", min_value=-20, max_value=50, value=25, step=1) / 100.0
    roe = st.slider("Return on Equity (%)", min_value=-20, max_value=50, value=30, step=1) / 100.0

st.divider()

# 4. The Prediction Engine
if st.button("Predict Credit Rating", type="primary", use_container_width=True):
    
    # Format the slider data into a Pandas DataFrame for the model
    input_data = pd.DataFrame([{
        "currentRatio": current_ratio,
        "debtEquityRatio": debt_equity,
        "netProfitMargin": profit_margin,
        "returnOnEquity": roe,
        "freeCashFlowPerShare": fcf
    }])
    
    # Get the prediction
    rating = model.predict(input_data)[0]
    
    # 5. Display the Results Beautifully
    st.markdown("<h2 style='text-align: center;'>AI Prediction</h2>", unsafe_allow_html=True)
    
    # THE FIX: Use st.markdown for the big HTML text, and standard st.success/st.error for the boxes!
    if rating in ["AAA", "AA", "A", "BBB"]:
        st.markdown(f"<h1 style='text-align: center; color: #2e7d32;'>{rating}</h1>", unsafe_allow_html=True)
        st.success("✅ **Status: Investment Grade** - This company demonstrates strong financial health.")
    else:
        st.markdown(f"<h1 style='text-align: center; color: #d32f2f;'>{rating}</h1>", unsafe_allow_html=True)
        st.error("⚠️ **Status: High Yield / Junk** - This company carries significant default risk.")