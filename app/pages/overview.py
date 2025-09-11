"""
Overview page component for the Afrobarometer Streamlit app.
"""

import streamlit as st
import pandas as pd
from app.utils.data_loader import get_missing_data_summary
from app.utils.visualizations import create_missing_values_heatmap


def render_overview_page(df: pd.DataFrame, metadata: dict):
    """
    Render the overview page.
    
    Args:
        df: DataFrame
        metadata: Metadata dictionary
    """
    st.header("Dataset Overview")
    
    # Key metrics
    render_key_metrics(df)
    
    # Data preview
    render_data_preview(df)
    
    # Missing values analysis
    render_missing_values_analysis(df)
    
    # Download section at the end
    render_download_section(df)


def render_key_metrics(df: pd.DataFrame):
    """
    Render key metrics cards.
    
    Args:
        df: DataFrame
    """
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Observations", f"{len(df):,}")
    
    with col2:
        missing_pct = (df.isnull().sum().sum() / (len(df) * len(df.columns)) * 100)
        st.metric("Missing Data %", f"{missing_pct:.1f}%")
    
    with col3:
        numeric_count = len(df.select_dtypes(include=['number']).columns)
        st.metric("Numeric Variables", numeric_count)
    
    with col4:
        categorical_count = len(df.select_dtypes(include=['object', 'category']).columns)
        st.metric("Categorical Variables", categorical_count)


def render_data_preview(df: pd.DataFrame):
    """
    Render data preview section.
    
    Args:
        df: DataFrame
    """
    st.subheader("Data Preview")
    
    # Show first few rows
    st.dataframe(df.head(10), use_container_width=True)
    
    # Show column information
    with st.expander("Column Information"):
        col_info = pd.DataFrame({
            'Column': df.columns,
            'Data Type': df.dtypes,
            'Non-Null Count': df.count(),
            'Null Count': df.isnull().sum(),
            'Null Percentage': (df.isnull().sum() / len(df) * 100).round(2)
        })
        st.dataframe(col_info, use_container_width=True)


def render_missing_values_analysis(df: pd.DataFrame):
    """
    Render missing values analysis.
    
    Args:
        df: DataFrame
    """
    st.subheader("Missing Values Analysis")
    
    # Get missing data summary
    missing_summary = get_missing_data_summary(df)
    
    if len(missing_summary) > 0:
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**Top 10 Variables with Missing Values:**")
            st.dataframe(missing_summary.head(10), use_container_width=True)
        
        with col2:
            # Missing values heatmap
            if len(df.columns) > 0:
                fig = create_missing_values_heatmap(df)
                st.plotly_chart(fig, use_container_width=True)
    else:
        st.success("No missing values found in the dataset!")


def render_data_quality_summary(df: pd.DataFrame):
    """
    Render data quality summary.
    
    Args:
        df: DataFrame
    """
    st.subheader("Data Quality Summary")
    
    # Calculate quality metrics
    total_cells = len(df) * len(df.columns)
    missing_cells = df.isnull().sum().sum()
    complete_cells = total_cells - missing_cells
    
    quality_metrics = {
        "Total Cells": f"{total_cells:,}",
        "Complete Cells": f"{complete_cells:,}",
        "Missing Cells": f"{missing_cells:,}",
        "Completeness %": f"{(complete_cells/total_cells)*100:.1f}%"
    }
    
    # Display metrics
    cols = st.columns(len(quality_metrics))
    for i, (metric, value) in enumerate(quality_metrics.items()):
        with cols[i]:
            st.metric(metric, value)


def render_download_section(df: pd.DataFrame):
    """
    Render download section at the end of the page.
    
    Args:
        df: DataFrame
    """
    st.markdown("---")
    st.subheader("📥 Download Data")
    
    # Export format selection
    export_format = st.radio(
        "Select Export Format:",
        ["CSV", "Excel (XLS)", "Parquet"],
        help="Choose the format for downloading the filtered data",
        horizontal=True
    )
    
    # Download button
    if st.button("📥 Download Raw Data for Selected Countries", type="primary"):
        # Convert data based on selected format
        if export_format == "CSV":
            csv_data = df.to_csv(index=False)
            st.download_button(
                label="Download CSV",
                data=csv_data,
                file_name=f"afrobarometer_data_{len(df)}_rows.csv",
                mime="text/csv"
            )
        elif export_format == "Excel (XLS)":
            # Create Excel file in memory
            import io
            output = io.BytesIO()
            with pd.ExcelWriter(output, engine='openpyxl') as writer:
                df.to_excel(writer, index=False, sheet_name='Afrobarometer Data')
            excel_data = output.getvalue()
            st.download_button(
                label="Download Excel",
                data=excel_data,
                file_name=f"afrobarometer_data_{len(df)}_rows.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )
        elif export_format == "Parquet":
            # Create Parquet file in memory
            import io
            output = io.BytesIO()
            df.to_parquet(output, index=False, compression='gzip')
            parquet_data = output.getvalue()
            st.download_button(
                label="Download Parquet",
                data=parquet_data,
                file_name=f"afrobarometer_data_{len(df)}_rows.parquet",
                mime="application/octet-stream"
            )
    
    # Show data info
    st.info(f"📊 **Data Summary**: {len(df):,} rows × {len(df.columns)} columns available for download")
