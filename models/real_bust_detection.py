import pandas as pd
from sklearn.ensemble import IsolationForest

print("Loading real forecast error data...")

df = pd.read_csv("dataset/matched_forecast_era5.csv")

# Extract absolute forecast errors
features = pd.DataFrame({
    "temperature_error": df["temperature_error"].abs(),
    "pressure_error": df["pressure_error"].abs(),
    "wind_error": df["wind_error"].abs()
})

# Train AI anomaly detection model
print("Training AI Bust Detection Model...")

model = IsolationForest(
    contamination=0.05,
    random_state=42
)

predictions = model.fit_predict(features)

# Identify unusual forecast errors
df["AI_prediction"] = predictions

df["Bust_Status"] = df["AI_prediction"].apply(
    lambda x: "Possible Forecast Bust" if x == -1
    else "Normal Forecast"
)

# Save results
df.to_csv(
    "dataset/real_bust_detection_results.csv",
    index=False
)

print("\nAI Bust Detection Completed!")

print("\nDetection Summary:")
print(df["Bust_Status"].value_counts())

print("\nSample Results:")
print(df[[
    "temperature_error",
    "pressure_error",
    "wind_error",
    "Bust_Status"
]].head(10))

print("\nSaved: dataset/real_bust_detection_results.csv")