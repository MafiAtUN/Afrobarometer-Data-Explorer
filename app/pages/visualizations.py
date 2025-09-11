"""
Visualizations page for the Afrobarometer Data Explorer.
"""

import streamlit as st
import pandas as pd
from typing import Dict, Any, List, Tuple, Optional

from app.utils.visualizations import (
    create_distribution_plot,
    create_pie_chart,
    create_scatter_plot,
    create_box_plot_by_category
)


def get_country_info_for_title(df: pd.DataFrame) -> str:
    """
    Get country information for chart titles.
    
    Args:
        df: DataFrame
        
    Returns:
        String with country information
    """
    if 'Country (COUNTRY)' not in df.columns:
        return ""
    
    countries = df['Country (COUNTRY)'].unique()
    
    if len(countries) == 0:
        return ""
    elif len(countries) == 1:
        return f"({countries[0]})"
    elif len(countries) <= 3:
        return f"({', '.join(countries)})"
    else:
        return f"({countries[0]} + {len(countries)-1} others)"


def render_visualizations_page(df: pd.DataFrame, metadata: dict, selected_variable: str = None):
    """
    Render the visualizations page.
    
    Args:
        df: DataFrame
        metadata: Metadata dictionary
        selected_variable: Selected variable name
    """
    st.header("Data Visualizations")
    
    if selected_variable is not None:
        render_single_variable_analysis(df, metadata, selected_variable)
    else:
        st.info("Please select a variable from the sidebar to see detailed visualizations.")
        render_variable_comparison(df, metadata)


def render_single_variable_analysis(df: pd.DataFrame, metadata: dict, var_name: str):
    """
    Render analysis for a single variable.
    
    Args:
        df: DataFrame
        metadata: Metadata dictionary
        var_name: Variable name
    """
    var_label, value_labels = get_variable_info(var_name, metadata)
    var_types = get_variable_types(df)
    
    # Get country information for titles
    country_info = get_country_info_for_title(df)
    
    st.subheader(f"Analysis: {var_label} {country_info}")
    
    # Determine if variable is numeric
    is_numeric = var_name in var_types['numeric']
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Distribution plot
        fig = create_distribution_plot(df, var_name, f"{var_label} {country_info}", value_labels, is_numeric)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        if is_numeric:
            # Box plot for numeric variables
            fig = create_box_plot(df, var_name, f"{var_label} {country_info}")
            st.plotly_chart(fig, use_container_width=True)
        else:
            # Pie chart for categorical
            fig = create_pie_chart(df, var_name, f"{var_label} {country_info}", value_labels)
            st.plotly_chart(fig, use_container_width=True)
    
    # Summary statistics
    render_variable_summary(df, var_name, var_label, value_labels, is_numeric)


def render_variable_summary(df: pd.DataFrame, var_name: str, var_label: str, 
                          value_labels: dict, is_numeric: bool):
    """
    Render summary statistics for a variable.
    
    Args:
        df: DataFrame
        var_name: Variable name
        var_label: Variable label
        value_labels: Value labels dictionary
        is_numeric: Whether variable is numeric
    """
    st.subheader("Summary Statistics")
    
    if is_numeric:
        stats = df[var_name].describe()
        st.dataframe(stats.to_frame('Statistics'), use_container_width=True)
        
        # Additional numeric statistics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Mean", f"{df[var_name].mean():.2f}")
        with col2:
            st.metric("Median", f"{df[var_name].median():.2f}")
        with col3:
            st.metric("Standard Deviation", f"{df[var_name].std():.2f}")
        with col4:
            st.metric("Range", f"{df[var_name].max() - df[var_name].min():.2f}")
    else:
        value_counts = df[var_name].value_counts()
        if value_labels:
            value_counts.index = [value_labels.get(x, x) for x in value_counts.index]
        
        st.dataframe(value_counts.to_frame('Count'), use_container_width=True)
        
        # Additional categorical statistics
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Total Responses", len(df[var_name].dropna()))
        with col2:
            st.metric("Unique Values", df[var_name].nunique())
        with col3:
            st.metric("Most Common", value_counts.index[0] if len(value_counts) > 0 else "N/A")


