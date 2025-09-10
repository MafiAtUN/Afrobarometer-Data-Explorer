"""
Data preview page component for the Afrobarometer Streamlit app.
Shows data with enhanced labeling and codebook information.
"""

import streamlit as st
import pandas as pd
import numpy as np
from app.utils.data_loader import (
    get_variable_info, 
    get_variable_types,
    transform_data_with_labels,
    get_labeled_dataframe,
    create_data_preview_with_labels,
    get_variable_summary_with_labels
)
from app.utils.codebook_handler import (
    get_comprehensive_variable_info,
    create_variable_categories,
    get_variable_suggestions
)


def render_data_preview_page(df: pd.DataFrame, metadata: dict):
    """
    Render the data preview page with enhanced labeling.
    
    Args:
        df: DataFrame
        metadata: Metadata dictionary
    """
    st.header("📊 Data Preview with Enhanced Labels")
    
    # Tabs for different preview options
    tab1, tab2, tab3, tab4 = st.tabs([
        "🔍 Raw Data Preview", 
        "🏷️ Labeled Data Preview", 
        "📋 Variable Explorer", 
        "📚 Codebook Browser"
    ])
    
    with tab1:
        render_raw_data_preview(df, metadata)
    
    with tab2:
        render_labeled_data_preview(df, metadata)
    
    with tab3:
        render_variable_explorer(df, metadata)
    
    with tab4:
        render_codebook_browser(metadata)


def render_raw_data_preview(df: pd.DataFrame, metadata: dict):
    """Render data preview with labeled information."""
    st.subheader("📊 Data Overview (with Labels)")
    
    # Show that data is already labeled
    codebook_source = metadata.get('codebook_source', 'Unknown')
    st.info(f"**Data Source:** {codebook_source} - All categorical variables are displayed with readable labels")
    
    # Basic dataset information
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Rows", f"{len(df):,}")
    with col2:
        st.metric("Total Columns", f"{len(df.columns):,}")
    with col3:
        st.metric("Memory Usage", f"{df.memory_usage(deep=True).sum() / 1024**2:.1f} MB")
    with col4:
        missing_pct = (df.isnull().sum().sum() / (len(df) * len(df.columns))) * 100
        st.metric("Missing Data", f"{missing_pct:.1f}%")
    
    # Data types summary
    st.subheader("Data Types Summary")
    dtype_counts = df.dtypes.value_counts()
    st.dataframe(dtype_counts.to_frame('Count'), use_container_width=True)
    
    # First few rows with labels
    st.subheader("First 10 Rows (with Labels)")
    st.dataframe(df.head(10), use_container_width=True)
    
    # Show examples of labeled data
    st.subheader("📋 Label Examples")
    
    # Find some categorical variables to show examples
    categorical_vars = df.select_dtypes(include=['object']).columns.tolist()
    if categorical_vars:
        example_vars = categorical_vars[:3]  # Show first 3 categorical variables
        
        for var_name in example_vars:
            # var_name is now the labeled column name (e.g., "Country (COUNTRY)")
            value_counts = df[var_name].value_counts().head(5)
            
            with st.expander(f"{var_name} - Sample Values"):
                st.write("**Top 5 values:**")
                for value, count in value_counts.items():
                    percentage = (count / len(df)) * 100
                    st.write(f"• **{value}**: {count:,} responses ({percentage:.1f}%)")
    
    # Missing data summary
    st.subheader("Missing Data by Variable (Top 20)")
    missing_data = df.isnull().sum().sort_values(ascending=False).head(20)
    missing_df = pd.DataFrame({
        'Variable': missing_data.index,
        'Missing Count': missing_data.values,
        'Missing Percentage': (missing_data.values / len(df)) * 100
    })
    st.dataframe(missing_df, use_container_width=True)


