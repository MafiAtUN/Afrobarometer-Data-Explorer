"""
Hierarchical sidebar component for the Afrobarometer Streamlit app.
Features country grouping and country selection with text search.
"""

import streamlit as st
import pandas as pd
from typing import Dict, Any, Optional, Tuple, List
from app.utils.preprocessed_data_loader import (
    get_country_list, 
    get_country_groupings, 
    get_countries_in_groupings
)


def render_sidebar(df: pd.DataFrame, metadata: Dict[str, Any]) -> Tuple[Optional[List[str]], Optional[List[str]], Optional[str], str]:
    """
    Render the hierarchical sidebar with country grouping and country filters.
    
    Args:
        df: DataFrame
        metadata: Metadata dictionary
        
    Returns:
        Tuple of (selected_country_groups, selected_countries, selected_variable, variable_type)
    """
    st.sidebar.header("📊 Data Filters")
    
    # Country grouping selector
    selected_country_groups = render_country_grouping_selector(df)
    
    # Country selector (filtered by groupings)
    selected_countries = render_country_selector(df, selected_country_groups)
    
    # Variable selection
    selected_variable, variable_type = render_variable_selector(df, metadata)
    
    return selected_country_groups, selected_countries, selected_variable, variable_type


def render_country_grouping_selector(df: pd.DataFrame) -> Optional[List[str]]:
    """
    Render country grouping selector with text search and multi-select.
    
    Args:
        df: DataFrame
        
    Returns:
        List of selected country groupings
    """
    st.sidebar.markdown("### 🌍 Country Grouping Selection")
    
    # Get unique country groupings from the data
    unique_groupings = get_country_groupings(df)
    
    if not unique_groupings:
        st.sidebar.warning("No country groupings found")
        return None
    
    # Searchable multi-select for country groupings
    selected_groupings = st.sidebar.multiselect(
        "🔍 Select Country Groupings:",
        options=unique_groupings,
        default=[],
        key="country_groupings",
        help="Type to search and select country groupings. Countries will be filtered based on your selection.",
        placeholder="Type to search groupings..."
    )
    
    # Show count of selected groupings
    if selected_groupings:
        st.sidebar.info(f"Selected {len(selected_groupings)} grouping(s)")
        
        # Show which countries are in the selected groupings
        countries_in_groupings = get_countries_in_groupings(df, selected_groupings)
        st.sidebar.info(f"Countries in selected groupings: {len(countries_in_groupings)}")
    
    return selected_groupings if selected_groupings else None


def render_country_selector(df: pd.DataFrame, selected_groupings: Optional[List[str]]) -> Optional[List[str]]:
    """
    Render country selector filtered by selected groupings.
    
    Args:
        df: DataFrame
        selected_groupings: List of selected country groupings
        
    Returns:
        List of selected countries
    """
    st.sidebar.markdown("### 🏳️ Country Selection")
    
    # Get available countries based on selected groupings
    if selected_groupings:
        available_countries = get_countries_in_groupings(df, selected_groupings)
        if not available_countries:
            st.sidebar.warning("No countries found in selected groupings")
            return None
    else:
        # If no groupings selected, show all countries
        available_countries = get_country_list(df)
        if not available_countries:
            st.sidebar.warning("No countries found in dataset")
            return None
    
    # Searchable multi-select for countries
    selected_countries = st.sidebar.multiselect(
        "🔍 Select Countries:",
        options=available_countries,
        default=[],
        key="countries",
        help="Type to search and select countries. Leave empty to include all available countries.",
        placeholder="Type to search countries..."
    )
    
    # Show count of selected countries
    if selected_countries:
        st.sidebar.info(f"Selected {len(selected_countries)} country/countries")
        
        # Show observations count for selected countries
        total_obs = 0
        for country in selected_countries:
            country_data = df[df['Country (COUNTRY)'] == country]
            total_obs += len(country_data)
        st.sidebar.metric("Total Observations", f"{total_obs:,}")
    
    return selected_countries if selected_countries else None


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
    var_type = st.sidebar.radio("Variable Type:", ["All", "Numeric", "Categorical"], index=0)
    
    if var_type == "Numeric":
        available_vars = var_types['numeric']
    elif var_type == "Categorical":
        available_vars = var_types['categorical']
    else:
        available_vars = var_types['all']
    
    # Filter variables to show only Q3 to Q116
    filtered_vars = []
    for var in available_vars:
        # Extract the Q number from the variable name (e.g., "Q3. Overall direction of the country (Q3)" -> "Q3")
        if 'Q' in var and '(' in var:
            # Look for pattern like "Q3)" or "Q116)"
            q_part = var.split('(')[-1].replace(')', '').strip()
            if q_part.startswith('Q'):
                try:
                    q_num = int(q_part[1:])  # Extract number after Q
                    if 3 <= q_num <= 116:
                        filtered_vars.append(var)
                except ValueError:
                    pass
    
    # Searchable multi-select for variables
    if filtered_vars:
        selected_vars = st.sidebar.multiselect(
            "🔍 Select Variables:",
            options=filtered_vars,
            default=[],
            key="variables",
            help="Type to search and select variables. Leave empty to include all available variables.",
            placeholder="Type to search variables..."
        )
        
        # For compatibility, return the first selected variable or None
        selected_var = selected_vars[0] if selected_vars else None
    else:
        selected_var = None
    
    return selected_var, var_type


def get_variable_types(df: pd.DataFrame) -> Dict[str, List[str]]:
    """
    Get variable types from the DataFrame.
    
    Args:
        df: DataFrame
        
    Returns:
        Dictionary with variable types
    """
    numeric_vars = []
    categorical_vars = []
    
    for col in df.columns:
        if df[col].dtype in ['int64', 'float64']:
            numeric_vars.append(col)
        else:
            categorical_vars.append(col)
    
    return {
        'numeric': numeric_vars,
        'categorical': categorical_vars,
        'all': list(df.columns)
    }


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