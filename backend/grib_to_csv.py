
import cfgrib
import pandas as pd

file_path = "dataset/tigge_data.grib"

print("Reading TIGGE GRIB data...")

groups = cfgrib.open_datasets(
    file_path,
    backend_kwargs={"indexpath": ""}
)

dataframes = []

for ds in groups:
    df = ds.to_dataframe().reset_index()
    dataframes.append(df)

weather_data = dataframes[0]

for df in dataframes[1:]:
    weather_data = pd.merge(
        weather_data,
        df,
        on=["step", "latitude", "longitude", "time"],
        how="outer"
    )

output_path = "dataset/tigge_weather_data.csv"

weather_data.to_csv(output_path, index=False)

print("CSV conversion completed!")
print("Rows:", len(weather_data))
print("Columns:", list(weather_data.columns))
print("Saved at:", output_path)