def render_variable_comparison(df: pd.DataFrame, metadata: dict):
    """
    Render variable comparison interface.
    
    Args:
        df: DataFrame
        metadata: Metadata dictionary
    """
    st.subheader("Variable Comparison")
    
    # Get available variables (Q3-Q116 only)
    available_vars = []
    for col in df.columns:
        if 'Q' in col and '(' in col:
            q_part = col.split('(')[-1].replace(')', '').strip()
            if q_part.startswith('Q'):
                try:
                    q_num = int(q_part[1:])
                    if 3 <= q_num <= 116:
                        available_vars.append(col)
                except ValueError:
                    pass
    
    if len(available_vars) < 2:
        st.warning("Not enough variables available for comparison.")
        return
    
    col1, col2 = st.columns(2)
    
    with col1:
        var1 = st.selectbox("Select first variable:", available_vars, key="comparison_var1")
    
    with col2:
        var2 = st.selectbox("Select second variable:", available_vars, key="comparison_var2")
    
    if var1 and var2 and var1 != var2:
        render_comparison_plot(df, metadata, var1, var2)


def render_comparison_plot(df: pd.DataFrame, metadata: dict, var1: str, var2: str):
    """
    Render comparison plot between two variables.
    
    Args:
        df: DataFrame
        metadata: Metadata dictionary
        var1: First variable name
        var2: Second variable name
    """
    var1_label, var1_value_labels = get_variable_info(var1, metadata)
    var2_label, var2_value_labels = get_variable_info(var2, metadata)
    
    # Get country information for titles
    country_info = get_country_info_for_title(df)
    
    st.subheader(f"Comparison: {var1_label} vs {var2_label} {country_info}")
    
    # Determine variable types
    var_types = get_variable_types(df)
    var1_numeric = var1 in var_types['numeric']
    var2_numeric = var2 in var_types['numeric']
    
    if var1_numeric and var2_numeric:
        # Scatter plot for numeric vs numeric
        fig = create_scatter_plot(df, var1, var2, f"{var1_label} vs {var2_label} {country_info}")
        st.plotly_chart(fig, use_container_width=True)
    elif not var1_numeric and not var2_numeric:
        # Cross-tabulation for categorical vs categorical
        crosstab = pd.crosstab(df[var1], df[var2])
        
        # Apply value labels if available
        if var1_value_labels:
            crosstab.index = [var1_value_labels.get(x, x) for x in crosstab.index]
        if var2_value_labels:
            crosstab.columns = [var2_value_labels.get(x, x) for x in crosstab.columns]
        
        st.subheader("Cross-tabulation")
        st.dataframe(crosstab, use_container_width=True)
        
        # Chi-square test
        from scipy.stats import chi2_contingency
        chi2, p_value, dof, expected = chi2_contingency(crosstab)
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Chi-square", f"{chi2:.4f}")
        with col2:
            st.metric("p-value", f"{p_value:.4f}")
        with col3:
            st.metric("Degrees of Freedom", dof)
    else:
        # Box plot for mixed types
        numeric_var = var1 if var1_numeric else var2
        categorical_var = var2 if var1_numeric else var1
        
        numeric_label = var1_label if var1_numeric else var2_label
        categorical_label = var2_label if var1_numeric else var1_label
        
        fig = create_box_plot_by_category(df, categorical_var, numeric_var, 
                                        f"{categorical_label} vs {numeric_label} {country_info}")
        st.plotly_chart(fig, use_container_width=True)


def get_variable_info(var_name: str, metadata: dict) -> Tuple[str, dict]:
    """
    Get variable information from metadata.
    
    Args:
        var_name: Variable name
        metadata: Metadata dictionary
        
    Returns:
        Tuple of (variable_label, value_labels)
    """
    var_label = var_name
    value_labels = {}
    
    if 'variable_labels' in metadata and var_name in metadata['variable_labels']:
        var_label = metadata['variable_labels'][var_name]
    
    if 'value_labels' in metadata and var_name in metadata['value_labels']:
        value_labels = metadata['value_labels'][var_name]
    
    return var_label, value_labels


def get_variable_types(df: pd.DataFrame) -> dict:
    """
    Get variable types from DataFrame.
    
    Args:
        df: DataFrame
        
    Returns:
        Dictionary with variable type lists
    """
    numeric_vars = df.select_dtypes(include=['int64', 'float64']).columns.tolist()
    categorical_vars = df.select_dtypes(include=['object', 'category']).columns.tolist()
    
    return {
        'numeric': numeric_vars,
        'categorical': categorical_vars,
        'all': df.columns.tolist()
    }


def create_box_plot(df: pd.DataFrame, var_name: str, title: str):
    """
    Create a box plot for a numeric variable.
    
    Args:
        df: DataFrame
        var_name: Variable name
        title: Plot title
        
    Returns:
        Plotly figure
    """
    import plotly.express as px
    
    fig = px.box(df, y=var_name, title=title)
    fig.update_layout(height=400)
    return fig