import xarray as xr
import pandas as pd
import glob

file_path = glob.glob("dataset/*.nc")[0]

print("Processing ERA5 data...")

ds = xr.open_dataset(file_path)

df = ds.to_dataframe().reset_index()

# Convert temperature Kelvin to Celsius
df["temperature_c"] = df["t2m"] - 273.15

# Convert pressure Pa to hPa
df["pressure_hpa"] = df["msl"] / 100

# Calculate wind speed
df["wind_speed_ms"] = (
    df["u10"]**2 + df["v10"]**2
)**0.5

df = df.drop(columns=["t2m", "msl"])

df.to_csv("dataset/era5_processed.csv", index=False)

print("ERA5 processing completed!")
print("Total records:", len(df))
print(df.head())
print("\nMissing values:")
print(df.isnull().sum())

ds.close()