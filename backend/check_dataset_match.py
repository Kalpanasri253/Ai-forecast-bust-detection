import pandas as pd

tigge = pd.read_csv("dataset/tigge_processed.csv")
era5 = pd.read_csv("dataset/era5_processed.csv")

print("TIGGE DATA")
print("Rows:", len(tigge))
print("Dates:", tigge["valid_time"].min(), "to", tigge["valid_time"].max())

print("\nERA5 DATA")
print("Rows:", len(era5))
print("Dates:", era5["valid_time"].min(), "to", era5["valid_time"].max())

print("\nTIGGE LATITUDE:")
print(tigge["latitude"].min(), tigge["latitude"].max())

print("\nERA5 LATITUDE:")
print(era5["latitude"].min(), era5["latitude"].max())

print("\nTIGGE LONGITUDE:")
print(tigge["longitude"].min(), tigge["longitude"].max())

print("\nERA5 LONGITUDE:")
print(era5["longitude"].min(), era5["longitude"].max())