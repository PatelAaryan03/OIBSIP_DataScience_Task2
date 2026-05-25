# India Unemployment Analytics Dashboard

## 📋 Project Overview

A comprehensive interactive dashboard analyzing unemployment trends in India using Streamlit and Plotly. This project visualizes unemployment rates across different states, time periods, and employment areas, providing insights into pre-COVID, COVID, and post-COVID unemployment patterns.

## 🎯 Objectives

- Analyze unemployment trends across India's states and regions
- Compare employment patterns between rural and urban areas
- Track COVID-19's impact on unemployment rates
- Provide interactive visualizations for data exploration
- Generate actionable insights from labor force participation data

## 📊 Features

### Dashboard Capabilities
- **KPI Metrics**: National averages for unemployment rate, employment, and labor participation
- **Interactive Charts**: 
  - Overall unemployment trend (time-series analysis)
  - State-wise unemployment comparison
  - Rural vs Urban employment analysis
  - Correlation heatmaps
  - Distribution histograms
  - Monthly unemployment patterns

- **Multi-Page Interface**:
  - Overview (summary statistics & trends)
  - State Analysis (detailed regional breakdown)
  - COVID Impact (pandemic period analysis)
  - Deep Dive (advanced analytics)
  - Gallery (visualization collection)
  - Data Explorer (raw data viewing)

- **Dynamic Filters**: Filter by state, date range, and area type for targeted analysis

## 📁 Project Structure

```
OIBSIP_DataScience_Task2/
├── README.md
├── requirements.txt
├── Data/
│   ├── Unemployment in India.csv (768 records)
│   └── Unemployment_Rate_upto_11_2020.csv
├── notebooks/
│   ├── 01_data_loading.ipynb
│   ├── 02_data_cleaning.ipynb
│   └── 03_data_visualization.ipynb
├── src/
│   ├── dashboard.py (Main Streamlit application)
│   └── README.md
├── output/
│   ├── unemployment_india_cleaned.csv
│   └── unemployment_rate_2020_cleaned.csv
└── visualizations/
```

## 📈 Data Sources

### Unemployment in India.csv
- **Records**: 768
- **Columns**: Region, Date, Frequency, Estimated Unemployment Rate (%), Estimated Employed, Estimated Labour Participation Rate (%), Area
- **Date Range**: Historical unemployment data (DD-MM-YYYY format)
- **Coverage**: Multiple Indian states and union territories

### Unemployment_Rate_upto_11_2020.csv
- **Focus**: 2020 unemployment data up to November
- **Purpose**: COVID-19 impact analysis

## 🛠️ Tech Stack

- **Streamlit 1.28+**: Interactive web framework
- **Plotly 5.18+**: Interactive visualization library
- **Pandas 2.1+**: Data manipulation and analysis
- **NumPy**: Numerical computations
- **Python 3.14+**: Programming language

## ⚙️ Installation

### Prerequisites
- Python 3.8 or higher
- Virtual environment (venv)

### Setup Steps

1. **Clone/Navigate to project**:
   ```bash
   cd /Users/aaryanpatel/Desktop/Intenship/OIBSIP_DataScience_Task2
   ```

2. **Create virtual environment**:
   ```bash
   python -m venv .venv
   ```

3. **Activate virtual environment**:
   ```bash
   source .venv/bin/activate  # macOS/Linux
   # or
   .venv\Scripts\activate  # Windows
   ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## 🚀 Running the Dashboard

```bash
source .venv/bin/activate
streamlit run src/dashboard.py
```

The dashboard will open at: **http://localhost:8504**

## 📊 Key Visualizations

1. **Unemployment Trend**: Time-series chart showing national unemployment evolution
2. **State Comparison**: Horizontal bar chart ranking states by unemployment rate
3. **Area Analysis**: Rural vs Urban employment patterns
4. **Heatmaps**: State × Month unemployment correlation matrix
5. **Distribution**: Histogram of unemployment rates across regions
6. **Labour Participation**: Trend analysis of workforce participation

## 🔍 Data Processing

### Data Cleaning Pipeline
- Whitespace removal from column names
- Date parsing with flexible format handling (DD-MM-YYYY)
- Missing value handling (NaT for invalid dates)
- Null unemployment rate removal
- Temporal sorting and indexing

### Handled Data Issues
- Date format: `31-05-2019` parsed using `dayfirst=True`
- Column names: Stripped leading/trailing spaces
- Missing values: Filtered automatically

## 💡 Insights Generated

- Pre-COVID average unemployment: ~4.42%
- COVID period peak: ~21.14%
- Regional variations: Up to 76.74% in specific areas/periods
- Labour participation stability: ~42% average
- Urban vs Rural disparities: Significant differences in employment rates

## 📝 Usage Tips

- **Date Filtering**: Select date ranges to focus on specific periods
- **State Selection**: Choose individual states or compare multiple
- **Area Type**: Toggle between Rural, Urban, or both
- **Hover Tooltips**: Hover over charts for detailed values
- **Data Explorer**: Download cleaned datasets for external analysis

## ✅ Data Validation

- ✓ 1,007 total records loaded successfully
- ✓ All dates parsed correctly
- ✓ No missing unemployment rate values
- ✓ State names standardized
- ✓ Ready for production analysis

## 📄 License

Open source project for educational and analytical purposes

## 👤 Author

Created as part of OIBSIP Data Science Internship Program - Task 2

---

**Status**: ✅ Fully Operational | **Last Updated**: May 2026