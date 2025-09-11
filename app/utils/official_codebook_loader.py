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
        # Get basic variable information from the structured columns
        var_name = str(row['variable']).strip() if pd.notna(row['variable']) else f"VAR_{index}"
        var_label = str(row['variable_label']).strip() if pd.notna(row['variable_label']) else var_name
        question_text = str(row['question']).strip() if pd.notna(row['question']) else ""
        
        # Store variable label
        var_labels[var_name] = var_label
        
        # Store question text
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
        
        # Parse value labels from the JSON column
        current_value_labels = {}
        
        # Try to parse the value_labels_json column
        if pd.notna(row['value_labels_json']) and str(row['value_labels_json']).strip() != '{}':
            try:
                # Parse the JSON string
                value_labels_json = json.loads(str(row['value_labels_json']))
                
                # Convert string keys to integers where possible
                for key, value in value_labels_json.items():
                    try:
                        # Try to convert key to integer
                        int_key = int(key)
                        current_value_labels[int_key] = str(value).strip()
                    except ValueError:
                        # Keep as string if not convertible
                        current_value_labels[key] = str(value).strip()
                        
            except json.JSONDecodeError as e:
                print(f"JSON decode error for {var_name}: {e}")
                # Fallback to raw parsing
                if pd.notna(row['value_labels_raw']):
                    raw_labels = str(row['value_labels_raw']).strip()
                    if raw_labels and raw_labels != 'String variable':
                        # Parse "code=label" format
                        for item in raw_labels.split(','):
                            item = item.strip()
                            if '=' in item:
                                parts = item.split('=', 1)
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
