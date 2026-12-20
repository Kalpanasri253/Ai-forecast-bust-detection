# System Architecture

## AI-Based Forecast Bust Detection for Medium-Range Weather Forecasts

### System Workflow

1. Weather Dataset Collection
2. Data Preprocessing
3. Weather Data Analysis
4. Forecast Error Calculation
5. AI-Based Bust Detection
6. Forecast Performance Evaluation
7. Dashboard Visualization

### Architecture Description

The system receives weather data as input and performs preprocessing to handle missing values. The cleaned data is analysed to understand weather parameters.

Forecast errors are calculated by comparing forecast values with corresponding actual observations. The Isolation Forest algorithm identifies unusual error patterns that may indicate possible forecast busts.

Finally, evaluation metrics and graphical visualizations are generated to present the results.

### Main Components

- Input: Weather forecast and observation data.
- Processing: Data cleaning and analysis.
- Machine Learning: Isolation Forest.
- Evaluation: MAE, RMSE and Bias.
- Output: Forecast error results and visualization dashboard.

### Current Status

The current implementation demonstrates the workflow using sample weather data. Integration and validation with real-world forecast and observation datasets are planned.