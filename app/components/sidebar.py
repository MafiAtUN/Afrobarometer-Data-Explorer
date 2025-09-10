"""
Sidebar component for the Afrobarometer Streamlit app.
"""

import streamlit as st
import pandas as pd
from typing import Dict, Any, Optional, Tuple
from app.utils.data_loader import (
    find_country_variable, 
    get_country_options, 
    get_variable_types,
    get_variable_info
)


def render_sidebar(df: pd.DataFrame, metadata: Dict[str, Any]) -> Tuple[Optional[str], Optional[str], str]:
    """
    Render the sidebar with filters and controls.
    
    Args:
        df: DataFrame
        metadata: Metadata dictionary
        
    Returns:
        Tuple of (selected_country_code, selected_variable, variable_type)
    """
    st.sidebar.header("📊 Data Filters")
    
    # Basic info
    st.sidebar.markdown("### Dataset Overview")
    st.sidebar.metric("Total Observations", f"{len(df):,}")
    st.sidebar.metric("Total Variables", f"{len(df.columns):,}")
    st.sidebar.metric("Memory Usage", f"{df.memory_usage(deep=True).sum() / 1024**2:.1f} MB")
    
    # Country selector
    country_var, selected_country_code = render_country_selector(df, metadata)
    
    # Variable selection
    selected_variable, variable_type = render_variable_selector(df, metadata)
    
    return selected_country_code, selected_variable, variable_type


def render_country_selector(df: pd.DataFrame, metadata: Dict[str, Any]) -> Tuple[Optional[str], Optional[str]]:
    """
    Render country selector.
    
    Args:
        df: DataFrame (with labeled column names)
        metadata: Metadata dictionary
        
    Returns:
        Tuple of (country_variable, selected_country_code)
    """
    # Find country variable in labeled columns
    country_var = None
    for col in df.columns:
        if "country" in col.lower() and "(" in col:
            country_var = col
            break
    
    if country_var:
        # Get unique countries (values are already labeled)
        unique_countries = df[country_var].dropna().unique()
        
        st.sidebar.markdown("### 🌍 Country Selection")
        selected_country = st.sidebar.selectbox(
            "Select Country:",
            options=unique_countries,
            index=0
        )
        
        # Show observations count for selected country
        country_data = df[df[country_var] == selected_country]
        st.sidebar.metric("Observations in Selected Country", len(country_data))
        
        return country_var, selected_country
    else:
        st.sidebar.warning("No country variable found in dataset")
        return None, None


def render_variable_selector(df: pd.DataFrame, metadata: Dict[str, Any]) -> Tuple[Optional[str], str]:
    """
    Render variable selector.
    
    Args:
        df: DataFrame (with labeled column names)
        metadata: Metadata dictionary
        
    Returns:
        Tuple of (selected_variable, variable_type)
    """
    st.sidebar.markdown("### 📈 Variable Selection")
    
    # Get variable types
    var_types = get_variable_types(df)
    
    # Variable type selector
    var_type = st.sidebar.radio("Variable Type:", ["Numeric", "Categorical", "All"])
    
    if var_type == "Numeric":
        available_vars = var_types['numeric']
    elif var_type == "Categorical":
        available_vars = var_types['categorical']
    else:
        available_vars = var_types['all']
    
    # Variable selector with labels - now using column names directly
    var_options = {}
    for var in available_vars[:50]:  # Limit to first 50 for performance
        # var is now the labeled column name, so we can use it directly
        var_options[var] = var
    
    if var_options:
        selected_var = st.sidebar.selectbox(
            "Select Variable:",
            options=list(var_options.keys()),
            index=0
        )
    else:
        selected_var = None
    
    return selected_var, var_type


def render_export_controls() -> Dict[str, Any]:
    """
    Render export controls in sidebar.
    
    Returns:
        Dictionary with export settings
    """
    st.sidebar.markdown("### 💾 Export Options")
    
    export_format = st.sidebar.radio("Export Format:", ["CSV", "Excel", "JSON"])
    
    include_metadata = st.sidebar.checkbox("Include Variable Labels", value=True)
    
    return {
        "format": export_format,
        "include_metadata": include_metadata
    }


def render_visualization_controls() -> Dict[str, Any]:
    """
    Render visualization controls in sidebar.
    
    Returns:
        Dictionary with visualization settings
    """
    st.sidebar.markdown("### 🎨 Visualization Settings")
    
    chart_height = st.sidebar.slider("Chart Height", 300, 800, 400)
    
    color_scheme = st.sidebar.selectbox(
        "Color Scheme:",
        ["viridis", "plasma", "inferno", "magma", "cividis"]
    )
    
    show_grid = st.sidebar.checkbox("Show Grid", value=True)
    
    return {
        "chart_height": chart_height,
        "color_scheme": color_scheme,
        "show_grid": show_grid
    }
