"""
Main Streamlit application for Afrobarometer Data Explorer.
"""

import streamlit as st
import pandas as pd
from pathlib import Path

# Import our custom modules
from app.utils.data_loader import (
    load_afrobarometer_data, 
    filter_data_by_country, 
    find_country_variable,
    get_variable_info,
    get_variable_types
)
from app.utils.codebook_handler import display_codebook_info
from app.utils.pdf_codebook_extractor import display_codebook_extraction_ui, get_pdf_extraction_instructions
from app.components.sidebar import render_sidebar
from app.pages.overview import render_overview_page
from app.pages.visualizations import render_visualizations_page
from app.pages.data_preview import render_data_preview_page
from app.utils.export import export_to_csv, export_to_excel, export_to_json, generate_summary_report, get_export_filename, export_labeled_data_to_csv
from config.settings import STREAMLIT_CONFIG, DATA_FILE

# Configure page
st.set_page_config(**STREAMLIT_CONFIG)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .sidebar .sidebar-content {
        background-color: #f8f9fa;
    }
    .stSelectbox > div > div {
        background-color: white;
    }
</style>
""", unsafe_allow_html=True)


def check_and_download_data():
    """Check if data is available and provide download option if not."""
    from download_data import check_data_file, AFROBAROMETER_DATA_URL
    
    if check_data_file():
        return True
    
    # Data not found - show download interface
    st.error("📁 Afrobarometer data file not found!")
    
    st.info("""
    **The Afrobarometer Round 9 data file is required to run this application.**
    
    The data file is large (~100MB) and not included in the repository.
    """)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🚀 Automatic Download")
        if st.button("📥 Download Data File", type="primary"):
            with st.spinner("Downloading data file... This may take a few minutes."):
                import subprocess
                import sys
                
                try:
                    # Run the download script
                    result = subprocess.run([sys.executable, "download_data.py"], 
                                          capture_output=True, text=True, input="y\n")
                    
                    if result.returncode == 0:
                        st.success("✅ Data downloaded successfully!")
                        st.rerun()  # Reload the app
                    else:
                        st.error(f"❌ Download failed: {result.stderr}")
                        
                except Exception as e:
                    st.error(f"❌ Download error: {str(e)}")
    
    with col2:
        st.subheader("📋 Manual Download")
        st.markdown(f"""
        **Download manually from:**
        
        [🔗 Official Afrobarometer Data]({AFROBAROMETER_DATA_URL})
        
        **Save to:** `data/raw_data/R9.Merge_39ctry.20Nov23.final_.release_Updated.4Jun25-3.sav`
        """)
    
    st.stop()

def main():
    """Main application function."""
    
    # Header
    st.markdown('<h1 class="main-header">🌍 Afrobarometer Data Explorer</h1>', unsafe_allow_html=True)
    st.markdown("### Interactive Dashboard for Afrobarometer Round 9 (39 Countries)")
    
    # Check if data is available
    check_and_download_data()
    
    # Load data
    with st.spinner("Loading Afrobarometer data..."):
        df, metadata = load_afrobarometer_data(str(DATA_FILE))
    
    if df is None:
        st.error("Failed to load data. Please check the data file path.")
        st.stop()
    
    # Render sidebar and get selections
    selected_country_code, selected_variable, variable_type = render_sidebar(df, metadata)
    
    # Filter data by country if selected
    if selected_country_code is not None:
        # selected_country_code is now the country name (e.g., "Angola")
        # Find the country column in the labeled DataFrame
        country_var = None
        for col in df.columns:
            if "country" in col.lower() and "(" in col:
                country_var = col
                break
        
        if country_var:
            df_filtered = df[df[country_var] == selected_country_code].copy()
            selected_country_label = selected_country_code  # Already a readable name
        else:
            df_filtered = df.copy()
            selected_country_label = "All Countries"
    else:
        df_filtered = df.copy()
        selected_country_label = "All Countries"
    
    # Main content area with tabs
    tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs([
        "📊 Overview", 
        "📈 Visualizations", 
        "🔍 Data Preview", 
        "📋 Data Explorer", 
        "📊 Summary Stats", 
        "📚 Codebook", 
        "💾 Export Data"
    ])
    
    with tab1:
        render_overview_page(df_filtered, metadata)
    
    with tab2:
        render_visualizations_page(df_filtered, metadata, selected_variable)
    
    with tab3:
        render_data_preview_page(df_filtered, metadata)
    
    with tab4:
        render_data_explorer_page(df_filtered, metadata)
    
    with tab5:
        render_summary_stats_page(df_filtered, metadata)
    
    with tab6:
        # Codebook tab with sub-tabs
        codebook_tab1, codebook_tab2 = st.tabs(["📚 Current Codebook", "📄 Extract from PDF"])
        
        with codebook_tab1:
            display_codebook_info(metadata)
        
        with codebook_tab2:
            display_codebook_extraction_ui()
            with st.expander("📖 PDF Extraction Instructions"):
                st.markdown(get_pdf_extraction_instructions())
    
    with tab7:
        render_export_page(df_filtered, metadata, selected_country_label)
    
    # Footer
    st.markdown("---")
    st.markdown("**Afrobarometer Data Explorer** | Built with Streamlit | Data: Round 9 (39 Countries)")


def render_data_explorer_page(df: pd.DataFrame, metadata: dict):
    """Render the data explorer page."""
    st.header("Interactive Data Explorer")
    
    # Variable comparison
    st.subheader("Variable Comparison")
    
    from app.utils.data_loader import get_variable_types, get_variable_info
    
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
        from app.pages.visualizations import render_comparison_plot
        render_comparison_plot(df, metadata, selected_var1, selected_var2)


def render_summary_stats_page(df: pd.DataFrame, metadata: dict):
    """Render the summary statistics page."""
    st.header("📊 Summary Statistics")
    
    # Show that data is labeled
    codebook_source = metadata.get('codebook_source', 'Unknown')
    st.info(f"**Data Source:** {codebook_source} - All statistics shown with readable labels")
    
    # Overall statistics
    st.subheader("Dataset Summary")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**Data Types:**")
        dtype_counts = df.dtypes.value_counts()
        st.dataframe(dtype_counts.to_frame('Count'), use_container_width=True)
    
    with col2:
        st.write("**Missing Values by Variable (Top 10):**")
        from app.utils.data_loader import get_missing_data_summary
        missing_summary = get_missing_data_summary(df)
        st.dataframe(missing_summary.head(10), use_container_width=True)
    
    # Numeric variables summary
    numeric_vars = df.select_dtypes(include=['number']).columns.tolist()
    if len(numeric_vars) > 0:
        st.subheader("Numeric Variables Summary")
        numeric_summary = df[numeric_vars].describe()
        st.dataframe(numeric_summary, use_container_width=True)
    
    # Categorical variables summary (now with labels)
    categorical_vars = df.select_dtypes(include=['object', 'category']).columns.tolist()
    if len(categorical_vars) > 0:
        st.subheader("Categorical Variables Summary (with Labels)")
        cat_summary = []
        for var in categorical_vars[:10]:  # Limit to first 10
            # var is now the labeled column name (e.g., "Country (COUNTRY)")
            unique_count = df[var].nunique()
            most_common = df[var].mode().iloc[0] if len(df[var].mode()) > 0 else "N/A"
            cat_summary.append({
                'Variable': var,  # Already labeled
                'Unique Values': unique_count,
                'Most Common': most_common
            })
        
        cat_df = pd.DataFrame(cat_summary)
        st.dataframe(cat_df, use_container_width=True)
        
        # Show detailed breakdown for a few categorical variables
        st.subheader("📋 Detailed Categorical Breakdown")
        
        # Select a few interesting categorical variables
        interesting_vars = []
        for var in categorical_vars[:5]:
            if df[var].nunique() <= 20:  # Only show variables with reasonable number of categories
                interesting_vars.append(var)
        
        for var in interesting_vars[:3]:  # Show max 3 variables
            value_counts = df[var].value_counts().head(10)
            
            with st.expander(f"{var} - Value Distribution"):
                st.write("**Top 10 values:**")
                for value, count in value_counts.items():
                    percentage = (count / len(df)) * 100
                    st.write(f"• **{value}**: {count:,} responses ({percentage:.1f}%)")


def render_export_page(df: pd.DataFrame, metadata: dict, country_label: str):
    """Render the export data page."""
    st.header("💾 Export Data")
    
    # Show that data is already labeled
    codebook_source = metadata.get('codebook_source', 'Unknown')
    st.info(f"**Data Source:** {codebook_source} - Data is exported with readable labels by default")
    
    st.subheader("Download Filtered Dataset")
    
    # Data format options
    col1, col2 = st.columns(2)
    
    with col1:
        export_format = st.radio("Export Format:", ["CSV", "Excel", "JSON"])
    
    with col2:
        data_type = st.radio("Data Type:", ["Labeled Data (Default)", "Original Data", "Both"])
    
    if st.button("Generate Download Link"):
        if export_format == "CSV":
            if data_type == "Original Data":
                # Load original data for export
                from app.utils.data_loader import load_afrobarometer_data
                original_df, _ = load_afrobarometer_data()
                csv_data = export_to_csv(original_df)
                filename = get_export_filename("afrobarometer_original", "csv", country_label)
            elif data_type == "Labeled Data (Default)":
                csv_data = export_to_csv(df)  # df is already labeled
                filename = get_export_filename("afrobarometer_labeled", "csv", country_label)
            else:  # Both
                # Export labeled data (default)
                csv_data = export_to_csv(df)
                filename = get_export_filename("afrobarometer_labeled", "csv", country_label)
            
            st.download_button(
                label="Download CSV",
                data=csv_data,
                file_name=filename,
                mime="text/csv"
            )
            
            if data_type == "Both":
                # Also export original data
                from app.utils.data_loader import load_afrobarometer_data
                original_df, _ = load_afrobarometer_data()
                original_csv_data = export_to_csv(original_df)
                original_filename = get_export_filename("afrobarometer_original", "csv", country_label)
                st.download_button(
                    label="Download Original CSV",
                    data=original_csv_data,
                    file_name=original_filename,
                    mime="text/csv"
                )
        
        elif export_format == "Excel":
            excel_data = export_to_excel(df, metadata, include_labeled=True)
            filename = get_export_filename("afrobarometer_labeled", "xlsx", country_label)
            st.download_button(
                label="Download Excel",
                data=excel_data,
                file_name=filename,
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )
        
        elif export_format == "JSON":
            if data_type == "Original Data":
                from app.utils.data_loader import load_afrobarometer_data
                original_df, _ = load_afrobarometer_data()
                json_data = export_to_json(original_df)
                filename = get_export_filename("afrobarometer_original", "json", country_label)
            elif data_type == "Labeled Data (Default)":
                json_data = export_to_json(df)  # df is already labeled
                filename = get_export_filename("afrobarometer_labeled", "json", country_label)
            else:  # Both
                json_data = export_to_json(df)
                filename = get_export_filename("afrobarometer_labeled", "json", country_label)
            
            st.download_button(
                label="Download JSON",
                data=json_data,
                file_name=filename,
                mime="application/json"
            )
            
            if data_type == "Both":
                from app.utils.data_loader import load_afrobarometer_data
                original_df, _ = load_afrobarometer_data()
                original_json_data = export_to_json(original_df)
                original_filename = get_export_filename("afrobarometer_original", "json", country_label)
                st.download_button(
                    label="Download Original JSON",
                    data=original_json_data,
                    file_name=original_filename,
                    mime="application/json"
                )
    
    # Export summary report
    st.subheader("Export Summary Report")
    if st.button("Generate Summary Report"):
        report = generate_summary_report(df, metadata, country_label)
        filename = get_export_filename("afrobarometer_summary", "md", country_label)
        st.download_button(
            label="Download Summary Report",
            data=report,
            file_name=filename,
            mime="text/markdown"
        )
    
    # Export codebook
    st.subheader("Export Codebook")
    if st.button("Generate Codebook Export"):
        codebook_data = create_codebook_export(metadata)
        filename = get_export_filename("afrobarometer_codebook", "csv", country_label)
        st.download_button(
            label="Download Codebook",
            data=codebook_data,
            file_name=filename,
            mime="text/csv"
        )


def create_codebook_export(metadata: dict) -> str:
    """Create codebook export in CSV format."""
    import io
    
    codebook_data = []
    
    # Add variable labels
    var_labels = metadata.get('var_labels', {})
    for var_name, var_label in var_labels.items():
        codebook_data.append({
            'Type': 'Variable Label',
            'Variable': var_name,
            'Value': '',
            'Label': var_label
        })
    
    # Add value labels
    value_labels = metadata.get('value_labels', {})
    for var_name, labels in value_labels.items():
        for value, label in labels.items():
            codebook_data.append({
                'Type': 'Value Label',
                'Variable': var_name,
                'Value': value,
                'Label': label
            })
    
    codebook_df = pd.DataFrame(codebook_data)
    return codebook_df.to_csv(index=False)


if __name__ == "__main__":
    main()
