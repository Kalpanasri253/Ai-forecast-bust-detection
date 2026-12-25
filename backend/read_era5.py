import xarray as xr
import glob

files = glob.glob("dataset/*.nc")

if not files:
    print("ERA5 file not found!")
else:
    file_path = files[0]

    print("Reading ERA5 data...")

    ds = xr.open_dataset(file_path)

    print("\nERA5 DATA DETAILS")
    print(ds)

    print("\nVariables:")
    print(list(ds.data_vars))

    print("\nCoordinates:")
    print(list(ds.coords))

    ds.close()