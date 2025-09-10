"""
Visualizations page component for the Afrobarometer Streamlit app.
"""

import streamlit as st
import pandas as pd
import numpy as np
from app.utils.data_loader import get_variable_info, get_variable_types
from app.utils.visualizations import (
    create_distribution_plot,
    create_box_plot,
    create_pie_chart,
    create_scatter_plot,
    create_box_plot_by_category
)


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
        st.info("Please select a variable from the sidebar to see visualizations.")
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
    
    st.subheader(f"Analysis: {var_label}")
    
    # Determine if variable is numeric
    is_numeric = var_name in var_types['numeric']
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Distribution plot
        fig = create_distribution_plot(df, var_name, var_label, value_labels, is_numeric)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        if is_numeric:
            # Box plot for numeric variables
            fig = create_box_plot(df, var_name, var_label)
            st.plotly_chart(fig, use_container_width=True)
        else:
            # Pie chart for categorical
            fig = create_pie_chart(df, var_name, var_label, value_labels)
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
        
        # Categorical statistics
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Unique Values", df[var_name].nunique())
        with col2:
            st.metric("Most Common", df[var_name].mode().iloc[0] if len(df[var_name].mode()) > 0 else "N/A")
        with col3:
            st.metric("Mode Frequency", df[var_name].value_counts().iloc[0] if len(df[var_name].value_counts()) > 0 else 0)


def render_variable_comparison(df: pd.DataFrame, metadata: dict):
    """
    Render variable comparison section.
    
    Args:
        df: DataFrame
        metadata: Metadata dictionary
    """
    st.subheader("Variable Comparison")
    
    var_types = get_variable_types(df)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Variable 1 selection
        var1_options = {}
        for var in var_types['all'][:30]:
            var_label, _ = get_variable_info(var, metadata)
            var1_options[f"{var_label} ({var})"] = var
        
        if var1_options:
            selected_var1_label = st.selectbox("Variable 1:", list(var1_options.keys()), key="var1")
            selected_var1 = var1_options[selected_var1_label]
        else:
            selected_var1 = None
    
    with col2:
        if selected_var1:
            # Variable 2 selection (exclude var1)
            var2_options = {k: v for k, v in var1_options.items() if v != selected_var1}
            if var2_options:
                selected_var2_label = st.selectbox("Variable 2:", list(var2_options.keys()), key="var2")
                selected_var2 = var2_options[selected_var2_label]
            else:
                selected_var2 = None
        else:
            selected_var2 = None
    
    # Create comparison plot
    if selected_var1 and selected_var2:
        render_comparison_plot(df, metadata, selected_var1, selected_var2)


def render_comparison_plot(df: pd.DataFrame, metadata: dict, var1: str, var2: str):
    """
    Render comparison plot between two variables.
    
    Args:
        df: DataFrame
        metadata: Metadata dictionary
        var1: First variable name
        var2: Second variable name
    """
    var1_label, _ = get_variable_info(var1, metadata)
    var2_label, _ = get_variable_info(var2, metadata)
    
    var_types = get_variable_types(df)
    
    if var1 in var_types['numeric'] and var2 in var_types['numeric']:
        # Scatter plot for two numeric variables
        fig = create_scatter_plot(df, var1, var1_label, var2, var2_label)
        st.plotly_chart(fig, use_container_width=True)
        
        # Correlation
        corr = df[var1].corr(df[var2])
        st.metric("Correlation Coefficient", f"{corr:.3f}")
        
        # Interpretation
        if abs(corr) > 0.7:
            st.success("Strong correlation")
        elif abs(corr) > 0.3:
            st.info("Moderate correlation")
        else:
            st.warning("Weak correlation")
    
    elif var1 in var_types['categorical'] and var2 in var_types['categorical']:
        # Cross-tabulation
        crosstab = pd.crosstab(df[var1], df[var2])
        st.subheader("Cross-tabulation")
        st.dataframe(crosstab, use_container_width=True)
        
        # Chi-square test
        from scipy.stats import chi2_contingency
        chi2, p_value, dof, expected = chi2_contingency(crosstab)
        st.metric("Chi-square p-value", f"{p_value:.4f}")
    
    else:
        # Mixed types - box plot
        if var1 in var_types['numeric']:
            cat_var, num_var = var2, var1
            cat_label, num_label = var2_label, var1_label
        else:
            cat_var, num_var = var1, var2
            cat_label, num_label = var1_label, var2_label
        
        fig = create_box_plot_by_category(df, cat_var, cat_label, num_var, num_label)
        st.plotly_chart(fig, use_container_width=True)
