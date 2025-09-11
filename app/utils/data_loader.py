"""
Data loading utilities for Afrobarometer dataset.
Handles loading Parquet files and processing metadata.
"""

import pandas as pd
import json
from pathlib import Path
from typing import Tuple, Dict, Any, Optional
import streamlit as st
from app.utils.codebook_handler import enhance_metadata_with_codebook


def clean_dataframe_for_streamlit(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean DataFrame for Streamlit compatibility by fixing data types.
    
    Args:
        df: DataFrame to clean
        
    Returns:
        Cleaned DataFrame compatible with Streamlit
    """
    df_clean = df.copy()
    
    # Convert object columns to string to avoid Arrow serialization issues
    for col in df_clean.columns:
        if df_clean[col].dtype == 'object':
            # Convert to string, handling NaN values properly
            df_clean[col] = df_clean[col].astype(str)
            # Replace 'nan' strings with None for better display
            df_clean[col] = df_clean[col].replace('nan', None)
            df_clean[col] = df_clean[col].replace('None', None)
    
    return df_clean


@st.cache_data(ttl=3600)  # Cache for 1 hour
def load_afrobarometer_data(data_path: str = "data/raw_data/afrobarometer_round9_data.parquet") -> Tuple[Optional[pd.DataFrame], Optional[Dict[str, Any]]]:
    """
    Load Afrobarometer data from Parquet file with caching.
    
    Args:
        data_path: Path to the .parquet file
        
    Returns:
        Tuple of (dataframe, metadata_dict) or (None, None) if error
    """
    try:
        if not Path(data_path).exists():
            st.error(f"Data file not found: {data_path}")
            st.info("💡 **To download and convert the data file:**")
            st.code("python download_data.py\npython convert_to_parquet.py", language="bash")
            st.info("📥 **Or download manually from:**")
            st.markdown("[Afrobarometer Official Data](https://www.afrobarometer.org/data/merged-data/)")
            return None, None
        
        # Load Parquet data with multiple fallback methods
        df = None
        parquet_error = None
        
        # Try different methods to load the Parquet file
        methods = [
            ("pandas with pyarrow", lambda: pd.read_parquet(data_path, engine='pyarrow')),
            ("pandas with auto", lambda: pd.read_parquet(data_path, engine='auto')),
            ("pandas default", lambda: pd.read_parquet(data_path))
        ]
        
        for method_name, method_func in methods:
            try:
                df = method_func()
                print(f"Successfully loaded Parquet file using {method_name}: {data_path}")
                break
            except Exception as e:
                parquet_error = e
                print(f"Failed to load with {method_name}: {e}")
                continue
        
        if df is None:
            st.warning(f"Parquet loading failed with all methods. Last error: {parquet_error}")
            st.info("Falling back to loading from original .sav file...")
            
            # Fallback: Try to load from the original .sav file
            sav_file = data_path.replace('.parquet', '.sav').replace('afrobarometer_round9_data', 'R9.Merge_39ctry.20Nov23.final_.release_Updated.4Jun25-3')
            if Path(sav_file).exists():
                try:
                    import pyreadstat
                    df, meta = pyreadstat.read_sav(sav_file)
                    print(f"Successfully loaded from .sav file: {sav_file}")
                    
                    # Process metadata from .sav file
                    var_labels = {}
                    value_labels = {}
                    
                    if hasattr(meta, 'column_labels') and meta.column_labels:
                        if isinstance(meta.column_labels, dict):
                            var_labels = meta.column_labels
                        elif isinstance(meta.column_labels, list):
                            column_names = df.columns.tolist()
                            var_labels = {col: label for col, label in zip(column_names, meta.column_labels) if label}
                    
                    if hasattr(meta, 'value_labels') and meta.value_labels:
                        if isinstance(meta.value_labels, dict):
                            value_labels = meta.value_labels
                        elif isinstance(meta.value_labels, list):
                            column_names = df.columns.tolist()
                            value_labels = {col: labels for col, labels in zip(column_names, meta.value_labels) if labels}
                    
                    # Create metadata dictionary
                    metadata_dict = {
                        'var_labels': var_labels,
                        'value_labels': value_labels,
                        'file_encoding': getattr(meta, 'file_encoding', 'unknown'),
                        'file_format_version': getattr(meta, 'file_format_version', 'unknown'),
                        'creation_time': getattr(meta, 'creation_time', 'unknown'),
                        'modification_time': getattr(meta, 'modification_time', 'unknown'),
                        'variable_count': len(df.columns),
                        'case_count': len(df)
                    }
                    
                except Exception as sav_error:
                    st.error(f"Error loading from .sav file: {sav_error}")
                    st.info("Please run: python convert_to_parquet.py")
                    return None, None
            else:
                st.error("Original .sav file not found. Please download the data first.")
                return None, None
        
        # Load metadata from JSON file (only if we loaded from Parquet)
        if 'metadata_dict' not in locals():
            metadata_path = data_path.replace('.parquet', '_metadata.json')
            if Path(metadata_path).exists():
                with open(metadata_path, 'r', encoding='utf-8') as f:
                    metadata_dict = json.load(f)
            else:
                # Fallback: create basic metadata
                metadata_dict = {
                    'var_labels': {},
                    'value_labels': {},
                    'file_encoding': 'unknown',
                    'file_format_version': 'parquet',
                    'creation_time': 'unknown',
                    'modification_time': 'unknown',
                    'variable_count': len(df.columns),
                    'case_count': len(df)
                }
        
        # Create metadata dictionary in expected format
        metadata = {
            'var_labels': metadata_dict.get('var_labels', {}),
            'value_labels': metadata_dict.get('value_labels', {}),
            'original_meta': metadata_dict
        }
        
        # Enhance with codebook information
        enhanced_metadata = enhance_metadata_with_codebook(metadata)
        
        # Apply labeled column names
        df_labeled = get_dataframe_with_labeled_columns(df, enhanced_metadata)
        
        # Clean data types for Streamlit compatibility
        df_labeled = clean_dataframe_for_streamlit(df_labeled)
        
        return df_labeled, enhanced_metadata
        
    except Exception as e:
        st.error(f"Error loading data: {str(e)}")
        return None, None


def get_variable_info(var_name: str, metadata: Dict[str, Any]) -> Tuple[str, Dict]:
    """
    Get variable label and value labels for a variable.
    
    Args:
        var_name: Name of the variable
        metadata: Metadata dictionary
        
    Returns:
        Tuple of (variable_label, value_labels_dict)
    """
    var_label = metadata['var_labels'].get(var_name, var_name)
    value_label_dict = metadata['value_labels'].get(var_name, {})
    return var_label, value_label_dict


def find_country_variable(df: pd.DataFrame) -> Optional[str]:
    """
    Find the country variable in the dataset.
    
    Args:
        df: DataFrame to search
        
    Returns:
        Name of country variable or None if not found
    """
    country_keywords = ['country', 'ctry', 'nation']
    for col in df.columns:
        if any(keyword in col.lower() for keyword in country_keywords):
            return col
    return None


def get_country_options(df: pd.DataFrame, country_var: str, metadata: Dict[str, Any]) -> Dict[str, Any]:
    """
    Get country options with labels for dropdown.
    
    Args:
        df: DataFrame
        country_var: Name of country variable
        metadata: Metadata dictionary
        
    Returns:
        Dictionary mapping country labels to country codes
    """
    country_label, country_value_labels = get_variable_info(country_var, metadata)
    
    # Get unique countries with labels
    unique_countries = df[country_var].dropna().unique()
    country_options = {}
    
    for country_code in unique_countries:
        if country_code in country_value_labels:
            country_options[country_value_labels[country_code]] = country_code
        else:
            country_options[f"Country {country_code}"] = country_code
    
    return country_options


def filter_data_by_country(df: pd.DataFrame, country_var: str, country_code: Any) -> pd.DataFrame:
    """
    Filter data by country.
    
    Args:
        df: Original DataFrame
        country_var: Name of country variable
        country_code: Country code to filter by
        
    Returns:
        Filtered DataFrame
    """
    return df[df[country_var] == country_code].copy()


def get_variable_types(df: pd.DataFrame) -> Dict[str, list]:
    """
    Get lists of numeric and categorical variables.
    
    Args:
        df: DataFrame
        
    Returns:
        Dictionary with 'numeric' and 'categorical' keys
    """
    numeric_vars = df.select_dtypes(include=['number']).columns.tolist()
    categorical_vars = df.select_dtypes(include=['object', 'category']).columns.tolist()
    
    return {
        'numeric': numeric_vars,
        'categorical': categorical_vars,
        'all': list(df.columns)
    }


def get_missing_data_summary(df: pd.DataFrame) -> pd.DataFrame:
    """
    Get summary of missing data.
    
    Args:
        df: DataFrame
        
    Returns:
        DataFrame with missing data summary
    """
    missing_data = df.isnull().sum()
    missing_percent = (missing_data / len(df)) * 100
    
    missing_summary = pd.DataFrame({
        'Missing Count': missing_data,
        'Missing Percentage': missing_percent
    })
    
    return missing_summary[missing_summary['Missing Count'] > 0].sort_values('Missing Count', ascending=False)


def get_labeled_dataframe(df: pd.DataFrame, metadata: Dict[str, Any], 
                         selected_vars: list = None) -> pd.DataFrame:
    """
    Get a DataFrame with readable labels for selected variables.
    
    Args:
        df: Original DataFrame
        metadata: Metadata dictionary
        selected_vars: List of variables to transform (if None, transforms all)
        
    Returns:
        DataFrame with labeled data
    """
    if selected_vars is None:
        selected_vars = list(metadata.get('value_labels', {}).keys())
    
    df_labeled = df.copy()
    value_labels = metadata.get('value_labels', {})
    
    for var_name in selected_vars:
        if var_name in df.columns and var_name in value_labels:
            labels = value_labels[var_name]
            df_labeled[var_name] = df[var_name].map(labels)
    
    return df_labeled


def get_dataframe_with_labeled_columns(df: pd.DataFrame, metadata: Dict[str, Any]) -> pd.DataFrame:
    """
    Get a DataFrame with both labeled values AND labeled column names.
    
    Args:
        df: Original DataFrame
        metadata: Metadata dictionary
        
    Returns:
        DataFrame with labeled values and column names
    """
    # First apply value labels
    df_labeled = get_labeled_dataframe(df, metadata)
    
    # Then rename columns with readable labels
    var_labels = metadata.get('var_labels', {})
    
    # Create column mapping
    column_mapping = {}
    for col in df_labeled.columns:
        if col in var_labels:
            # Use the label as the new column name
            new_name = var_labels[col]
            # Add the original code in parentheses for reference
            column_mapping[col] = f"{new_name} ({col})"
        else:
            # Keep original name if no label available
            column_mapping[col] = col
    
    # Rename columns
    df_labeled = df_labeled.rename(columns=column_mapping)
    
    return df_labeled


def get_original_variable_name(labeled_column_name: str, metadata: Dict[str, Any]) -> str:
    """
    Get the original variable name from a labeled column name.
    
    Args:
        labeled_column_name: Column name with label (e.g., "Country (COUNTRY)")
        metadata: Metadata dictionary
        
    Returns:
        Original variable name (e.g., "COUNTRY")
    """
    # Check if it's in the format "Label (CODE)"
    if " (" in labeled_column_name and labeled_column_name.endswith(")"):
        # Extract the code from parentheses
        code = labeled_column_name.split(" (")[-1].rstrip(")")
        return code
    
    # If not in that format, try to find by label
    var_labels = metadata.get('var_labels', {})
    for var_name, var_label in var_labels.items():
        if var_label == labeled_column_name:
            return var_name
    
    # If not found, return as is
    return labeled_column_name
