"""
Data loading utilities for Afrobarometer dataset.
Handles loading SPSS files and processing metadata.
"""

import pandas as pd
import pyreadstat
from pathlib import Path
from typing import Tuple, Dict, Any, Optional
import streamlit as st


@st.cache_data
def load_afrobarometer_data(data_path: str = "data/raw_data/R9.Merge_39ctry.20Nov23.final_.release_Updated.4Jun25-3.sav") -> Tuple[Optional[pd.DataFrame], Optional[Dict[str, Any]]]:
    """
    Load Afrobarometer data from SPSS file with caching.
    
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
        metadata = {
            'var_labels': meta.column_labels if hasattr(meta, 'column_labels') and meta.column_labels else {},
            'value_labels': meta.value_labels if hasattr(meta, 'value_labels') and meta.value_labels else {},
            'original_meta': meta
        }
        
        return df, metadata
    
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
