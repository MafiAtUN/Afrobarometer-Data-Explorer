"""
Simplified data loading utilities for preprocessed Afrobarometer dataset.
This module loads the preprocessed dataset created by preprocess_data.py.
"""

import pandas as pd
import json
from pathlib import Path
from typing import Tuple, Dict, Any, Optional, List
import streamlit as st


@st.cache_data(ttl=3600)  # Cache for 1 hour
def load_preprocessed_data() -> Tuple[Optional[pd.DataFrame], Optional[Dict[str, Any]]]:
    """
    Load the preprocessed Afrobarometer dataset.
    
    Returns:
        Tuple of (dataframe, metadata_dict) or (None, None) if error
    """
    try:
        # Paths to preprocessed files
        data_file = Path("data/processed/afrobarometer_processed_data_gzip.parquet")
        metadata_file = Path("data/processed/afrobarometer_processed_data_metadata.json")
        
        # Check if files exist
        if not data_file.exists():
            st.error(f"Preprocessed data file not found: {data_file}")
            st.info("💡 **To create the preprocessed dataset, run:**")
            st.code("python preprocess_data.py", language="bash")
            return None, None
        
        if not metadata_file.exists():
            st.error(f"Metadata file not found: {metadata_file}")
            return None, None
        
        # Load the data
        print(f"Loading preprocessed data from: {data_file}")
        df = pd.read_parquet(data_file, engine='pyarrow')
        
        # Load metadata
        with open(metadata_file, 'r', encoding='utf-8') as f:
            metadata = json.load(f)
        
        print(f"✅ Data loaded successfully!")
        print(f"   Shape: {df.shape}")
        print(f"   Columns: {len(df.columns)}")
        print(f"   Variable labels: {len(metadata.get('var_labels', {}))}")
        print(f"   Value label sets: {len(metadata.get('value_labels', {}))}")
        
        return df, metadata
        
    except Exception as e:
        st.error(f"Error loading preprocessed data: {e}")
        import traceback
        traceback.print_exc()
        return None, None


def get_country_list(df: pd.DataFrame) -> list:
    """
    Get list of unique countries from the dataset.
    
    Args:
        df: The preprocessed DataFrame
        
    Returns:
        List of unique country names
    """
    if 'Country (COUNTRY)' in df.columns:
        countries = df['Country (COUNTRY)'].dropna().unique().tolist()
        return sorted(countries)
    elif 'Country_Name' in df.columns:
        countries = df['Country_Name'].dropna().unique().tolist()
        return sorted(countries)
    else:
        return []


def get_variable_info(df: pd.DataFrame, metadata: Dict[str, Any]) -> Dict[str, Any]:
    """
    Get information about variables in the dataset.
    
    Args:
        df: The preprocessed DataFrame
        metadata: Metadata dictionary
        
    Returns:
        Dictionary with variable information
    """
    var_labels = metadata.get('var_labels', {})
    value_labels = metadata.get('value_labels', {})
    
    # Create variable info dictionary
    variable_info = {}
    
    for col in df.columns:
        # Extract variable name from column name (remove label part)
        if ' (' in col and col.endswith(')'):
            var_name = col.split(' (')[0]
            var_name = col.split(' (')[1].rstrip(')')
        else:
            var_name = col
        
        variable_info[col] = {
            'variable_name': var_name,
            'variable_label': var_labels.get(var_name, col),
            'value_labels': value_labels.get(var_name, {}),
            'data_type': str(df[col].dtype),
            'unique_values': df[col].nunique(),
            'missing_values': df[col].isna().sum()
        }
    
    return variable_info


def filter_data_by_country(df: pd.DataFrame, countries: list) -> pd.DataFrame:
    """
    Filter data by selected countries.
    
    Args:
        df: The preprocessed DataFrame
        countries: List of country names to filter by
        
    Returns:
        Filtered DataFrame
    """
    if not countries:
        return df
    
    if 'Country (COUNTRY)' in df.columns:
        return df[df['Country (COUNTRY)'].isin(countries)]
    elif 'Country_Name' in df.columns:
        return df[df['Country_Name'].isin(countries)]
    else:
        return df


