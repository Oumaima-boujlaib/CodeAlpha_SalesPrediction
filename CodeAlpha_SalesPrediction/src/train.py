import pandas as pd
import numpy as np
import pickle

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor

# =========================
# Load Dataset
# =========================
df = pd.read_csv("data/Advertising.csv")

# =========================
# Clean Dataset
# =========================
# remove unnamed column if exists
if "Unnamed: 0" in df.columns:
    df.drop(columns=["Unnamed: 0"], inplace=True)

print("\nDataset Preview:")
print(df.head())

# =========================
# Features & Target
# =========================
X = df[["TV", "Radio", "Newspaper"]]
y = df["Sales"]

# =========================
# Train Test Split
# =========================
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# =========================
# Models
# =========================
lr_model = LinearRegression()

rf_model = RandomForestRegressor(
    n_estimators=200,
    max_depth=8,
    random_state=42
)

# =========================
# Train Models
# =========================
lr_model.fit(X_train, y_train)
rf_model.fit(X_train, y_train)

# =========================
# Predictions
# =========================
lr_pred = lr_model.predict(X_test)
rf_pred = rf_model.predict(X_test)

# =========================
# Evaluation Function
# =========================
def evaluate_model(name, y_true, y_pred):

    mae = mean_absolute_error(y_true, y_pred)

    rmse = np.sqrt(mean_squared_error(y_true, y_pred))

    r2 = r2_score(y_true, y_pred)

    print(f"\n{name} Results")
    print("-" * 30)
    print(f"MAE  : {mae:.4f}")
    print(f"RMSE : {rmse:.4f}")
    print(f"R2   : {r2:.4f}")

# =========================
# Evaluate
# =========================
evaluate_model("Linear Regression", y_test, lr_pred)

evaluate_model("Random Forest", y_test, rf_pred)

# =========================
# Save Best Model
# =========================
# choose Random Forest
pickle.dump(
    rf_model,
    open("models/model.pkl", "wb")
)

print("\n✅ Model saved successfully!")