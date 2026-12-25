
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project directory
project_root = Path(__file__).resolve().parent.parent

# Load real datasets
matched_file = project_root / "dataset" / "matched_forecast_era5.csv"
evaluation_file = project_root / "dataset" / "real_evaluation_results.csv"
bust_file = project_root / "dataset" / "real_bust_detection_results.csv"

matched_df = pd.read_csv(matched_file)
evaluation_df = pd.read_csv(evaluation_file)
bust_df = pd.read_csv(bust_file)

# Create dashboard
fig, axes = plt.subplots(2, 2, figsize=(15, 10))

fig.suptitle(
    "AI-Based Forecast Bust Detection Dashboard (Real Data)",
    fontsize=16,
    fontweight="bold"
)

# 1. Temperature comparison
sample = matched_df.head(50)

axes[0, 0].plot(
    sample["tigge_temperature_c"].values,
    label="TIGGE Forecast",
    marker="o"
)

axes[0, 0].plot(
    sample["era5_temperature_c"].values,
    label="ERA5 Reference",
    marker="s"
)

axes[0, 0].set_title("Temperature Comparison")
axes[0, 0].set_xlabel("Records")
axes[0, 0].set_ylabel("Temperature (C)")
axes[0, 0].legend()
axes[0, 0].grid(True)

# 2. Pressure comparison
axes[0, 1].plot(
    sample["tigge_pressure_hpa"].values,
    label="TIGGE Forecast",
    marker="o"
)

axes[0, 1].plot(
    sample["era5_pressure_hpa"].values,
    label="ERA5 Reference",
    marker="s"
)

axes[0, 1].set_title("Pressure Comparison")
axes[0, 1].set_xlabel("Records")
axes[0, 1].set_ylabel("Pressure (hPa)")
axes[0, 1].legend()
axes[0, 1].grid(True)

# 3. Real forecast error
axes[1, 0].bar(
    evaluation_df["Weather Parameter"],
    evaluation_df["MAE"]
)

axes[1, 0].set_title("Real Forecast Mean Absolute Error")
axes[1, 0].set_ylabel("MAE")
axes[1, 0].grid(axis="y")

# 4. AI bust detection
status_counts = bust_df["Bust_Status"].value_counts()

axes[1, 1].bar(
    status_counts.index,
    status_counts.values
)

axes[1, 1].set_title("AI-Based Anomaly Detection")
axes[1, 1].set_ylabel("Number of Records")
axes[1, 1].tick_params(axis="x", rotation=15)

plt.tight_layout()

# Save dashboard
output_file = project_root / "frontend" / "weather_dashboard.png"

plt.savefig(output_file, dpi=300, bbox_inches="tight")

print("Real Weather Dashboard Created Successfully!")
print("Total Records:", len(matched_df))
print("Dashboard saved at:", output_file)

plt.show()
