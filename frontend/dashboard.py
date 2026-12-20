import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project directory
project_root = Path(__file__).resolve().parent.parent

# Load datasets
error_file = project_root / "dataset" / "forecast_error_results.csv"
evaluation_file = project_root / "dataset" / "evaluation_results.csv"
bust_file = project_root / "dataset" / "bust_detection_results.csv"

error_df = pd.read_csv(error_file)
evaluation_df = pd.read_csv(evaluation_file)
bust_df = pd.read_csv(bust_file)

# Create dashboard
fig, axes = plt.subplots(2, 2, figsize=(14, 9))

fig.suptitle(
    "AI-Based Weather Forecast Bust Detection Dashboard",
    fontsize=16
)

# 1. Temperature comparison
axes[0, 0].plot(
    error_df["actual_temperature"],
    marker="o",
    label="Actual Temperature"
)

axes[0, 0].plot(
    error_df["forecast_temperature"],
    marker="s",
    label="Forecast Temperature"
)

axes[0, 0].set_title("Temperature Comparison")
axes[0, 0].set_xlabel("Data Records")
axes[0, 0].set_ylabel("Temperature (C)")
axes[0, 0].legend()
axes[0, 0].grid(True)

# 2. Pressure comparison
axes[0, 1].plot(
    error_df["actual_pressure"],
    marker="o",
    label="Actual Pressure"
)

axes[0, 1].plot(
    error_df["forecast_pressure"],
    marker="s",
    label="Forecast Pressure"
)

axes[0, 1].set_title("Pressure Comparison")
axes[0, 1].set_xlabel("Data Records")
axes[0, 1].set_ylabel("Pressure (hPa)")
axes[0, 1].legend()
axes[0, 1].grid(True)

# 3. Forecast error
axes[1, 0].bar(
    ["Temperature", "Pressure"],
    [
        error_df["absolute_temperature_error"].mean(),
        error_df["absolute_pressure_error"].mean()
    ]
)

axes[1, 0].set_title("Average Forecast Error")
axes[1, 0].set_ylabel("Absolute Error")

# 4. Bust detection results
status_counts = bust_df["bust_status"].value_counts()

axes[1, 1].bar(
    status_counts.index,
    status_counts.values
)

axes[1, 1].set_title("AI Bust Detection Results")
axes[1, 1].set_ylabel("Number of Records")
axes[1, 1].tick_params(axis="x", rotation=15)

plt.tight_layout()

# Save dashboard
output_file = project_root / "frontend" / "weather_dashboard.png"

plt.savefig(output_file, dpi=300, bbox_inches="tight")

print("Weather Dashboard Created Successfully!")
print("Dashboard saved at:", output_file)

plt.show()