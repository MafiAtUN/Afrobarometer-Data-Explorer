"""
Official Afrobarometer Codebook Loader

This module loads and processes the official Afrobarometer Round 9 code list
from the Excel file to create comprehensive variable and value labels.
"""

import pandas as pd
from typing import Dict, Any, Tuple, List, Optional
from pathlib import Path
import re
import json

# Define the path to the official code list Excel file
OFFICIAL_CODE_LIST_PATH = Path("data/reference/afrobarometer_round9_codelist.xlsx")

def load_official_codebook_excel(file_path: Path) -> Optional[pd.DataFrame]:
    """
    Loads the official Afrobarometer code list from an Excel file.
    
    Args:
        file_path: Path to the Excel file
        
    Returns:
        DataFrame with codebook data or None if error
    """
    if not file_path.exists():
        print(f"Error: Official code list not found at {file_path}")
        return None
    
    try:
        # Try to read the Excel file
        df = pd.read_excel(file_path)
        print(f"Successfully loaded codebook with {len(df)} rows")
        return df
    except Exception as e:
        print(f"Error loading official code list Excel: {e}")
        return None

def parse_official_codebook_data(df_codebook: pd.DataFrame) -> Dict[str, Any]:
    """
    Parses the DataFrame loaded from the official code list to extract
    variable labels, value labels, question texts, and categorize variables.
    
    Args:
        df_codebook: DataFrame from Excel codebook
        
    Returns:
        Dictionary with parsed codebook information
    """
    var_labels = {}
    value_labels = {}
    question_texts = {}
    variable_types = {}
    
    # Initialize categories
    categories = {
        'demographic': [], 'political_trust': [], 'democracy_governance': [],
        'economic': [], 'corruption': [], 'social_services': [],
        'identity': [], 'media': [], 'participation': [],
        'geographic': [], 'other': []
    }
    
    # Define keywords for categorization
    category_keywords = {
        'demographic': ['age', 'gender', 'education', 'religion', 'ethnic', 'household', 'marital', 'livelihood'],
        'political_trust': ['trust', 'president', 'parliament', 'courts', 'police', 'army', 'electoral', 'leaders'],
        'democracy_governance': ['democracy', 'freedom', 'vote', 'political', 'government', 'rights', 'accountability'],
        'economic': ['economic', 'living conditions', 'jobs', 'prices', 'economy', 'income', 'poverty', 'market'],
        'corruption': ['corruption', 'bribe'],
        'social_services': ['health', 'education', 'water', 'electricity', 'roads', 'sanitation', 'services'],
        'identity': ['identity', 'national', 'ethnic', 'religious', 'regional'],
        'media': ['news', 'radio', 'tv', 'newspaper', 'internet', 'social media'],
        'participation': ['vote', 'meeting', 'contact', 'organization', 'raise issue', 'protest'],
        'geographic': ['country', 'region', 'province', 'district', 'urban', 'rural']
    }

    print(f"Processing {len(df_codebook)} codebook entries...")
    
    for index, row in df_codebook.iterrows():
        # Get basic variable information
        var_name = str(row.iloc[0]).strip() if pd.notna(row.iloc[0]) else f"VAR_{index}"
        var_label = str(row.iloc[1]).strip() if pd.notna(row.iloc[1]) else var_name
        
        # Store variable label
        var_labels[var_name] = var_label
        
        # Try to get question text (usually in column 2 or 3)
        question_text = ""
        for col_idx in range(2, min(5, len(row))):
            if pd.notna(row.iloc[col_idx]) and str(row.iloc[col_idx]).strip():
                question_text = str(row.iloc[col_idx]).strip()
                break
        
        if question_text:
            question_texts[var_name] = question_text
        
        # Categorize variables
        categorized = False
        var_lower = var_name.lower()
        label_lower = var_label.lower()
        
        for category, keywords in category_keywords.items():
            if any(k in var_lower or k in label_lower for k in keywords):
                categories[category].append(var_name)
                categorized = True
                break
        
        if not categorized:
            categories['other'].append(var_name)
        
        # Try to parse value labels from remaining columns
        current_value_labels = {}
        
        # Look for value labels in columns 3 onwards
        for col_idx in range(3, len(row)):
            cell_value = row.iloc[col_idx]
            if pd.notna(cell_value):
                cell_str = str(cell_value).strip()
                
                # Try to parse "code=label" or "code: label" patterns
                if '=' in cell_str:
                    parts = cell_str.split('=', 1)
                    try:
                        code = int(parts[0].strip())
                        label = parts[1].strip()
                        current_value_labels[code] = label
                    except ValueError:
                        pass
                elif ':' in cell_str and not cell_str.startswith('String'):
                    parts = cell_str.split(':', 1)
                    try:
                        code = int(parts[0].strip())
                        label = parts[1].strip()
                        current_value_labels[code] = label
                    except ValueError:
                        pass
        
        if current_value_labels:
            value_labels[var_name] = current_value_labels
            variable_types[var_name] = 'categorical_numeric'
        else:
            variable_types[var_name] = 'unknown'
    
    print(f"Parsed {len(var_labels)} variable labels and {len(value_labels)} value label sets")
    
    return {
        'var_labels': var_labels,
        'value_labels': value_labels,
        'question_texts': question_texts,
        'categories': categories,
        'variable_types': variable_types
    }

def create_enhanced_official_codebook() -> Dict[str, Any]:
    """
    Loads and processes the official codebook to create an enhanced metadata structure.
    
    Returns:
        Dictionary with enhanced codebook information
    """
    df_codebook = load_official_codebook_excel(OFFICIAL_CODE_LIST_PATH)
    if df_codebook is not None:
        return parse_official_codebook_data(df_codebook)
    return {}

def get_variable_info_from_codebook(var_name: str, codebook: Dict[str, Any]) -> Tuple[str, Dict]:
    """
    Get variable information from the official codebook.
    
    Args:
        var_name: Variable name
        codebook: Codebook dictionary
        
    Returns:
        Tuple of (variable_label, value_labels)
    """
    var_label = codebook.get('var_labels', {}).get(var_name, var_name)
    value_labels = codebook.get('value_labels', {}).get(var_name, {})
    
    return var_label, value_labels
