from pathlib import Path
import pandas as pd

# Project directory
project_root = Path(__file__).resolve().parent.parent

# Load cleaned dataset
file_path = project_root / "dataset" / "cleaned_weather.csv"

df = pd.read_csv(file_path)

print("WEATHER DATA ANALYSIS")
print("---------------------")

# Temperature analysis
print("\nTemperature Analysis:")
print("Average:", df["temperature"].mean())
print("Maximum:", df["temperature"].max())
print("Minimum:", df["temperature"].min())

# Pressure analysis
print("\nPressure Analysis:")
print("Average:", df["pressure"].mean())

# Wind speed analysis
print("\nWind Speed Analysis:")
print("Average:", df["wind_speed"].mean())

# Humidity analysis
print("\nHumidity Analysis:")
print("Average:", df["humidity"].mean())

# Correlation analysis
print("\nWeather Parameter Correlation:")
print(df.corr(numeric_only=True))

print("\nWeather Data Analysis Completed!")