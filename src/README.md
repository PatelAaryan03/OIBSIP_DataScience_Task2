# 📊 Streamlit Dashboard - India Unemployment Analysis

This interactive Streamlit dashboard provides comprehensive visualization and analysis of unemployment data in India, with focus on COVID-19 impact analysis.

## 🚀 Quick Start

### Option 1: Using the Launch Script (Recommended)

```bash
# From the project root directory
chmod +x run_dashboard.sh
./run_dashboard.sh
```

### Option 2: Manual Launch

```bash
# Activate virtual environment
source .venv/bin/activate

# Navigate to src directory
cd src

# Run Streamlit
streamlit run streamlit_dashboard.py
```

The dashboard will open automatically at: **http://localhost:8501**

---

## 📑 Dashboard Pages

### 1️⃣ **Overview** (Default)
Comprehensive executive summary with:
- **Key Metrics**: Pre-COVID and COVID unemployment rates
- **Quick Stats**: Peak unemployment rates, impact analysis
- **Top Affected States**: Shows the 5 states with highest unemployment
- **COVID-19 Impact**: Visual comparison and percentage impact

### 2️⃣ **Visualizations**
Interactive gallery of all 10 generated visualizations:
- **Line Chart**: Overall unemployment trend
- **State-wise Comparison**: Horizontal bar chart by state
- **COVID Before vs After**: Grouped bar comparison
- **Distribution Histogram**: Unemployment rate distribution
- **Regional Heat Analysis**: Heatmap by state and month
- **Outlier Detection**: Box plots for anomaly detection
- **Correlation Analysis**: Variable relationships
- **State Contribution**: Pie chart of state contributions
- **Multi-State Trend (COVID 2020)**: Top 5 states during 2020
- **Urban vs Rural**: Area-wise comparison

**Features**:
- Select individual visualizations from dropdown
- View descriptions for each chart
- Option to view all visualizations at once

### 3️⃣ **Data Explorer** 
Interactive data exploration tool:
- **Dataset Selection**: Choose between Historical (Pre-COVID) or COVID Period data
- **Region Filter**: Select multiple regions to analyze
- **Summary Statistics**: View count, mean, std dev, min, max
- **Trend Chart**: Visualize unemployment trends for selected regions
- **Raw Data Viewer**: Browse and download raw data as CSV

### 4️⃣ **Analysis**
Detailed analytical insights with three tabs:

**Regional Analysis**:
- Top 10 states by unemployment (pre-COVID vs COVID)
- Side-by-side comparison charts

**Temporal Analysis**:
- Monthly unemployment trend (historical)
- Monthly unemployment trend (COVID period)
- Identifies peak months and recovery patterns

**Statistical Analysis**:
- Pre-COVID statistics (mean, median, std dev, min, max)
- COVID period statistics
- Comparison metrics

---

## 📊 Key Features

### Interactive Elements
- 🔘 Radio buttons and checkboxes for navigation
- 📋 Dropdown menus for visualization selection
- 🎯 Multi-select for region filtering
- 📥 CSV download functionality

### Data Visualization
- 📈 Line charts for trend analysis
- 📊 Bar charts for comparisons
- 🔲 Heatmaps for regional analysis
- 📉 Box plots for outlier detection
- 🥧 Pie charts for contributions

### Performance
- ⚡ Cached data loading for fast performance
- 🎨 Custom CSS styling for better UX
- 📱 Responsive layout (wide mode)

---

## 📈 Key Insights Displayed

### Pre-COVID Analysis
- Average unemployment: ~7-8%
- Top affected states: Tripura, Haryana, Jharkhand
- Regional variations significant

### COVID-19 Impact
- Sharp spike in April-May 2020 (~25% peak)
- Urban areas more affected than rural
- State-wise impacts varied
- Recovery began June 2020 onwards

### Recovery Trends
- Gradual decline from June-July 2020
- Some states recovered faster than others
- Employment-unemployment strong negative correlation

---

## 🛠️ Technical Stack

- **Framework**: Streamlit
- **Data Processing**: pandas, numpy
- **Visualization**: matplotlib, seaborn
- **Image Handling**: Pillow
- **Data Source**: Cleaned CSV files in `../output/`
- **Charts**: PNG files in `../visualizations/`

---

## 📂 File Structure

```
src/
├── streamlit_dashboard.py    # Main dashboard application
└── README.md                 # This file

visualizations/
├── 01_unemployment_trend.png
├── 02_state_wise_comparison.png
├── 03_covid_before_after.png
├── 04_distribution_histogram.png
├── 05_regional_heat_analysis.png
├── 06_outlier_detection_boxplot.png
├── 07_correlation_heatmap.png
├── 08_state_contribution_pie.png
├── 09_multistate_trend.png
└── 10_urban_rural_comparison.png

output/
├── unemployment_india_cleaned.csv
└── unemployment_rate_2020_cleaned.csv
```

---

## ⚙️ Installation & Setup

### Prerequisites
- Python 3.8+
- Virtual environment (.venv)

### Install Dependencies
```bash
pip install -r requirements.txt
```

### Required Files
Ensure the following exist before running:
- `../output/unemployment_india_cleaned.csv`
- `../output/unemployment_rate_2020_cleaned.csv`
- `../visualizations/` (all 10 PNG files)

---

## 💡 Usage Tips

1. **Start with Overview**: Get quick insights about the data
2. **Explore Visualizations**: Understand different aspects through charts
3. **Use Data Explorer**: Filter specific regions for detailed analysis
4. **Review Analysis Tab**: Dive deep into statistical findings

---

## 🔍 Troubleshooting

### Dashboard won't start
```bash
# Ensure virtual environment is activated
source .venv/bin/activate

# Check if streamlit is installed
pip list | grep streamlit

# Reinstall if needed
pip install streamlit
```

### Charts not displaying
- Verify all PNG files exist in `../visualizations/`
- Check file paths are correct
- Clear Streamlit cache: `streamlit cache clear`

### Data loading error
- Verify cleaned CSV files exist in `../output/`
- Check file permissions
- Ensure pandas can read CSV format

---

## 📊 Data Dictionary

### unemployment_india_cleaned.csv
- **Region**: State/Territory name
- **Date**: Record date (DD-MM-YYYY format)
- **Frequency**: Data collection frequency
- **Estimated Unemployment Rate (%)**: Unemployment percentage
- **Estimated Employed**: Number of employed individuals
- **Estimated Labour Participation Rate (%)**: Labour force participation
- **Area**: Urban or Rural

### unemployment_rate_2020_cleaned.csv
- Same columns as above, plus:
- **Region.1**: Duplicate region identifier
- **longitude, latitude**: Geographic coordinates

---

## 📧 Support

For issues or questions, refer to:
- Streamlit Documentation: https://docs.streamlit.io
- Data Source: Ministry of Labour & Employment, India

---

## 📄 License

OIBSIP Data Science Task 2 - Educational Use

---

**Last Updated**: May 2026
**Dashboard Version**: 1.0
