# AI-Based Forecast Bust Detection for Medium-Range Weather Forecasts

## 1. Project Overview

Weather forecasting plays an important role in agriculture, transportation, disaster management, and daily life. However, medium-range weather forecasts may sometimes contain significant errors.

This project develops an AI-based system to analyse weather forecast data, calculate forecast errors, evaluate forecasting performance, and identify unusual forecast error patterns using machine learning.

The project integrates TIGGE forecast data from ECMWF and ERA5 reanalysis data from Copernicus Climate Data Store (CDS).

Weather parameters analysed include:
- Temperature
- Atmospheric pressure
- Wind speed

## 2. Problem Statement

Medium-range weather forecasts may sometimes differ significantly from reference weather conditions. Identifying these errors manually can be difficult.

Therefore, an automated system is developed to compare forecast data with reference reanalysis data, calculate forecast errors, and identify possible forecast busts using machine learning techniques.

## 3. Objectives

- To collect and preprocess real-world weather datasets.
- To analyse important weather parameters.
- To compare forecast data with ERA5 reanalysis data.
- To calculate forecast errors using statistical metrics.
- To identify unusual forecast error patterns using Isolation Forest.
- To evaluate forecast performance using MAE, RMSE, and Bias.
- To visualize the results through a graphical dashboard.

## 4. Proposed System

The proposed system consists of six major modules.

It processes TIGGE forecast data and ERA5 reanalysis data, matches corresponding forecast and reference values, calculates errors, applies machine learning for anomaly detection, and presents the results through a dashboard.

## 5. Modules

### Module 1: Dataset Collection and Preprocessing
- Collects TIGGE medium-range forecast data.
- Collects ERA5 hourly reanalysis data.
- Converts GRIB and NetCDF datasets into CSV format.
- Converts temperature from Kelvin to Celsius.
- Converts pressure from Pascal to hectopascal.
- Calculates wind speed from wind components.
- Checks missing values and prepares datasets.

### Module 2: Weather Data Analysis
Analyses weather parameters such as temperature, atmospheric pressure, and wind speed using Python and Pandas.

### Module 3: Forecast Error Calculation
Compares TIGGE forecast values with corresponding ERA5 reference values using valid time and nearest-grid matching.

Calculates temperature, pressure, and wind speed errors.

### Module 4: AI-Based Bust Detection
Uses the Isolation Forest machine learning algorithm to identify unusual forecast error patterns.

The model classifies records as:
- Normal Forecast
- Possible Forecast Bust

These are anomaly detection labels and do not independently confirm meteorological forecast failures.

### Module 5: Forecast Performance Evaluation
Evaluates forecast performance using:
- MAE – Mean Absolute Error
- RMSE – Root Mean Squared Error
- Bias – Average signed error

### Module 6: Visualization and Dashboard
Uses Matplotlib to display:
- Temperature comparison
- Pressure comparison
- Forecast error metrics
- AI anomaly detection results

The dashboard is saved as `frontend/weather_dashboard.png`.

## 6. Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Visualization | Matplotlib |
| Forecast Dataset | TIGGE |
| Reference Dataset | ERA5 Reanalysis |
| Data Formats | GRIB, NetCDF, CSV |
| Dashboard | Matplotlib |

## 7. Dataset Details

### TIGGE Dataset
- Source: ECMWF / Copernicus Climate Data Store
- Dataset: TIGGE Global Medium-Range Ensemble Forecasts
- Forecast period: January 2024
- Forecast variables: Temperature, pressure, and wind components.

### ERA5 Dataset
- Source: Copernicus Climate Data Store
- Dataset: ERA5 Hourly Data on Single Levels
- Period: 4 January 2024 to 11 January 2024
- Variables: Temperature, pressure, and wind components.
- Geographic area: 18°N–20°N and 80°E–82°E.

ERA5 is used as a reference reanalysis dataset, not as direct ground-based observations.

## 8. Project Structure

```text
Ai-forecast-bust-detection/
│
├── backend/
│   ├── preprocess.py
│   ├── analysis.py
│   ├── error_calculation.py
│   ├── evaluation.py
│   ├── grib_to_csv.py
│   ├── process_tigge_data.py
│   ├── read_era5.py
│   ├── process_era5_data.py
│   ├── check_dataset_match.py
│   ├── match_forecast_era5.py
│   ├── real_evaluation.py
│   └── requirements.txt
│
├── dataset/
│   ├── cleaned_weather.csv
│   ├── tigge_weather_data.csv
│   ├── tigge_processed.csv
│   ├── era5_processed.csv
│   ├── matched_forecast_era5.csv
│   ├── real_evaluation_results.csv
│   └── real_bust_detection_results.csv
│
├── frontend/
│   ├── dashboard.py
│   └── weather_dashboard.png
│
├── models/
│   ├── bust_detection.py
│   └── real_bust_detection.py
│
├── docs/
│
└── README.md
```

Raw GRIB and NetCDF files are not included in the GitHub repository.

## 9. Experimental Results

The system successfully matched 644 forecast records with ERA5 reference values over the common geographic region.

### Forecast Evaluation Results

| Weather Parameter | MAE | RMSE | Bias |
|---|---:|---:|---:|
| Temperature | 1.2046 °C | 1.5671 °C | -0.3298 °C |
| Pressure | 0.8914 hPa | 1.1051 hPa | -0.8852 hPa |
| Wind Speed | 0.4495 m/s | 0.5720 m/s | +0.1326 m/s |

### AI Bust Detection Results

The Isolation Forest model was configured with a contamination value of 0.05.

| Detection Status | Records |
|---|---:|
| Normal Forecast | 611 |
| Possible Forecast Bust | 33 |
| Total | 644 |

The 33 records represent possible anomalies identified by the model. They are not confirmed meteorological forecast busts.

These results are preliminary because the comparison uses nearest-grid matching over a limited geographic area.

## 10. How to Run the Project

Install the required packages:

```bash
pip install -r backend/requirements.txt
```

Run TIGGE processing:

```bash
python backend/process_tigge_data.py
```

Run ERA5 processing:

```bash
python backend/process_era5_data.py
```

Match forecast and reference data:

```bash
python backend/match_forecast_era5.py
```

Run real forecast evaluation:

```bash
python backend/real_evaluation.py
```

Run AI bust detection:

```bash
python models/real_bust_detection.py
```

Generate the dashboard:

```bash
python frontend/dashboard.py
```

Note: The raw TIGGE GRIB and ERA5 NetCDF input files must be available in the dataset folder before running their respective processing scripts.

## 11. Future Enhancements

- Expand the geographical coverage of ERA5 reference data.
- Improve spatial interpolation and forecast-reference matching.
- Validate anomalies against additional observations.
- Analyse different forecast lead times separately.
- Improve machine learning models for forecast bust detection.
- Develop an interactive web-based dashboard.
- Compare forecast performance across different seasons and weather conditions.

## 12. Conclusion

The project demonstrates an AI-based approach to medium-range weather forecast error analysis and anomaly detection.

By integrating TIGGE forecast data with ERA5 reanalysis data, the system performs forecast-reference matching, calculates evaluation metrics, identifies unusual error patterns using Isolation Forest, and visualizes the results through a dashboard.

The project provides a foundation for further research and development in AI-assisted weather forecast verification.