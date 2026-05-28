import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

DATA_FILE = "corporate_rating.csv"

# 1. Load the real Kaggle data
print("Loading real SEC financial data...")
df = pd.read_csv(DATA_FILE)

# 2. Select the Top 5 Wall Street Ratios and the Target column
features = [
    'currentRatio',       
    'debtEquityRatio',    
    'netProfitMargin',    
    'returnOnEquity',     
    'freeCashFlowPerShare'
]

# Create a clean dataframe with just what we need
clean_df = df[features + ['Rating']].copy()
clean_df = clean_df.dropna() # Drop companies missing data

# 3. Separate features (X) and target (y)
X = clean_df.drop("Rating", axis=1)
y = clean_df["Rating"]

# 4. Train/Test Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 5. Train the Random Forest Model
print("Training Fitch Credit Rating Model...")
model = RandomForestClassifier(n_estimators=200, max_depth=10, random_state=42)
model.fit(X_train, y_train)

# 6. Save the trained model
MODEL_FILE = "fitch_model.pkl"
joblib.dump(model, MODEL_FILE)
print(f"Success! Model trained on real data and saved as {MODEL_FILE}")