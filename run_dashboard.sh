#!/bin/bash
# Launch Streamlit Dashboard

# Activate virtual environment
source .venv/bin/activate

# Change to src directory
cd src

# Run Streamlit app
echo "🚀 Starting Unemployment Analysis Dashboard..."
echo "📊 Dashboard will open at: http://localhost:8501"
echo ""
echo "Press Ctrl+C to stop the dashboard"
echo ""

streamlit run streamlit_dashboard.py
