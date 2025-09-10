"""
Configuration settings for the Afrobarometer application.
"""

import os
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).parent.parent
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw_data"
REFERENCE_DIR = DATA_DIR / "reference"

# Data file paths
DATA_FILE = RAW_DATA_DIR / "R9.Merge_39ctry.20Nov23.final_.release_Updated.4Jun25-3.sav"
CODEBOOK_FILE = REFERENCE_DIR / "AB_R9.MergeCodebook_25Jun24.final_.pdf"

# Streamlit configuration
STREAMLIT_CONFIG = {
    "page_title": "Afrobarometer Data Explorer",
    "page_icon": "🌍",
    "layout": "wide",
    "initial_sidebar_state": "expanded"
}

# Application settings
APP_SETTINGS = {
    "max_variables_display": 50,
    "max_missing_heatmap_vars": 20,
    "default_histogram_bins": 30,
    "max_categorical_values": 15,
    "max_pie_chart_values": 10
}

# Export settings
EXPORT_SETTINGS = {
    "csv_encoding": "utf-8",
    "excel_engine": "openpyxl",
    "json_orient": "records",
    "json_indent": 2
}

# Visualization settings
VIZ_SETTINGS = {
    "color_scale": "viridis",
    "missing_data_color_scale": "Reds",
    "correlation_color_scale": "RdBu_r",
    "default_height": 400,
    "large_height": 600
}

# Country keywords for automatic detection
COUNTRY_KEYWORDS = ["country", "ctry", "nation"]

# Variable type mappings
VARIABLE_TYPES = {
    "numeric": ["int64", "float64", "int32", "float32"],
    "categorical": ["object", "category", "string"]
}
