"""
Data loading utilities for Afrobarometer dataset.
Handles loading SPSS files and processing metadata.
"""

import pandas as pd
import pyreadstat
from pathlib import Path
from typing import Tuple, Dict, Any, Optional
import streamlit as st
from app.utils.codebook_handler import enhance_metadata_with_codebook


@st.cache_data
def load_afrobarometer_data(data_path: str = "data/raw_data/R9.Merge_39ctry.20Nov23.final_.release_Updated.4Jun25-3.sav") -> Tuple[Optional[pd.DataFrame], Optional[Dict[str, Any]]]:
    """
    Load Afrobarometer data from SPSS file with caching and automatic labeling.
    
    Args:
        data_path: Path to the .sav file
        
    Returns:
        Tuple of (dataframe, metadata_dict) or (None, None) if error
    """
    try:
        if not Path(data_path).exists():
            st.error(f"Data file not found: {data_path}")
            return None, None
        
        # Load data with metadata
        df, meta = pyreadstat.read_sav(data_path)
        
        # Process metadata for easier access
        # Handle different metadata formats from pyreadstat
        var_labels = {}
        value_labels = {}
        
        # Get variable labels
        if hasattr(meta, 'column_labels') and meta.column_labels:
            if isinstance(meta.column_labels, dict):
                var_labels = meta.column_labels
            elif isinstance(meta.column_labels, list):
                # If it's a list, create a mapping from column names to labels
                column_names = df.columns.tolist()
                var_labels = {col: label for col, label in zip(column_names, meta.column_labels) if label}
        
        # Get value labels
        if hasattr(meta, 'value_labels') and meta.value_labels:
            if isinstance(meta.value_labels, dict):
                value_labels = meta.value_labels
            elif isinstance(meta.value_labels, list):
                # If it's a list, create a mapping from column names to value labels
                column_names = df.columns.tolist()
                value_labels = {col: labels for col, labels in zip(column_names, meta.value_labels) if labels}
        
        metadata = {
            'var_labels': var_labels,
            'value_labels': value_labels,
            'original_meta': meta
        }
        
        # Enhance with codebook information
        enhanced_metadata = enhance_metadata_with_codebook(metadata)
        
        # Create labeled version of the data with labeled column names
        df_labeled = get_dataframe_with_labeled_columns(df, enhanced_metadata)
        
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


def transform_data_with_labels(df: pd.DataFrame, metadata: Dict[str, Any], 
                              include_original: bool = True) -> pd.DataFrame:
    """
    Transform data by replacing numeric codes with readable labels.
    
    Args:
        df: Original DataFrame
        metadata: Metadata dictionary with value labels
        include_original: Whether to keep original columns alongside labeled ones
        
    Returns:
        DataFrame with transformed labels
    """
    df_transformed = df.copy()
    value_labels = metadata.get('value_labels', {})
    
    # Create labeled versions of categorical variables
    for var_name, labels in value_labels.items():
        if var_name in df.columns and labels:
            # Create labeled column
            labeled_col_name = f"{var_name}_labeled"
            df_transformed[labeled_col_name] = df[var_name].map(labels)
            
            # If not including original, replace the original column
            if not include_original:
                df_transformed[var_name] = df_transformed[labeled_col_name]
                df_transformed.drop(columns=[labeled_col_name], inplace=True)
    
    return df_transformed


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


def get_dataframe_with_clean_labeled_columns(df: pd.DataFrame, metadata: Dict[str, Any]) -> pd.DataFrame:
    """
    Get a DataFrame with labeled values and clean column names (no codes).
    
    Args:
        df: Original DataFrame
        metadata: Metadata dictionary
        
    Returns:
        DataFrame with labeled values and clean column names
    """
    # First apply value labels
    df_labeled = get_labeled_dataframe(df, metadata)
    
    # Then rename columns with readable labels (clean version)
    var_labels = metadata.get('var_labels', {})
    
    # Create column mapping
    column_mapping = {}
    for col in df_labeled.columns:
        if col in var_labels:
            # Use only the label as the column name
            column_mapping[col] = var_labels[col]
        else:
            # Keep original name if no label available
            column_mapping[col] = col
    
    # Rename columns
    df_labeled = df_labeled.rename(columns=column_mapping)
    
    return df_labeled


def create_data_preview_with_labels(df: pd.DataFrame, metadata: Dict[str, Any], 
                                   max_rows: int = 10) -> pd.DataFrame:
    """
    Create a data preview showing both original codes and labels.
    
    Args:
        df: Original DataFrame
        metadata: Metadata dictionary
        max_rows: Maximum number of rows to show
        
    Returns:
        DataFrame with preview data
    """
    # Get first few rows
    preview_df = df.head(max_rows).copy()
    
    # Add labeled columns for variables with value labels
    value_labels = metadata.get('value_labels', {})
    var_labels = metadata.get('var_labels', {})
    
    # Create a new DataFrame with both original and labeled data
    preview_data = []
    
    for idx, row in preview_df.iterrows():
        row_data = {}
        for col in df.columns:
            # Add original value
            row_data[f"{col} (Code)"] = row[col]
            
            # Add variable label as column header
            var_label = var_labels.get(col, col)
            row_data[f"{col} (Label)"] = var_label
            
            # Add labeled value if available
            if col in value_labels and pd.notna(row[col]):
                labeled_value = value_labels[col].get(row[col], row[col])
                row_data[f"{col} (Value)"] = labeled_value
            else:
                row_data[f"{col} (Value)"] = row[col]
        
        preview_data.append(row_data)
    
    return pd.DataFrame(preview_data)


def get_variable_summary_with_labels(df: pd.DataFrame, var_name: str, 
                                   metadata: Dict[str, Any]) -> Dict[str, Any]:
    """
    Get comprehensive summary of a variable including labels.
    
    Args:
        df: DataFrame
        var_name: Variable name
        metadata: Metadata dictionary
        
    Returns:
        Dictionary with variable summary
    """
    var_label, value_labels = get_variable_info(var_name, metadata)
    
    summary = {
        'variable_name': var_name,
        'variable_label': var_label,
        'data_type': str(df[var_name].dtype),
        'missing_count': df[var_name].isnull().sum(),
        'missing_percentage': (df[var_name].isnull().sum() / len(df)) * 100,
        'unique_values': df[var_name].nunique(),
        'value_labels': value_labels
    }
    
    if value_labels:
        # Get value counts with labels
        value_counts = df[var_name].value_counts()
        labeled_counts = {}
        for value, count in value_counts.items():
            if pd.notna(value):
                label = value_labels.get(value, f"Unknown ({value})")
                labeled_counts[label] = count
            else:
                labeled_counts["Missing"] = count
        
        summary['value_distribution'] = labeled_counts
        summary['most_common'] = max(labeled_counts.items(), key=lambda x: x[1]) if labeled_counts else None
    else:
        # For variables without value labels
        value_counts = df[var_name].value_counts()
        summary['value_distribution'] = value_counts.to_dict()
        summary['most_common'] = value_counts.index[0] if len(value_counts) > 0 else None
    
    return summary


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


def get_labeled_column_name(original_var_name: str, metadata: Dict[str, Any]) -> str:
    """
    Get the labeled column name from the original variable name.
    
    Args:
        original_var_name: Original variable name (e.g., "COUNTRY")
        metadata: Metadata dictionary
        
    Returns:
        Labeled column name (e.g., "Country (COUNTRY)")
    """
    var_labels = metadata.get('var_labels', {})
    if original_var_name in var_labels:
        return f"{var_labels[original_var_name]} ({original_var_name})"
    else:
        return original_var_name
