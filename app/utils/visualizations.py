"""
Visualization utilities for Afrobarometer data.
Creates interactive charts using Plotly.
"""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
from typing import Dict, Any, Optional


def create_missing_values_heatmap(df: pd.DataFrame, max_vars: int = 20) -> go.Figure:
    """
    Create missing values heatmap.
    
    Args:
        df: DataFrame
        max_vars: Maximum number of variables to show
        
    Returns:
        Plotly figure
    """
    # Sample columns for heatmap
    sample_cols = df.columns[:max_vars]
    missing_data = df[sample_cols].isnull()
    
    fig = px.imshow(
        missing_data.T,
        aspect="auto",
        color_continuous_scale="Reds",
        title=f"Missing Values Heatmap (First {max_vars} Variables)"
    )
    fig.update_layout(height=400)
    return fig


def create_distribution_plot(df: pd.DataFrame, var_name: str, var_label: str, 
                           value_labels: Dict = None, is_numeric: bool = True) -> go.Figure:
    """
    Create distribution plot for a variable with enhanced labeling.
    
    Args:
        df: DataFrame (should already contain labeled data)
        var_name: Variable name
        var_label: Variable label
        value_labels: Value labels dictionary (for fallback)
        is_numeric: Whether variable is numeric
        
    Returns:
        Plotly figure
    """
    if is_numeric:
        fig = px.histogram(
            df, 
            x=var_name,
            title=f"Distribution of {var_label}",
            nbins=30,
            labels={var_name: var_label}
        )
    else:
        # Categorical variable - data should already be labeled
        value_counts = df[var_name].value_counts().head(15)
        
        # If data is still numeric, apply labels
        if value_labels and any(isinstance(x, (int, float)) for x in value_counts.index if pd.notna(x)):
            labeled_counts = {}
            for value, count in value_counts.items():
                if pd.notna(value):
                    if isinstance(value, (int, float)) and value in value_labels:
                        label = value_labels[value]
                    else:
                        label = str(value)
                    labeled_counts[label] = count
                else:
                    labeled_counts["Missing"] = count
            value_counts = pd.Series(labeled_counts)
        
        fig = px.bar(
            x=value_counts.values,
            y=value_counts.index,
            orientation='h',
            title=f"Distribution of {var_label}",
            labels={'x': 'Count', 'y': var_label}
        )
    
    fig.update_layout(height=400)
    return fig


def create_box_plot(df: pd.DataFrame, var_name: str, var_label: str) -> go.Figure:
    """
    Create box plot for numeric variable.
    
    Args:
        df: DataFrame
        var_name: Variable name
        var_label: Variable label
        
    Returns:
        Plotly figure
    """
    fig = px.box(
        df,
        y=var_name,
        title=f"Box Plot: {var_label}"
    )
    fig.update_layout(height=400)
    return fig


def create_pie_chart(df: pd.DataFrame, var_name: str, var_label: str, 
                    value_labels: Dict = None) -> go.Figure:
    """
    Create pie chart for categorical variable with enhanced labeling.
    
    Args:
        df: DataFrame (should already contain labeled data)
        var_name: Variable name
        var_label: Variable label
        value_labels: Value labels dictionary (for fallback)
        
    Returns:
        Plotly figure
    """
    value_counts = df[var_name].value_counts().head(10)
    
    # If data is still numeric, apply labels
    if value_labels and any(isinstance(x, (int, float)) for x in value_counts.index if pd.notna(x)):
        labeled_counts = {}
        for value, count in value_counts.items():
            if pd.notna(value):
                if isinstance(value, (int, float)) and value in value_labels:
                    label = value_labels[value]
                else:
                    label = str(value)
                labeled_counts[label] = count
            else:
                labeled_counts["Missing"] = count
        value_counts = pd.Series(labeled_counts)
    
    fig = px.pie(
        values=value_counts.values,
        names=value_counts.index,
        title=f"Distribution of {var_label}",
        color_discrete_sequence=px.colors.qualitative.Set3
    )
    fig.update_layout(height=400)
    return fig


def create_scatter_plot(df: pd.DataFrame, var1_name: str, var1_label: str,
                       var2_name: str, var2_label: str) -> go.Figure:
    """
    Create scatter plot for two numeric variables.
    
    Args:
        df: DataFrame
        var1_name: First variable name
        var1_label: First variable label
        var2_name: Second variable name
        var2_label: Second variable label
        
    Returns:
        Plotly figure
    """
    fig = px.scatter(
        df,
        x=var1_name,
        y=var2_name,
        title=f"{var1_label} vs {var2_label}",
        opacity=0.6
    )
    return fig


def create_box_plot_by_category(df: pd.DataFrame, cat_var: str, cat_label: str,
                               num_var: str, num_label: str) -> go.Figure:
    """
    Create box plot for numeric variable by categorical variable.
    
    Args:
        df: DataFrame
        cat_var: Categorical variable name
        cat_label: Categorical variable label
        num_var: Numeric variable name
        num_label: Numeric variable label
        
    Returns:
        Plotly figure
    """
    fig = px.box(
        df,
        x=cat_var,
        y=num_var,
        title=f"{num_label} by {cat_label}"
    )
    return fig