def get_sample_data(df: pd.DataFrame, n_rows: int = 5) -> pd.DataFrame:
    """
    Get a sample of the data for preview.
    
    Args:
        df: The preprocessed DataFrame
        n_rows: Number of rows to return
        
    Returns:
        Sample DataFrame
    """
    return df.head(n_rows)


def get_data_summary(df: pd.DataFrame) -> Dict[str, Any]:
    """
    Get summary statistics of the dataset.
    
    Args:
        df: The preprocessed DataFrame
        
    Returns:
        Dictionary with summary statistics
    """
    return {
        'total_rows': len(df),
        'total_columns': len(df.columns),
        'memory_usage': df.memory_usage(deep=True).sum(),
        'missing_values': df.isna().sum().sum(),
        'duplicate_rows': df.duplicated().sum()
    }


def get_country_groupings(df: pd.DataFrame) -> list:
    """
    Get list of unique country groupings from the dataset.
    
    Args:
        df: The preprocessed DataFrame
        
    Returns:
        List of unique country groupings
    """
    if 'Country_Grouping' in df.columns:
        # Split semicolon-separated groupings and get unique values
        all_groupings = []
        for grouping_str in df['Country_Grouping'].dropna():
            if grouping_str and grouping_str != 'nan':
                groupings = [g.strip() for g in str(grouping_str).split(';') if g.strip()]
                all_groupings.extend(groupings)
        
        # Filter to only African-related groupings
        african_groupings = []
        for grouping in set(all_groupings):
            # Keep groupings that are Africa-related
            if any(keyword in grouping.lower() for keyword in [
                'africa', 'sub-saharan', 'northern africa', 'eastern africa', 
                'western africa', 'central africa', 'southern africa', 'middle africa',
                'arab states', 'least developed', 'ldc', 'hipc', 'oil exporting',
                'transit countries', 'fragile', 'conflict', 'land locked', 'lldc'
            ]):
                african_groupings.append(grouping)
        
        return sorted(african_groupings)
    else:
        return []


def get_countries_in_groupings(df: pd.DataFrame, groupings: list) -> list:
    """
    Get countries that belong to the specified groupings.
    
    Args:
        df: DataFrame
        groupings: List of country groupings
        
    Returns:
        List of country names
    """
    if 'Country_Grouping' not in df.columns or 'Country (COUNTRY)' not in df.columns:
        return []
    
    # Filter data by selected groupings (handle semicolon-separated values)
    mask = df['Country_Grouping'].apply(
        lambda x: any(g in str(x).split(';') for g in groupings) if pd.notna(x) and str(x) != 'nan' else False
    )
    filtered_df = df[mask]
    
    # Get unique countries from filtered data
    countries = filtered_df['Country (COUNTRY)'].dropna().unique().tolist()
    
    return sorted(countries)


def filter_data_by_groupings_and_countries(df: pd.DataFrame, groupings: list = None, countries: list = None) -> pd.DataFrame:
    """
    Filter data by country groupings and/or countries.
    
    Args:
        df: The preprocessed DataFrame
        groupings: List of country groupings to filter by
        countries: List of country names to filter by
        
    Returns:
        Filtered DataFrame
    """
    filtered_df = df.copy()
    
    # Filter by groupings first (handle semicolon-separated values)
    if groupings:
        if 'Country_Grouping' in df.columns:
            mask = filtered_df['Country_Grouping'].apply(
                lambda x: any(g in str(x).split(';') for g in groupings) if pd.notna(x) and str(x) != 'nan' else False
            )
            filtered_df = filtered_df[mask]
    
    # Then filter by specific countries
    if countries:
        if 'Country (COUNTRY)' in df.columns:
            filtered_df = filtered_df[filtered_df['Country (COUNTRY)'].isin(countries)]
    
    return filtered_df
