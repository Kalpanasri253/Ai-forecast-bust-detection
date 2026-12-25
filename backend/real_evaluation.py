import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error
import numpy as np

print("Loading matched forecast data...")

df = pd.read_csv("dataset/matched_forecast_era5.csv")

error_columns = {
    "Temperature": "temperature_error",
    "Pressure": "pressure_error",
    "Wind Speed": "wind_error"
}

results = []

for name, column in error_columns.items():

    errors = df[column].dropna()

    mae = mean_absolute_error(
        [0] * len(errors), errors
    )

    rmse = np.sqrt(mean_squared_error(
        [0] * len(errors), errors
    ))

    bias = errors.mean()

    results.append({
        "Weather Parameter": name,
        "MAE": mae,
        "RMSE": rmse,
        "Bias": bias,
        "Records": len(errors)
    })

    print(f"\n{name}")
    print("MAE:", round(mae, 4))
    print("RMSE:", round(rmse, 4))
    print("Bias:", round(bias, 4))

result_df = pd.DataFrame(results)

result_df.to_csv(
    "dataset/real_evaluation_results.csv",
    index=False
)

print("\nReal evaluation completed!")
print(result_df)
print("\nSaved: dataset/real_evaluation_results.csv")