def create_correlation_heatmap(df: pd.DataFrame, numeric_vars: list) -> go.Figure:
    """
    Create correlation heatmap for numeric variables.
    
    Args:
        df: DataFrame
        numeric_vars: List of numeric variable names
        
    Returns:
        Plotly figure
    """
    if len(numeric_vars) < 2:
        return None
    
    # Calculate correlation matrix
    corr_matrix = df[numeric_vars].corr()
    
    fig = px.imshow(
        corr_matrix,
        text_auto=True,
        aspect="auto",
        title="Correlation Matrix of Numeric Variables",
        color_continuous_scale="RdBu_r"
    )
    
    fig.update_layout(height=600)
    return fig


def create_summary_metrics_plot(df: pd.DataFrame, numeric_vars: list) -> go.Figure:
    """
    Create summary metrics visualization.
    
    Args:
        df: DataFrame
        numeric_vars: List of numeric variable names
        
    Returns:
        Plotly figure
    """
    if not numeric_vars:
        return None
    
    # Calculate summary statistics
    summary_stats = df[numeric_vars].describe().T
    
    # Create subplots
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=('Mean', 'Standard Deviation', 'Min', 'Max'),
        specs=[[{"type": "bar"}, {"type": "bar"}],
               [{"type": "bar"}, {"type": "bar"}]]
    )
    
    # Add traces
    fig.add_trace(
        go.Bar(x=summary_stats.index, y=summary_stats['mean'], name='Mean'),
        row=1, col=1
    )
    
    fig.add_trace(
        go.Bar(x=summary_stats.index, y=summary_stats['std'], name='Std Dev'),
        row=1, col=2
    )
    
    fig.add_trace(
        go.Bar(x=summary_stats.index, y=summary_stats['min'], name='Min'),
        row=2, col=1
    )
    
    fig.add_trace(
        go.Bar(x=summary_stats.index, y=summary_stats['max'], name='Max'),
        row=2, col=2
    )
    
    fig.update_layout(height=600, showlegend=False, title_text="Summary Statistics")
    return fig


def create_enhanced_categorical_plot(df: pd.DataFrame, var_name: str, var_label: str, 
                                   value_labels: Dict = None, plot_type: str = 'bar') -> go.Figure:
    """
    Create enhanced categorical plot with better labeling and formatting.
    
    Args:
        df: DataFrame
        var_name: Variable name
        var_label: Variable label
        value_labels: Value labels dictionary
        plot_type: Type of plot ('bar', 'pie', 'horizontal_bar')
        
    Returns:
        Plotly figure
    """
    value_counts = df[var_name].value_counts()
    
    # Apply value labels if available
    if value_labels:
        labeled_counts = {}
        for value, count in value_counts.items():
            if pd.notna(value):
                label = value_labels.get(value, f"Unknown ({value})")
                labeled_counts[label] = count
            else:
                labeled_counts["Missing"] = count
        value_counts = pd.Series(labeled_counts)
    
    # Limit to top 15 categories for readability
    value_counts = value_counts.head(15)
    
    if plot_type == 'pie':
        fig = px.pie(
            values=value_counts.values,
            names=value_counts.index,
            title=f"Distribution of {var_label}",
            color_discrete_sequence=px.colors.qualitative.Set3
        )
    elif plot_type == 'horizontal_bar':
        fig = px.bar(
            x=value_counts.values,
            y=value_counts.index,
            orientation='h',
            title=f"Distribution of {var_label}",
            labels={'x': 'Count', 'y': var_label},
            color=value_counts.values,
            color_continuous_scale='Blues'
        )
    else:  # default to vertical bar
        fig = px.bar(
            x=value_counts.index,
            y=value_counts.values,
            title=f"Distribution of {var_label}",
            labels={'x': var_label, 'y': 'Count'},
            color=value_counts.values,
            color_continuous_scale='Blues'
        )
    
    fig.update_layout(height=400)
    return fig


def create_comparison_plot_with_labels(df: pd.DataFrame, var1: str, var1_label: str,
                                     var2: str, var2_label: str, metadata: Dict[str, Any]) -> go.Figure:
    """
    Create comparison plot between two variables with enhanced labeling.
    
    Args:
        df: DataFrame
        var1: First variable name
        var1_label: First variable label
        var2: Second variable name
        var2_label: Second variable label
        metadata: Metadata dictionary
        
    Returns:
        Plotly figure
    """
    # Get value labels for both variables
    var1_value_labels = metadata.get('value_labels', {}).get(var1, {})
    var2_value_labels = metadata.get('value_labels', {}).get(var2, {})
    
    # Create cross-tabulation
    crosstab = pd.crosstab(df[var1], df[var2])
    
    # Apply labels if available
    if var1_value_labels:
        crosstab.index = [var1_value_labels.get(x, f"Unknown ({x})") for x in crosstab.index]
    if var2_value_labels:
        crosstab.columns = [var2_value_labels.get(x, f"Unknown ({x})") for x in crosstab.columns]
    
    # Create heatmap
    fig = px.imshow(
        crosstab.values,
        x=crosstab.columns,
        y=crosstab.index,
        color_continuous_scale='Blues',
        title=f"{var1_label} vs {var2_label}",
        labels={'x': var2_label, 'y': var1_label, 'color': 'Count'}
    )
    
    fig.update_layout(height=500)
    return fig
