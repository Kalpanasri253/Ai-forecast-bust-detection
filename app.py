
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

st.set_page_config(
    page_title="Weather AI | Forecast Intelligence",
    page_icon="🌦️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- PROFESSIONAL DESIGN ----------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #081426, #10243b);
    color: #eaf4ff;
}
[data-testid="stSidebar"] {
    background: #0b192b;
    border-right: 1px solid #1c3852;
}
h1, h2, h3 {
    color: #eaf7ff !important;
}
p, label, span {
    color: #c5d7e8;
}
div[data-testid="stMetric"] {
    background: #142c45;
    border: 1px solid #24516d;
    padding: 20px;
    border-radius: 14px;
}
div[data-testid="stMetricValue"] {
    color: #36d9e8;
}
div[data-testid="stMetricLabel"] {
    color: #c5d7e8;
}
.hero {
    background: linear-gradient(110deg, #123b5a, #087e91);
    padding: 35px;
    border-radius: 18px;
    margin-bottom: 25px;
    border: 1px solid #277d91;
}
.hero h1 {
    color: white !important;
    font-size: 35px;
}
.hero p {
    color: #e1faff;
    font-size: 17px;
}
.section-card {
    background: #142c45;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #24516d;
    margin-bottom: 15px;
}
.stButton button {
    background: #087e91;
    color: white;
    border-radius: 10px;
    border: none;
}
</style>
""", unsafe_allow_html=True)


# ---------- DATA LOADING ----------
@st.cache_data
def load_data():
    matched = pd.read_csv("dataset/matched_forecast_era5.csv")
    evaluation = pd.read_csv("dataset/real_evaluation_results.csv")
    bust = pd.read_csv("dataset/real_bust_detection_results.csv")
    return matched, evaluation, bust


# ---------- SIDEBAR ----------
st.sidebar.markdown("## 🌦️ WEATHER AI")
st.sidebar.caption("FORECAST INTELLIGENCE SYSTEM")
st.sidebar.divider()

page = st.sidebar.radio(
    "MAIN MENU",
    [
        "Home",
        "About Project",
        "Dataset Explorer",
        "Weather Analysis",
        "AI Bust Detection",
        "Performance Evaluation",
        "Dashboard"
    ]
)

st.sidebar.divider()
st.sidebar.caption("TIGGE + ERA5 DATA")
st.sidebar.caption("Academic Research Project | 2026")


# ---------- MAIN APPLICATION ----------
try:
    matched, evaluation, bust = load_data()

    total = len(matched)
    normal = int((bust["Bust_Status"] == "Normal Forecast").sum())
    possible = int(
        (bust["Bust_Status"] == "Possible Forecast Bust").sum()
    )

    st.markdown("""
    <div class="hero">
        <h1>🌦️ AI-Based Forecast Bust Detection</h1>
        <p>Intelligent Analysis of Medium-Range Weather Forecasts</p>
        <p>Forecast Verification | Machine Learning | Weather Analytics</p>
    </div>
    """, unsafe_allow_html=True)

    # ---------- HOME ----------
    if page == "Home":

        st.subheader("PROJECT OVERVIEW")
        st.write(
            "An intelligent weather analysis system that compares "
            "TIGGE medium-range forecasts with ERA5 reanalysis data, "
            "evaluates forecast errors and identifies unusual error patterns."
        )

        st.markdown("### 📊 Project Statistics")

        c1, c2, c3 = st.columns(3)
        c1.metric("Matched Records", f"{total:,}")
        c2.metric("Normal Forecast", f"{normal:,}")
        c3.metric("Possible Bust Anomalies", f"{possible:,}")

        st.markdown("### 🌍 Weather Parameters")

        a, b, c = st.columns(3)
        a.markdown(
            '<div class="section-card">🌡️<h3>Temperature</h3>'
            '<p>Temperature comparison in °C</p></div>',
            unsafe_allow_html=True
        )
        b.markdown(
            '<div class="section-card">🌬️<h3>Wind Speed</h3>'
            '<p>Wind speed comparison in m/s</p></div>',
            unsafe_allow_html=True
        )
        c.markdown(
            '<div class="section-card">🌡️<h3>Pressure</h3>'
            '<p>Atmospheric pressure in hPa</p></div>',
            unsafe_allow_html=True
        )

        st.markdown("### ⚙️ Technologies")
        st.write(
            "Python  |  Pandas  |  NumPy  |  Scikit-learn  |  "
            "Isolation Forest  |  Matplotlib  |  Streamlit"
        )

    # ---------- ABOUT ----------
    elif page == "About Project":

        st.subheader("📘 About the Project")

        st.markdown("### Problem Statement")
        st.write(
            "Medium-range weather forecasts may differ from "
            "subsequent reanalysis estimates. This project analyses "
            "forecast errors and identifies unusual error patterns "
            "using machine learning."
        )

        st.markdown("### Project Objectives")
        objectives = [
            "Collect TIGGE and ERA5 weather datasets.",
            "Preprocess and match weather records.",
            "Compare temperature, pressure and wind speed.",
            "Calculate MAE, RMSE and Bias.",
            "Identify unusual error patterns using Isolation Forest.",
            "Visualize the analysis through an interactive dashboard."
        ]

        for item in objectives:
            st.markdown(f"✓ {item}")

        st.markdown("### System Workflow")
        st.info(
            "TIGGE Forecast → ERA5 Reanalysis → Data Preprocessing "
            "→ Record Matching → Error Calculation → AI Detection "
            "→ Performance Evaluation → Dashboard"
        )

        st.markdown("### Technology Stack")
        st.write(
            "Python, Pandas, NumPy, Scikit-learn, Matplotlib and Streamlit."
        )

    # ---------- DATASET ----------
    elif page == "Dataset Explorer":

        st.subheader("📂 Dataset Explorer")

        c1, c2 = st.columns(2)
        c1.markdown(
            '<div class="section-card"><h3>TIGGE</h3>'
            '<p>Medium-range weather forecast dataset.</p></div>',
            unsafe_allow_html=True
        )
        c2.markdown(
            '<div class="section-card"><h3>ERA5</h3>'
            '<p>Weather reanalysis dataset used as a reference.</p></div>',
            unsafe_allow_html=True
        )

        st.write("Study period: January 2024")
        st.write("ERA5 comparison area: 18°–20°N, 80°–82°E")
        st.write(f"Matched records: {total:,}")

        st.markdown("### Search Matched Records")
        search = st.text_input("Search in dataset", placeholder="Enter a value")

        if search:
            filtered = matched[
                matched.astype(str).apply(
                    lambda col: col.str.contains(search, case=False, na=False)
                ).any(axis=1)
            ]
        else:
            filtered = matched

        st.dataframe(filtered, width="stretch", height=400)

        st.download_button(
            "⬇️ Download Matched Dataset",
            matched.to_csv(index=False).encode("utf-8"),
            file_name="matched_forecast_era5.csv",
            mime="text/csv"
        )

    # ---------- WEATHER ANALYSIS ----------
    elif page == "Weather Analysis":

        st.subheader("📈 Weather Parameter Analysis")

        parameter = st.selectbox(
            "Select Weather Parameter",
            ["Temperature", "Pressure", "Wind Speed"]
        )

        columns = {
            "Temperature": (
                "tigge_temperature_c", "era5_temperature_c", "°C"
            ),
            "Pressure": (
                "tigge_pressure_hpa", "era5_pressure_hpa", "hPa"
            ),
            "Wind Speed": (
                "tigge_wind_speed_ms", "era5_wind_speed_ms", "m/s"
            )
        }

        forecast_col, reference_col, unit = columns[parameter]

        fig, ax = plt.subplots(figsize=(11, 4))
        fig.patch.set_facecolor("#142c45")
        ax.set_facecolor("#142c45")

        ax.plot(
            matched[forecast_col].head(100).reset_index(drop=True),
            label="TIGGE Forecast",
            linewidth=2
        )
        ax.plot(
            matched[reference_col].head(100).reset_index(drop=True),
            label="ERA5 Reference",
            linewidth=2
        )

        ax.set_title(parameter + " Comparison", color="white")
        ax.set_xlabel("Records", color="white")
        ax.set_ylabel(unit, color="white")
        ax.tick_params(colors="white")
        ax.legend()
        ax.grid(alpha=0.2)

        st.pyplot(fig)
        plt.close(fig)

        st.caption("Showing the first 100 matched records.")

    # ---------- AI BUST DETECTION ----------
    elif page == "AI Bust Detection":

        st.subheader("🤖 AI-Based Bust Detection")

        c1, c2, c3 = st.columns(3)
        c1.metric("Total Records", f"{len(bust):,}")
        c2.metric("Normal Forecast", f"{normal:,}")
        c3.metric("Possible Bust", f"{possible:,}")

        counts = bust["Bust_Status"].value_counts()

        fig, ax = plt.subplots(figsize=(8, 4))
        fig.patch.set_facecolor("#142c45")
        ax.set_facecolor("#142c45")

        ax.bar(
            counts.index,
            counts.values,
            color=["#20b8c5", "#e6a23c"][:len(counts)]
        )
        ax.set_title("AI Detection Summary", color="white")
        ax.set_ylabel("Number of Records", color="white")
        ax.tick_params(colors="white")

        st.pyplot(fig)
        plt.close(fig)

        st.markdown("### Detection Results")
        st.dataframe(bust.head(100), width="stretch")

        st.warning(
            "Possible Forecast Bust indicates an anomaly flagged by "
            "Isolation Forest. It is not a confirmed forecast failure."
        )

    # ---------- PERFORMANCE ----------
    elif page == "Performance Evaluation":

        st.subheader("📊 Forecast Performance Evaluation")

        st.dataframe(evaluation, width="stretch")

        metric = st.selectbox(
            "Choose Evaluation Metric",
            ["MAE", "RMSE", "Bias"]
        )

        fig, ax = plt.subplots(figsize=(9, 4))
        fig.patch.set_facecolor("#142c45")
        ax.set_facecolor("#142c45")

        ax.bar(
            evaluation["Weather Parameter"],
            evaluation[metric],
            color="#20b8c5"
        )
        ax.set_title(metric + " Comparison", color="white")
        ax.set_ylabel(metric, color="white")
        ax.tick_params(colors="white")

        st.pyplot(fig)
        plt.close(fig)

        st.caption(
            "MAE and RMSE represent error magnitude. "
            "Bias represents the average signed error."
        )

    # ---------- DASHBOARD ----------
    elif page == "Dashboard":

        st.subheader("🌐 Weather Dashboard")

        image_path = "frontend/weather_dashboard.png"

        if os.path.exists(image_path):
            st.image(image_path, width="stretch")
        else:
            st.error("Dashboard image not found.")

        st.markdown("### Evaluation Summary")
        st.dataframe(evaluation, width="stretch")

except FileNotFoundError as e:
    st.error(f"Required dataset file not found: {e}")
    st.info("Check the processed CSV files in the dataset folder.")

st.divider()
st.caption(
    "AI-Based Forecast Bust Detection | Academic Project | 2026"
)
