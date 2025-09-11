#!/bin/bash

# Afrobarometer Data Explorer Launcher
echo "🌍 Starting Afrobarometer Data Explorer..."
echo "=========================================="

# Check if virtual environment exists
if [ ! -d "afrobarometer_env" ]; then
    echo "📦 Creating virtual environment..."
    python -m venv afrobarometer_env
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source afrobarometer_env/bin/activate

# Check if data file exists
if [ ! -f "data/raw_data/R9.Merge_39ctry.20Nov23.final_.release_Updated.4Jun25-3.sav" ]; then
    echo "❌ Error: Data file not found!"
    echo "Please ensure the .sav file is in the data/raw_data/ directory"
    exit 1
fi

# Check if requirements are installed
echo "📦 Checking dependencies..."
python -c "import streamlit, pyreadstat, plotly" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "📥 Installing dependencies..."
    pip install -r requirements.txt
fi

echo "🚀 Launching Streamlit app..."
echo "The app will open in your browser at: http://localhost:8501"
echo "Press Ctrl+C to stop the app"
echo ""

# Run the Streamlit app
streamlit run app.py