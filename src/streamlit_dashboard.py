import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from PIL import Image
import os
from functools import lru_cache

# ============================================================================
# PAGE CONFIGURATION & SETUP
# ============================================================================
st.set_page_config(
    page_title="India Unemployment Analysis",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Get absolute paths
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_PATH = os.path.join(PROJECT_ROOT, 'output')
VIZ_PATH = os.path.join(PROJECT_ROOT, 'visualizations')

# ============================================================================
# STYLING - MINIMAL & CLEAN
# ============================================================================
st.markdown("""
    <style>
    body {
        background-color: #f8f9fa;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    .main {
        background-color: #f8f9fa;
    }
    
    .stApp {
        background-color: #f8f9fa;
    }
    
    [data-testid="stSidebar"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
        color: white;
    }
    
    .header-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 12px;
        margin-bottom: 2rem;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.2);
    }
    
    .header-box h1 {
        color: white;
        margin: 0;
        font-size: 2rem;
        font-weight: bold;
    }
    
    .header-box p {
        color: rgba(255, 255, 255, 0.95);
        margin: 0.5rem 0 0 0;
    }
    
    .metric-box {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #667eea;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
        text-align: center;
    }
    
    .metric-box .label {
        color: #666;
        font-size: 0.9rem;
        font-weight: 500;
        margin-bottom: 0.5rem;
    }
    
    .metric-box .value {
        color: #667eea;
        font-size: 1.8rem;
        font-weight: bold;
    }
    
    .insight-box {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #667eea;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
        margin-bottom: 1rem;
    }
    
    .insight-box h4 {
        color: #667eea;
        margin-top: 0;
        font-weight: 700;
    }
    
    .insight-box p {
        color: #2c3e50;
        margin: 0.5rem 0;
        font-size: 0.95rem;
    }
    
    .chart-container {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
        margin-bottom: 2rem;
    }
    
    .footer {
        text-align: center;
        color: #666;
        font-size: 0.85rem;
        padding: 2rem 1rem;
        border-top: 1px solid #ddd;
        margin-top: 3rem;
    }
    </style>
""", unsafe_allow_html=True)

# ============================================================================
# DATA LOADING (CACHED)
# ============================================================================
@lru_cache(maxsize=2)
def load_data():
    try:
        df1_path = os.path.join(OUTPUT_PATH, 'unemployment_india_cleaned.csv')
        df2_path = os.path.join(OUTPUT_PATH, 'unemployment_rate_2020_cleaned.csv')
        
        df1 = pd.read_csv(df1_path)
        df2 = pd.read_csv(df2_path)
        
        # Parse dates
        df1['Date'] = pd.to_datetime(df1['Date'].str.strip(), format='%d-%m-%Y')
        df2['Date'] = pd.to_datetime(df2['Date'].str.strip(), format='%d-%m-%Y')
        
        return df1, df2
    except Exception as e:
        st.error(f"Error loading data: {str(e)}")
        return None, None

df1, df2 = load_data()

# ============================================================================
# SIDEBAR NAVIGATION
# ============================================================================
st.sidebar.markdown("""
    <div style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                padding: 1.5rem; border-radius: 10px; margin-bottom: 1.5rem;'>
        <h2 style='color: white; margin: 0;'>📊 Navigation</h2>
    </div>
""", unsafe_allow_html=True)

page = st.sidebar.radio(
    "Select Page:",
    ["📈 Overview", "📊 Visualizations"],
    label_visibility="collapsed"
)

st.sidebar.markdown("---")
st.sidebar.markdown("""
    <div style='color: white; font-size: 0.85rem;'>
        <p><strong>Dataset Info:</strong></p>
        <p>📅 Historical: May 2019 - June 2020</p>
        <p>🦠 COVID Period: Jan - Oct 2020</p>
        <p>📍 States: 28 regions analyzed</p>
    </div>
""", unsafe_allow_html=True)

# ============================================================================
# PAGE 1: OVERVIEW
# ============================================================================
if page == "📈 Overview":
    # Header
    st.markdown("""
        <div class='header-box'>
            <h1>📊 India Unemployment Analysis</h1>
            <p>COVID-19 Impact Analysis & Trends (May 2019 - October 2020)</p>
        </div>
    """, unsafe_allow_html=True)
    
    if df1 is not None and df2 is not None:
        # Calculate key metrics
        pre_covid_avg = df1['Estimated Unemployment Rate (%)'].mean()
        covid_avg = df2['Estimated Unemployment Rate (%)'].mean()
        covid_peak = df2['Estimated Unemployment Rate (%)'].max()
        top_state = df1.groupby('Region')['Estimated Unemployment Rate (%)'].mean().idxmax()
        
        # Metrics Row
        st.subheader("📈 Key Metrics")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown(f"""
                <div class='metric-box'>
                    <div class='label'>Pre-COVID Average</div>
                    <div class='value'>{pre_covid_avg:.2f}%</div>
                </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
                <div class='metric-box'>
                    <div class='label'>COVID Average</div>
                    <div class='value'>{covid_avg:.2f}%</div>
                </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
                <div class='metric-box'>
                    <div class='label'>COVID Peak</div>
                    <div class='value'>{covid_peak:.2f}%</div>
                </div>
            """, unsafe_allow_html=True)
        
        with col4:
            impact = ((covid_avg - pre_covid_avg) / pre_covid_avg) * 100
            st.markdown(f"""
                <div class='metric-box'>
                    <div class='label'>Impact %</div>
                    <div class='value' style='color: #e74c3c;'>{impact:.1f}%</div>
                </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Key Insights
        st.subheader("🎯 Key Insights")
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown(f"""
                <div class='insight-box'>
                    <h4>📍 Most Affected State</h4>
                    <p><strong>{top_state}</strong></p>
                    <p>Average unemployment: {df1[df1['Region'] == top_state]['Estimated Unemployment Rate (%)'].mean():.2f}%</p>
                </div>
            """, unsafe_allow_html=True)
            
            # Top 5 states
            top_5 = df1.groupby('Region')['Estimated Unemployment Rate (%)'].mean().nlargest(5)
            states_list = "<br>".join([f"{i+1}. {state} - {rate:.2f}%" for i, (state, rate) in enumerate(top_5.items())])
            st.markdown(f"""
                <div class='insight-box'>
                    <h4>⚠️ Top 5 Affected States</h4>
                    <p>{states_list}</p>
                </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
                <div class='insight-box'>
                    <h4>🦠 COVID-19 Impact</h4>
                    <p><strong>Absolute Increase:</strong> {covid_avg - pre_covid_avg:+.2f}%</p>
                    <p><strong>Percentage Increase:</strong> {impact:.1f}%</p>
                    <p><strong>Peak Month:</strong> May 2020</p>
                </div>
            """, unsafe_allow_html=True)
            
            st.markdown(f"""
                <div class='insight-box'>
                    <h4>📊 Data Summary</h4>
                    <p><strong>Total Records:</strong> {len(df1) + len(df2)}</p>
                    <p><strong>Regions Covered:</strong> {df1['Region'].nunique()}</p>
                    <p><strong>Time Period:</strong> 18 months</p>
                </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Impact Chart
        st.subheader("📉 Pre-COVID vs COVID Impact")
        col1, col2 = st.columns([2, 1])
        
        with col1:
            fig, ax = plt.subplots(figsize=(10, 5))
            categories = ['Pre-COVID\n(Historical Avg)', 'COVID Period\n(2020 Avg)']
            values = [pre_covid_avg, covid_avg]
            colors = ['#3498db', '#e74c3c']
            bars = ax.bar(categories, values, color=colors, alpha=0.85, edgecolor='white', linewidth=2)
            
            # Add value labels
            for bar, val in zip(bars, values):
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height,
                       f'{val:.2f}%', ha='center', va='bottom', fontsize=14, fontweight='bold')
            
            ax.set_ylabel('Unemployment Rate (%)', fontsize=11, fontweight='bold')
            ax.set_ylim(0, max(values) * 1.3)
            ax.grid(True, alpha=0.2, axis='y', linestyle='--')
            ax.set_facecolor('#f8f9fa')
            
            plt.tight_layout()
            st.pyplot(fig, use_container_width=True)
        
        with col2:
            st.markdown(f"""
                <div class='insight-box' style='height: 100%;'>
                    <h4>Summary</h4>
                    <p style='margin: 1rem 0;'>
                        <strong style='font-size: 1.2rem; color: #e74c3c;'>
                            +{covid_avg - pre_covid_avg:.2f}%
                        </strong>
                        <br>Increase in unemployment
                    </p>
                    <p style='color: #666; font-size: 0.9rem;'>
                        The COVID-19 pandemic caused a significant spike in unemployment, with April-May 2020 being the most critical period.
                    </p>
                </div>
            """, unsafe_allow_html=True)

# ============================================================================
# PAGE 2: VISUALIZATIONS
# ============================================================================
elif page == "📊 Visualizations":
    # Header
    st.markdown("""
        <div class='header-box'>
            <h1>📊 Data Visualizations</h1>
            <p>10 Comprehensive Analysis Charts</p>
        </div>
    """, unsafe_allow_html=True)
    
    # Visualization options
    viz_options = {
        "Unemployment Trend": "01_unemployment_trend.png",
        "State-wise Comparison": "02_state_wise_comparison.png",
        "COVID Before vs After": "03_covid_before_after.png",
        "Distribution Histogram": "04_distribution_histogram.png",
        "Regional Heat Analysis": "05_regional_heat_analysis.png",
        "Outlier Detection": "06_outlier_detection_boxplot.png",
        "Correlation Analysis": "07_correlation_heatmap.png",
        "State Contribution": "08_state_contribution_pie.png",
        "Multi-State Trends": "09_multistate_trend.png",
        "Urban vs Rural": "10_urban_rural_comparison.png"
    }
    
    # Chart descriptions
    descriptions = {
        "Unemployment Trend": "Overall unemployment trend comparing historical data and COVID-19 period. Sharp spike in April-May 2020.",
        "State-wise Comparison": "Average unemployment rates by state. Tripura, Haryana, and Jharkhand show highest rates.",
        "COVID Before vs After": "Comparison before and after March 2020 for top 10 states.",
        "Distribution Histogram": "Distribution of unemployment rates in both datasets.",
        "Regional Heat Analysis": "Heatmap showing unemployment by state and month.",
        "Outlier Detection": "Box plots identifying outlier unemployment patterns.",
        "Correlation Analysis": "Relationships between unemployment, employed population, and labour participation.",
        "State Contribution": "Each state's contribution to total employment.",
        "Multi-State Trends": "Unemployment trends for top 5 states during COVID period (2020).",
        "Urban vs Rural": "Unemployment comparison between urban and rural areas."
    }
    
    # Select visualization
    selected_viz = st.selectbox("Select a chart:", list(viz_options.keys()))
    
    if selected_viz:
        viz_path = os.path.join(VIZ_PATH, viz_options[selected_viz])
        
        if os.path.exists(viz_path):
            # Display chart
            image = Image.open(viz_path)
            st.markdown(f"""
                <div class='chart-container'>
                    <h3 style='color: #667eea; margin-top: 0;'>{selected_viz}</h3>
                </div>
            """, unsafe_allow_html=True)
            st.image(image, use_column_width=True)
            
            # Display description
            st.markdown(f"""
                <div class='insight-box'>
                    <h4>📌 Chart Description</h4>
                    <p>{descriptions.get(selected_viz, "")}</p>
                </div>
            """, unsafe_allow_html=True)
        else:
            st.error(f"❌ Chart not found: {viz_path}")
    
    st.markdown("---")
    
    # Gallery view
    if st.checkbox("View All Charts"):
        st.subheader("📹 Complete Gallery")
        
        cols_per_row = 2
        for i, (label, filename) in enumerate(viz_options.items()):
            if i % cols_per_row == 0:
                cols = st.columns(cols_per_row)
            
            with cols[i % cols_per_row]:
                viz_path = os.path.join(VIZ_PATH, filename)
                if os.path.exists(viz_path):
                    st.markdown(f"**{label}**")
                    image = Image.open(viz_path)
                    st.image(image, use_column_width=True)

# ============================================================================
# FOOTER
# ============================================================================
st.markdown("""
    <div class='footer'>
        <p><strong>📊 India Unemployment Analysis Dashboard</strong></p>
        <p>OIBSIP Data Science Task 2 | Comprehensive Unemployment & COVID-19 Impact Analysis</p>
        <p>Data Source: Ministry of Labour & Employment, Government of India</p>
        <p>Dashboard Version 2.0 | May 2026</p>
    </div>
""", unsafe_allow_html=True)