def render_labeled_data_preview(df: pd.DataFrame, metadata: dict):
    """Render data preview with readable labels."""
    st.subheader("📋 Data with Readable Labels")
    
    st.info("**Note:** The data is already loaded with readable labels from the official codebook. This section shows additional transformation options.")
    
    # Options for data transformation
    col1, col2 = st.columns(2)
    
    with col1:
        show_original = st.checkbox("Show original codes alongside labels", value=False)
    
    with col2:
        max_rows = st.slider("Number of rows to display", 5, 50, 10)
    
    # Transform data with labels
    if show_original:
        # Load original data to show comparison
        from app.utils.data_loader import load_afrobarometer_data
        original_df, _ = load_afrobarometer_data()
        df_transformed = transform_data_with_labels(original_df, metadata, include_original=True)
    else:
        df_transformed = df  # Data is already labeled
    
    # Show transformed data
    st.subheader("Data Preview")
    st.dataframe(df_transformed.head(max_rows), use_container_width=True)
    
    # Show which variables have labels
    st.subheader("Variables with Value Labels")
    value_labels = metadata.get('value_labels', {})
    labeled_vars = [var for var, labels in value_labels.items() if labels and var in df.columns]
    
    if labeled_vars:
        st.success(f"Found {len(labeled_vars)} variables with value labels")
        
        # Show sample of labeled variables
        sample_vars = labeled_vars[:5]  # Show first 5
        for var in sample_vars:
            var_label, _ = get_variable_info(var, metadata)
            with st.expander(f"{var_label} ({var})"):
                value_counts = df[var].value_counts().head(10)
                labels = value_labels[var]
                
                # Create a comparison table
                comparison_data = []
                for value, count in value_counts.items():
                    if pd.notna(value):
                        label = labels.get(value, f"Unknown ({value})")
                        comparison_data.append({
                            'Code': value,
                            'Label': label,
                            'Count': count,
                            'Percentage': f"{(count / len(df)) * 100:.1f}%"
                        })
                
                comparison_df = pd.DataFrame(comparison_data)
                st.dataframe(comparison_df, use_container_width=True)
    else:
        st.warning("No variables with value labels found in the dataset")


def render_variable_explorer(df: pd.DataFrame, metadata: dict):
    """Render interactive variable explorer."""
    st.subheader("Interactive Variable Explorer")
    
    # Variable selection
    var_types = get_variable_types(df)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Variable type filter
        var_type_filter = st.selectbox(
            "Filter by variable type:",
            ["All", "Numeric", "Categorical"]
        )
    
    with col2:
        # Variable selection
        if var_type_filter == "Numeric":
            available_vars = var_types['numeric']
        elif var_type_filter == "Categorical":
            available_vars = var_types['categorical']
        else:
            available_vars = var_types['all']
        
        # Create variable options with labels
        var_options = {}
        for var in available_vars[:50]:  # Limit to first 50 for performance
            var_label, _ = get_variable_info(var, metadata)
            var_options[f"{var_label} ({var})"] = var
        
        if var_options:
            selected_var_label = st.selectbox("Select variable:", list(var_options.keys()))
            selected_var = var_options[selected_var_label]
        else:
            selected_var = None
    
    # Variable analysis
    if selected_var:
        render_variable_analysis(df, metadata, selected_var)


