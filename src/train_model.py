import os
import joblib
import pandas as pd
from sklearn.linear_model import LogisticRegression


# PATHS

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_PATH = os.path.join(BASE_DIR, "data", "shots_5000.csv")
MODEL_PATH = os.path.join(BASE_DIR, "models", "xg_model.pkl")


# LOAD DATA

df = pd.read_csv(DATA_PATH)

# CHECK REQUIRED COLUMNS
required_cols = ["distance", "angle", "pressure", "shot_type", "goal"]
missing = [col for col in required_cols if col not in df.columns]

if missing:
    raise ValueError(f"Missing columns: {missing}")


# TRAIN MODEL

X = df[["distance", "angle", "pressure", "shot_type"]]
y = df["goal"]

model = LogisticRegression(max_iter=1000)
model.fit(X, y)

# SAVE MODEL

os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
joblib.dump(model, MODEL_PATH)


# PRINT FORMULA (IMPORTANT)

intercept = model.intercept_[0]
coefficients = model.coef_[0]

features = ["distance", "angle", "pressure", "shot_type"]

print("\n===============================================")
print("   TRAINED xG MODEL FORMULA (Sigmoid Function)")
print("=================================================\n")

# Build equation
formula = f"z = {intercept:.4f}"

for coef, feature in zip(coefficients, features):
    sign = "+" if coef >= 0 else "-"
    formula += f" {sign} {abs(coef):.4f}*{feature}"

print(formula)

print("\nProbability Conversion:")
print("xG = 1 / (1 + e^(-z))")

print("\nFeature Meaning:")
print("- distance  : distance from goal")
print("- angle     : shooting angle (radians)")
print("- pressure  : 0 (low), 1 (medium), 2 (high)")
print("- shot_type : 0 (foot), 1 (header)")

print("\nModel saved at:", MODEL_PATH)