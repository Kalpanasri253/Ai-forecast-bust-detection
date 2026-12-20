import pandas as pd
from pathlib import Path

# Project folder
project_root = Path(__file__).resolve().parent.parent

# Sample forecast and actual weather data
data = {
    "actual_temperature": [28, 30, 29, 32, 31],
    "forecast_temperature": [29, 32, 30, 35, 30],

    "actual_pressure": [1012, 1010, 1008, 1011, 1009],
    "forecast_pressure": [1010, 1012, 1010, 1013, 1008]
}

df = pd.DataFrame(data)

print("FORECAST ERROR CALCULATION")
print("--------------------------")

# Calculate temperature error
df["temperature_error"] = (
    df["actual_temperature"] - df["forecast_temperature"]
)

# Calculate pressure error
df["pressure_error"] = (
    df["actual_pressure"] - df["forecast_pressure"]
)

# Absolute errors
df["absolute_temperature_error"] = df["temperature_error"].abs()
df["absolute_pressure_error"] = df["pressure_error"].abs()

print("\nForecast Error Results:")
print(df)

# Mean Absolute Error
temperature_mae = df["absolute_temperature_error"].mean()
pressure_mae = df["absolute_pressure_error"].mean()

print("\nMean Absolute Error:")
print("Temperature MAE:", temperature_mae)
print("Pressure MAE:", pressure_mae)

# Save results
output_path = project_root / "dataset" / "forecast_error_results.csv"
df.to_csv(output_path, index=False)

print("\nForecast Error Calculation Completed!")
print("Saved:", output_path)