def render_variable_analysis(df: pd.DataFrame, metadata: dict, var_name: str):
    """Render detailed analysis for a selected variable."""
    var_label, value_labels = get_variable_info(var_name, metadata)
    var_summary = get_variable_summary_with_labels(df, var_name, metadata)
    
    st.subheader(f"Analysis: {var_label}")
    
    # Variable information
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Data Type", var_summary['data_type'])
    with col2:
        st.metric("Unique Values", var_summary['unique_values'])
    with col3:
        st.metric("Missing Count", var_summary['missing_count'])
    with col4:
        st.metric("Missing %", f"{var_summary['missing_percentage']:.1f}%")
    
    # Value distribution
    st.subheader("Value Distribution")
    
    if value_labels:
        # Show distribution with labels
        value_counts = df[var_name].value_counts()
        labeled_counts = {}
        for value, count in value_counts.items():
            if pd.notna(value):
                label = value_labels.get(value, f"Unknown ({value})")
                labeled_counts[label] = count
            else:
                labeled_counts["Missing"] = count
        
        # Create DataFrame for display
        dist_df = pd.DataFrame([
            {'Label': label, 'Count': count, 'Percentage': f"{(count / len(df)) * 100:.1f}%"}
            for label, count in labeled_counts.items()
        ])
        
        st.dataframe(dist_df, use_container_width=True)
        
        # Show original codes vs labels
        st.subheader("Code to Label Mapping")
        code_label_df = pd.DataFrame([
            {'Code': code, 'Label': label}
            for code, label in value_labels.items()
        ])
        st.dataframe(code_label_df, use_container_width=True)
    else:
        # Show distribution without labels
        value_counts = df[var_name].value_counts().head(20)
        dist_df = pd.DataFrame({
            'Value': value_counts.index,
            'Count': value_counts.values,
            'Percentage': [(count / len(df)) * 100 for count in value_counts.values]
        })
        st.dataframe(dist_df, use_container_width=True)
    
    # Sample values
    st.subheader("Sample Values")
    sample_values = df[var_name].dropna().head(10).tolist()
    if value_labels:
        labeled_samples = [value_labels.get(val, f"Unknown ({val})") for val in sample_values]
        sample_df = pd.DataFrame({
            'Original Code': sample_values,
            'Label': labeled_samples
        })
    else:
        sample_df = pd.DataFrame({'Value': sample_values})
    
    st.dataframe(sample_df, use_container_width=True)


def render_codebook_browser(metadata: dict):
    """Render interactive codebook browser."""
    st.subheader("Interactive Codebook Browser")
    
    # Variable categories
    categories = create_variable_categories(metadata)
    
    # Category selection
    category_options = {f"{cat.replace('_', ' ').title()}": cat for cat in categories.keys()}
    selected_category_label = st.selectbox("Select variable category:", list(category_options.keys()))
    selected_category = category_options[selected_category_label]
    
    # Show variables in selected category
    category_vars = categories[selected_category]
    
    if category_vars:
        st.subheader(f"Variables in {selected_category_label} Category")
        
        # Create variable cards
        for var_name in category_vars[:20]:  # Limit to first 20
            var_info = get_comprehensive_variable_info(var_name, metadata)
            
            with st.expander(f"{var_info['label']} ({var_name})"):
                col1, col2 = st.columns(2)
                
                with col1:
                    st.write(f"**Variable Name:** {var_info['name']}")
                    st.write(f"**Variable Label:** {var_info['label']}")
                    st.write(f"**Has Value Labels:** {'Yes' if var_info['has_value_labels'] else 'No'}")
                    if var_info['has_value_labels']:
                        st.write(f"**Number of Labels:** {var_info['label_count']}")
                
                with col2:
                    if var_info['has_value_labels']:
                        st.write("**Value Labels:**")
                        for code, label in list(var_info['value_labels'].items())[:10]:  # Show first 10
                            st.write(f"- {code}: {label}")
                        if len(var_info['value_labels']) > 10:
                            st.write(f"... and {len(var_info['value_labels']) - 10} more")
    else:
        st.info(f"No variables found in the {selected_category_label} category")
    
    # Show all variables with labels
    st.subheader("All Variables with Value Labels")
    value_labels = metadata.get('value_labels', {})
    labeled_vars = [(var, labels) for var, labels in value_labels.items() if labels]
    
    if labeled_vars:
        # Create summary table
        summary_data = []
        for var_name, labels in labeled_vars:
            var_label = metadata.get('var_labels', {}).get(var_name, var_name)
            summary_data.append({
                'Variable': var_name,
                'Label': var_label,
                'Label Count': len(labels),
                'Sample Labels': ', '.join([f"{k}: {v}" for k, v in list(labels.items())[:3]])
            })
        
        summary_df = pd.DataFrame(summary_data)
        st.dataframe(summary_df, use_container_width=True)
    else:
        st.warning("No variables with value labels found")
