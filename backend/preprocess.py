
from pathlib import Path
import pandas as pd
import numpy as np

# Project folder path
project_root = Path(__file__).resolve().parent.parent
output_path = project_root / "dataset" / "cleaned_weather.csv"

# Sample weather data (practice only)
data = {
    "temperature": [28, 30, np.nan, 32, 29],
    "pressure": [1012, 1010, 1008, np.nan, 1011],
    "wind_speed": [12, 15, 18, 14, np.nan],
    "humidity": [70, 65, 80, 75, 72]
}

df = pd.DataFrame(data)

print("Original Weather Data:")
print(df)

# Handle missing values
df = df.fillna(df.mean(numeric_only=True))

print("\nCleaned Weather Data:")
print(df)

# Save cleaned dataset
df.to_csv(output_path, index=False)

print("\nPreprocessing completed!")
print("Saved file:", output_path)
