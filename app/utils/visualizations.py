"""
Visualization utilities for Afrobarometer data.
Creates interactive charts using Plotly.
"""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
from typing import Dict, Any, Optional, List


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
    Create distribution plot for a variable.
    
    Args:
        df: DataFrame
        var_name: Variable name
        var_label: Variable label
        value_labels: Value labels dictionary
        is_numeric: Whether variable is numeric
        
    Returns:
        Plotly figure
    """
    if is_numeric:
        fig = px.histogram(
            df, 
            x=var_name,
            title=f"Distribution of {var_label}",
            nbins=30
        )
    else:
        # Categorical variable
        value_counts = df[var_name].value_counts().head(15)
        
        # Apply value labels if available
        if value_labels:
            value_counts.index = [value_labels.get(x, x) for x in value_counts.index]
        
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
    Create pie chart for categorical variable.
    
    Args:
        df: DataFrame
        var_name: Variable name
        var_label: Variable label
        value_labels: Value labels dictionary
        
    Returns:
        Plotly figure
    """
    value_counts = df[var_name].value_counts().head(10)
    
    if value_labels:
        value_counts.index = [value_labels.get(x, x) for x in value_counts.index]
    
    fig = px.pie(
        values=value_counts.values,
        names=value_counts.index,
        title=f"Distribution of {var_label}"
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


def create_country_map(df: pd.DataFrame, country_name: str, var_name: str = None, 
                      var_label: str = None, value_labels: Dict = None) -> go.Figure:
    """
    Create a map visualization for a specific country.
    
    Args:
        df: DataFrame
        country_name: Name of the country to map
        var_name: Variable name for coloring (optional)
        var_label: Variable label for title
        value_labels: Value labels dictionary
        
    Returns:
        Plotly figure
    """
    # Filter data for the specific country
    country_data = df[df['Country (COUNTRY)'] == country_name].copy()
    
    if len(country_data) == 0:
        # Create empty map if no data
        fig = go.Figure()
        fig.add_trace(go.Scattergeo(
            mode='markers',
            marker=dict(size=1, color='lightgray'),
            name='No Data'
        ))
        fig.update_layout(
            title=f"No data available for {country_name}",
            geo=dict(
                scope='africa',
                showland=True,
                landcolor='lightgray',
                showocean=True,
                oceancolor='lightblue'
            )
        )
        return fig
    
    # Get country coordinates (simplified - using approximate center points)
    country_coords = {
        'Algeria': {'lat': 28.0339, 'lon': 1.6596},
        'Angola': {'lat': -11.2027, 'lon': 17.8739},
        'Benin': {'lat': 9.3077, 'lon': 2.3158},
        'Botswana': {'lat': -22.3285, 'lon': 24.6849},
        'Burkina Faso': {'lat': 12.2383, 'lon': -1.5616},
        'Cameroon': {'lat': 7.3697, 'lon': 12.3547},
        'Cape Verde': {'lat': 16.5388, 'lon': -24.0132},
        'Côte d\'Ivoire': {'lat': 7.5400, 'lon': -5.5471},
        'Egypt': {'lat': 26.0975, 'lon': 30.0444},
        'Eswatini': {'lat': -26.5225, 'lon': 31.4659},
        'Ethiopia': {'lat': 9.1450, 'lon': 40.4897},
        'Gabon': {'lat': -0.8037, 'lon': 11.6094},
        'Gambia': {'lat': 13.4432, 'lon': -15.3101},
        'Ghana': {'lat': 7.9465, 'lon': -1.0232},
        'Guinea': {'lat': 9.6412, 'lon': -9.6966},
        'Kenya': {'lat': -0.0236, 'lon': 37.9062},
        'Lesotho': {'lat': -29.6100, 'lon': 28.2336},
        'Liberia': {'lat': 6.4281, 'lon': -9.4295},
        'Madagascar': {'lat': -18.7669, 'lon': 46.8691},
        'Malawi': {'lat': -13.2543, 'lon': 34.3015},
        'Mali': {'lat': 17.5707, 'lon': -3.9962},
        'Mauritius': {'lat': -20.3484, 'lon': 57.5522},
        'Morocco': {'lat': 31.6295, 'lon': -7.9811},
        'Mozambique': {'lat': -18.6657, 'lon': 35.5296},
        'Namibia': {'lat': -22.9576, 'lon': 18.4904},
        'Niger': {'lat': 16.0000, 'lon': 8.0000},
        'Nigeria': {'lat': 9.0765, 'lon': 7.3986},
        'São Tomé and Príncipe': {'lat': 0.1864, 'lon': 6.6131},
        'Senegal': {'lat': 14.4974, 'lon': -14.4524},
        'Sierra Leone': {'lat': 8.4606, 'lon': -11.7799},
        'South Africa': {'lat': -30.5595, 'lon': 22.9375},
        'Sudan': {'lat': 12.8628, 'lon': 30.2176},
        'Tanzania': {'lat': -6.3690, 'lon': 34.8888},
        'Togo': {'lat': 8.6195, 'lon': 0.8248},
        'Tunisia': {'lat': 33.8869, 'lon': 9.5375},
        'Uganda': {'lat': 1.3733, 'lon': 32.2903},
        'Zambia': {'lat': -13.1339, 'lon': 27.8493},
        'Zimbabwe': {'lat': -19.0154, 'lon': 29.1549}
    }
    
    # Get coordinates for the country
    coords = country_coords.get(country_name, {'lat': 0, 'lon': 0})
    
    # Create the map
    fig = go.Figure()
    
    if var_name and var_name in country_data.columns:
        # Color by variable if provided
        var_data = country_data[var_name].dropna()
        
        if len(var_data) > 0:
            # Create color mapping
            if value_labels:
                # For categorical variables, use value labels
                unique_values = var_data.unique()
                colors = px.colors.qualitative.Set3[:len(unique_values)]
                color_map = dict(zip(unique_values, colors))
            else:
                # For numeric variables, use continuous color scale
                color_map = None
            
            # Add scatter points
            fig.add_trace(go.Scattergeo(
                lat=[coords['lat']],
                lon=[coords['lon']],
                mode='markers',
                marker=dict(
                    size=20,
                    color=var_data.mean() if not value_labels else var_data.mode().iloc[0] if len(var_data.mode()) > 0 else 0,
                    colorscale='Viridis' if not value_labels else None,
                    colorbar=dict(title=var_label) if not value_labels else None,
                    showscale=not value_labels
                ),
                text=f"{country_name}<br>Respondents: {len(country_data):,}<br>Variable: {var_label or 'N/A'}",
                hovertemplate="%{text}<extra></extra>",
                name=country_name
            ))
        else:
            # No data for the variable
            fig.add_trace(go.Scattergeo(
                lat=[coords['lat']],
                lon=[coords['lon']],
                mode='markers',
                marker=dict(size=20, color='lightgray'),
                text=f"{country_name}<br>Respondents: {len(country_data):,}<br>No data for selected variable",
                hovertemplate="%{text}<extra></extra>",
                name=country_name
            ))
    else:
        # Simple country marker
        fig.add_trace(go.Scattergeo(
            lat=[coords['lat']],
            lon=[coords['lon']],
            mode='markers',
            marker=dict(
                size=20,
                color='blue',
                symbol='circle'
            ),
            text=f"{country_name}<br>Respondents: {len(country_data):,}",
            hovertemplate="%{text}<extra></extra>",
            name=country_name
        ))
    
    # Update layout
    fig.update_layout(
        title=f"Map: {country_name}" + (f" - {var_label}" if var_label else ""),
        geo=dict(
            scope='africa',
            showland=True,
            landcolor='lightgray',
            showocean=True,
            oceancolor='lightblue',
            showlakes=True,
            lakecolor='lightblue',
            showrivers=True,
            rivercolor='lightblue'
        ),
        height=500
    )
    
    return fig


def create_multi_country_maps(df: pd.DataFrame, countries: List[str], var_name: str = None, 
                             var_label: str = None, value_labels: Dict = None) -> go.Figure:
    """
    Create multiple country maps in a subplot layout.
    
    Args:
        df: DataFrame
        countries: List of country names
        var_name: Variable name for coloring (optional)
        var_label: Variable label for title
        value_labels: Value labels dictionary
        
    Returns:
        Plotly figure with subplots
    """
    if not countries:
        return go.Figure()
    
    # Calculate subplot layout
    n_countries = len(countries)
    if n_countries == 1:
        return create_country_map(df, countries[0], var_name, var_label, value_labels)
    
    # Determine subplot layout - limit to 12 countries max for better visualization
    if n_countries > 12:
        countries = countries[:12]  # Limit to first 12 countries
        n_countries = 12
    
    if n_countries <= 2:
        rows, cols = 1, 2
    elif n_countries <= 4:
        rows, cols = 2, 2
    elif n_countries <= 6:
        rows, cols = 2, 3
    elif n_countries <= 9:
        rows, cols = 3, 3
    else:
        rows, cols = 4, 3
    
    # Create subplots
    fig = make_subplots(
        rows=rows, cols=cols,
        subplot_titles=countries,
        specs=[[{"type": "geo"} for _ in range(cols)] for _ in range(rows)]
    )
    
    # Country coordinates (same as above)
    country_coords = {
        'Algeria': {'lat': 28.0339, 'lon': 1.6596},
        'Angola': {'lat': -11.2027, 'lon': 17.8739},
        'Benin': {'lat': 9.3077, 'lon': 2.3158},
        'Botswana': {'lat': -22.3285, 'lon': 24.6849},
        'Burkina Faso': {'lat': 12.2383, 'lon': -1.5616},
        'Cameroon': {'lat': 7.3697, 'lon': 12.3547},
        'Cape Verde': {'lat': 16.5388, 'lon': -24.0132},
        'Côte d\'Ivoire': {'lat': 7.5400, 'lon': -5.5471},
        'Egypt': {'lat': 26.0975, 'lon': 30.0444},
        'Eswatini': {'lat': -26.5225, 'lon': 31.4659},
        'Ethiopia': {'lat': 9.1450, 'lon': 40.4897},
        'Gabon': {'lat': -0.8037, 'lon': 11.6094},
        'Gambia': {'lat': 13.4432, 'lon': -15.3101},
        'Ghana': {'lat': 7.9465, 'lon': -1.0232},
        'Guinea': {'lat': 9.6412, 'lon': -9.6966},
        'Kenya': {'lat': -0.0236, 'lon': 37.9062},
        'Lesotho': {'lat': -29.6100, 'lon': 28.2336},
        'Liberia': {'lat': 6.4281, 'lon': -9.4295},
        'Madagascar': {'lat': -18.7669, 'lon': 46.8691},
        'Malawi': {'lat': -13.2543, 'lon': 34.3015},
        'Mali': {'lat': 17.5707, 'lon': -3.9962},
        'Mauritius': {'lat': -20.3484, 'lon': 57.5522},
        'Morocco': {'lat': 31.6295, 'lon': -7.9811},
        'Mozambique': {'lat': -18.6657, 'lon': 35.5296},
        'Namibia': {'lat': -22.9576, 'lon': 18.4904},
        'Niger': {'lat': 16.0000, 'lon': 8.0000},
        'Nigeria': {'lat': 9.0765, 'lon': 7.3986},
        'São Tomé and Príncipe': {'lat': 0.1864, 'lon': 6.6131},
        'Senegal': {'lat': 14.4974, 'lon': -14.4524},
        'Sierra Leone': {'lat': 8.4606, 'lon': -11.7799},
        'South Africa': {'lat': -30.5595, 'lon': 22.9375},
        'Sudan': {'lat': 12.8628, 'lon': 30.2176},
        'Tanzania': {'lat': -6.3690, 'lon': 34.8888},
        'Togo': {'lat': 8.6195, 'lon': 0.8248},
        'Tunisia': {'lat': 33.8869, 'lon': 9.5375},
        'Uganda': {'lat': 1.3733, 'lon': 32.2903},
        'Zambia': {'lat': -13.1339, 'lon': 27.8493},
        'Zimbabwe': {'lat': -19.0154, 'lon': 29.1549}
    }
    
    # Add each country to its subplot
    for i, country in enumerate(countries):
        row = (i // cols) + 1
        col = (i % cols) + 1
        
        # Filter data for the country
        country_data = df[df['Country (COUNTRY)'] == country].copy()
        coords = country_coords.get(country, {'lat': 0, 'lon': 0})
        
        if len(country_data) > 0:
            if var_name and var_name in country_data.columns:
                var_data = country_data[var_name].dropna()
                if len(var_data) > 0:
                    color_value = var_data.mean() if not value_labels else var_data.mode().iloc[0] if len(var_data.mode()) > 0 else 0
                else:
                    color_value = 'lightgray'
            else:
                color_value = 'blue'
            
            fig.add_trace(
                go.Scattergeo(
                    lat=[coords['lat']],
                    lon=[coords['lon']],
                    mode='markers',
                    marker=dict(
                        size=15,
                        color=color_value,
                        colorscale='Viridis' if var_name and not value_labels else None,
                        showscale=False
                    ),
                    text=f"Respondents: {len(country_data):,}",
                    hovertemplate="%{text}<extra></extra>",
                    name=country,
                    showlegend=False
                ),
                row=row, col=col
            )
        else:
            fig.add_trace(
                go.Scattergeo(
                    lat=[coords['lat']],
                    lon=[coords['lon']],
                    mode='markers',
                    marker=dict(size=15, color='lightgray'),
                    text="No data",
                    hovertemplate="%{text}<extra></extra>",
                    name=country,
                    showlegend=False
                ),
                row=row, col=col
            )
    
    # Update layout
    fig.update_layout(
        title=f"Country Maps" + (f" - {var_label}" if var_label else ""),
        height=400 * rows,
        showlegend=False
    )
    
    # Update geo subplots
    for i in range(1, rows + 1):
        for j in range(1, cols + 1):
            fig.update_geos(
                scope='africa',
                showland=True,
                landcolor='lightgray',
                showocean=True,
                oceancolor='lightblue',
                row=i, col=j
            )
    
    return fig
