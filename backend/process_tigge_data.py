
import pandas as pd

# Load real TIGGE data
df = pd.read_csv("dataset/tigge_weather_data.csv")

# Keep required columns
df = df[
    [
        "step",
        "time",
        "valid_time",
        "latitude",
        "longitude",
        "u10",
        "v10",
        "t2m",
        "msl"
    ]
].copy()

# Convert temperature from Kelvin to Celsius
df["temperature_c"] = df["t2m"] - 273.15

# Convert pressure from Pascal to hPa
df["pressure_hpa"] = df["msl"] / 100

# Calculate wind speed
df["wind_speed_ms"] = (
    df["u10"] ** 2 + df["v10"] ** 2
) ** 0.5

# Remove unnecessary original unit columns
df = df.drop(columns=["t2m", "msl"])

# Save processed data
df.to_csv("dataset/tigge_processed.csv", index=False)

print("TIGGE preprocessing completed!")
print("Total records:", len(df))
print("\nProcessed data:")
print(df.head())

print("\nMissing values:")
print(df.isnull().sum())
