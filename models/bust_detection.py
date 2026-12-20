import pandas as pd
from pathlib import Path
from sklearn.ensemble import IsolationForest

# Project directory
project_root = Path(__file__).resolve().parent.parent

# Load forecast error data
file_path = project_root / "dataset" / "forecast_error_results.csv"

df = pd.read_csv(file_path)

# Select error features
X = df[[
    "absolute_temperature_error",
    "absolute_pressure_error"
]]

# Create AI model
model = IsolationForest(
    contamination=0.2,
    random_state=42
)

# Train model
model.fit(X)

# Detect unusual forecast errors
predictions = model.predict(X)

# -1 means unusual, 1 means normal
df["bust_status"] = predictions

df["bust_status"] = df["bust_status"].map({
    1: "Normal Forecast",
    -1: "Possible Forecast Bust"
})

print("AI-BASED BUST DETECTION")
print("-----------------------")

print(df[[
    "absolute_temperature_error",
    "absolute_pressure_error",
    "bust_status"
]])

# Save results
output_path = project_root / "dataset" / "bust_detection_results.csv"

df.to_csv(output_path, index=False)

print("\nAI Bust Detection Completed!")
print("Saved:", output_path)