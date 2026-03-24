import pandas as pd
import numpy as np
import joblib

from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.preprocessing import StandardScaler


# LOAD DATA
df = pd.read_csv("Food_Delivery_Times")


# DATA CLEANING
df.columns = df.columns.str.lower().str.strip()

# Fill categorical columns with mode
for col in ["weather", "traffic_level", "time_of_day"]:
    df[col] = df[col].fillna(df[col].mode()[0])

# Fill numerical column with mean
df["courier_experience_yrs"] = df["courier_experience_yrs"].fillna(
    df["courier_experience_yrs"].mean()
)


# ENCODING
categorical_cols = ["weather", "vehicle_type", "time_of_day", "traffic_level"]
df = pd.get_dummies(df, columns=categorical_cols, dtype=int)


# FEATURE & TARGET SPLIT
X = df.drop("delivery_time_min", axis=1)
y = df["delivery_time_min"]


# TRAIN-TEST SPLIT
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)


# FEATURE SCALING (IMPORTANT)
scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)   
X_test_scaled = scaler.transform(X_test)         


# MODEL TRAINING
model = LinearRegression()
model.fit(X_train_scaled, y_train)


# PREDICTION
y_pred = model.predict(X_test_scaled)


# MODEL EVALUATION
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("Model Performance:")
print(f"MAE (Mean Absolute Error): {mae:.2f}")
print(f"R2 Score: {r2:.2f}")



# SAVE MODEL, SCALER & COLUMNS
joblib.dump(model, "delivery_time_model.pkl")
joblib.dump(scaler, "scaler.pkl")  
joblib.dump(X.columns.tolist(), "model_columns.pkl")

print("✅ Model, scaler, and columns saved successfully!")