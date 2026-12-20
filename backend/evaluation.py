import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.metrics import mean_absolute_error, mean_squared_error

# Project directory
project_root = Path(__file__).resolve().parent.parent

# Load forecast error dataset
file_path = project_root / "dataset" / "forecast_error_results.csv"

df = pd.read_csv(file_path)

print("FORECAST PERFORMANCE EVALUATION")
print("--------------------------------")

# Temperature evaluation
actual_temp = df["actual_temperature"]
forecast_temp = df["forecast_temperature"]

temp_mae = mean_absolute_error(actual_temp, forecast_temp)
temp_rmse = np.sqrt(mean_squared_error(actual_temp, forecast_temp))
temp_bias = (forecast_temp - actual_temp).mean()

# Pressure evaluation
actual_pressure = df["actual_pressure"]
forecast_pressure = df["forecast_pressure"]

pressure_mae = mean_absolute_error(actual_pressure, forecast_pressure)
pressure_rmse = np.sqrt(mean_squared_error(actual_pressure, forecast_pressure))
pressure_bias = (forecast_pressure - actual_pressure).mean()

# Display results
results = pd.DataFrame({
    "Weather Parameter": ["Temperature", "Pressure"],
    "MAE": [temp_mae, pressure_mae],
    "RMSE": [temp_rmse, pressure_rmse],
    "Bias": [temp_bias, pressure_bias]
})

print("\nEvaluation Results:")
print(results.to_string(index=False))

# Save evaluation results
output_path = project_root / "dataset" / "evaluation_results.csv"
results.to_csv(output_path, index=False)

print("\nForecast Performance Evaluation Completed!")
print("Saved:", output_path)