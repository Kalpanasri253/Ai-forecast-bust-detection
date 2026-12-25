import pandas as pd
import numpy as np

print("Loading TIGGE and ERA5 datasets...")

tigge = pd.read_csv("dataset/tigge_processed.csv")
era5 = pd.read_csv("dataset/era5_processed.csv")

# Convert dates
tigge["valid_time"] = pd.to_datetime(tigge["valid_time"])
era5["valid_time"] = pd.to_datetime(era5["valid_time"])

# Keep only common geographical area
tigge = tigge[
    (tigge["latitude"] >= 18) &
    (tigge["latitude"] <= 20) &
    (tigge["longitude"] >= 80) &
    (tigge["longitude"] <= 82)
].copy()

print("TIGGE records in common area:", len(tigge))

# Interpolate ERA5 values to TIGGE grid
print("Matching ERA5 grid with TIGGE grid...")

era5_rows = []

for valid_time, group in tigge.groupby("valid_time"):
    reference = era5[era5["valid_time"] == valid_time]

    if reference.empty:
        continue

    for _, row in group.iterrows():
        distances = (
            (reference["latitude"] - row["latitude"]) ** 2 +
            (reference["longitude"] - row["longitude"]) ** 2
        )

        nearest_index = distances.idxmin()
        actual = reference.loc[nearest_index]

        era5_rows.append({
            "valid_time": valid_time,
            "latitude": row["latitude"],
            "longitude": row["longitude"],
            "tigge_temperature_c": row["temperature_c"],
            "era5_temperature_c": actual["temperature_c"],
            "tigge_pressure_hpa": row["pressure_hpa"],
            "era5_pressure_hpa": actual["pressure_hpa"],
            "tigge_wind_speed_ms": row["wind_speed_ms"],
            "era5_wind_speed_ms": actual["wind_speed_ms"]
        })

matched = pd.DataFrame(era5_rows)

if matched.empty:
    print("No matching records found. Check valid_time values.")
else:
    matched["temperature_error"] = (
        matched["tigge_temperature_c"] - matched["era5_temperature_c"]
    )

    matched["pressure_error"] = (
        matched["tigge_pressure_hpa"] - matched["era5_pressure_hpa"]
    )

    matched["wind_error"] = (
        matched["tigge_wind_speed_ms"] - matched["era5_wind_speed_ms"]
    )

    matched.to_csv("dataset/matched_forecast_era5.csv", index=False)

    print("\nMatching completed!")
    print("Matched records:", len(matched))
    print("\nFirst 5 records:")
    print(matched.head())

    print("\nMean Absolute Errors:")
    print("Temperature MAE:", matched["temperature_error"].abs().mean())
    print("Pressure MAE:", matched["pressure_error"].abs().mean())
    print("Wind MAE:", matched["wind_error"].abs().mean())

    print("\nSaved: dataset/matched_forecast_era5.csv")