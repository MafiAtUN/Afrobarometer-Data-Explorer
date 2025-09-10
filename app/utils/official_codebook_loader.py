"""
Official Afrobarometer Round 9 Codebook Loader.
This module loads the official code list from the Excel file and creates comprehensive metadata.
"""

import pandas as pd
import json
import re
from typing import Dict, Any, List, Tuple
from pathlib import Path


def load_official_codebook(codebook_path: str = "data/reference/afrobarometer_round9_codelist.xlsx") -> Dict[str, Any]:
    """
    Load the official Afrobarometer Round 9 codebook from Excel file.
    
    Args:
        codebook_path: Path to the Excel codebook file
        
    Returns:
        Dictionary with comprehensive codebook information
    """
    try:
        # Read the Excel file
        df = pd.read_excel(codebook_path, sheet_name='Code List')
        
        # Extract variable labels
        var_labels = {}
        for _, row in df.iterrows():
            var_name = row['variable']
            var_label = row['variable_label']
            if pd.notna(var_name) and pd.notna(var_label):
                var_labels[var_name] = var_label
        
        # Extract value labels
        value_labels = {}
        for _, row in df.iterrows():
            var_name = row['variable']
            value_labels_raw = row['value_labels_raw']
            
            if pd.notna(var_name) and pd.notna(value_labels_raw):
                # Parse the value labels
                parsed_labels = parse_value_labels(value_labels_raw)
                if parsed_labels:
                    value_labels[var_name] = parsed_labels
        
        return {
            'var_labels': var_labels,
            'value_labels': value_labels,
            'source': 'Official Afrobarometer Round 9 Code List',
            'total_variables': len(var_labels),
            'variables_with_value_labels': len(value_labels),
            'raw_data': df
        }
        
    except Exception as e:
        print(f"Error loading official codebook: {e}")
        return {}


def parse_value_labels(value_labels_raw: str) -> Dict[int, str]:
    """
    Parse value labels from the raw string format.
    
    Args:
        value_labels_raw: Raw value labels string (e.g., "1=Very bad, 2=Fairly bad, 3=Neither good nor bad")
        
    Returns:
        Dictionary mapping values to labels
    """
    if not value_labels_raw or pd.isna(value_labels_raw):
        return {}
    
    labels = {}
    
    # Handle different formats
    if "=" in value_labels_raw:
        # Format: "1=Very bad, 2=Fairly bad, 3=Neither good nor bad"
        pairs = value_labels_raw.split(',')
        for pair in pairs:
            pair = pair.strip()
            if '=' in pair:
                try:
                    value_str, label = pair.split('=', 1)
                    value = int(value_str.strip())
                    label = label.strip()
                    labels[value] = label
                except (ValueError, IndexError):
                    continue
    else:
        # Handle other formats if needed
        pass
    
    return labels


def create_enhanced_official_codebook(codebook_path: str = "data/reference/afrobarometer_round9_codelist.xlsx") -> Dict[str, Any]:
    """
    Create enhanced codebook with additional categorization and metadata.
    
    Args:
        codebook_path: Path to the Excel codebook file
        
    Returns:
        Enhanced codebook dictionary
    """
    # Load basic codebook
    codebook = load_official_codebook(codebook_path)
    
    if not codebook:
        return {}
    
    # Add categorization
    categories = categorize_variables(codebook['var_labels'])
    codebook['categories'] = categories
    
    # Add variable types
    variable_types = determine_variable_types(codebook['var_labels'], codebook['value_labels'])
    codebook['variable_types'] = variable_types
    
    # Add question text mapping
    question_texts = extract_question_texts(codebook['raw_data'])
    codebook['question_texts'] = question_texts
    
    return codebook


def categorize_variables(var_labels: Dict[str, str]) -> Dict[str, List[str]]:
    """
    Categorize variables by type based on their names and labels.
    
    Args:
        var_labels: Dictionary of variable names to labels
        
    Returns:
        Dictionary with variable categories
    """
    categories = {
        'demographic': [],
        'political_trust': [],
        'democracy_governance': [],
        'economic': [],
        'corruption': [],
        'social_services': [],
        'identity': [],
        'media': [],
        'participation': [],
        'geographic': [],
        'other': []
    }
    
    # Define category keywords
    category_keywords = {
        'demographic': ['age', 'gender', 'education', 'religion', 'ethnic', 'language', 'marital', 'employment'],
        'political_trust': ['trust', 'president', 'parliament', 'courts', 'police', 'army', 'electoral', 'government'],
        'democracy_governance': ['democracy', 'freedom', 'vote', 'political', 'election', 'rights'],
        'economic': ['economic', 'living', 'conditions', 'jobs', 'prices', 'economy', 'income', 'poverty'],
        'corruption': ['corruption', 'bribe', 'dishonest'],
        'social_services': ['health', 'education', 'water', 'electricity', 'roads', 'sanitation', 'medical'],
        'identity': ['identity', 'national', 'ethnic', 'religious', 'regional', 'belong'],
        'media': ['news', 'radio', 'tv', 'newspaper', 'internet', 'social media', 'information'],
        'participation': ['vote', 'meeting', 'contact', 'organization', 'raise issue', 'attend', 'join'],
        'geographic': ['country', 'region', 'urban', 'rural', 'province', 'district']
    }
    
    for var_name, var_label in var_labels.items():
        var_label_lower = var_label.lower()
        var_name_lower = var_name.lower()
        
        categorized = False
        for category, keywords in category_keywords.items():
            if any(keyword in var_label_lower or keyword in var_name_lower for keyword in keywords):
                categories[category].append(var_name)
                categorized = True
                break
        
        if not categorized:
            categories['other'].append(var_name)
    
    return categories


def determine_variable_types(var_labels: Dict[str, str], value_labels: Dict[str, Dict[int, str]]) -> Dict[str, str]:
    """
    Determine the type of each variable (numeric, categorical, etc.).
    
    Args:
        var_labels: Dictionary of variable names to labels
        value_labels: Dictionary of variable names to value label dictionaries
        
    Returns:
        Dictionary mapping variable names to types
    """
    variable_types = {}
    
    for var_name in var_labels.keys():
        if var_name in value_labels:
            # Has value labels - likely categorical
            labels = value_labels[var_name]
            if labels:
                # Check if values are numeric
                if all(isinstance(k, (int, float)) for k in labels.keys()):
                    variable_types[var_name] = 'categorical_numeric'
                else:
                    variable_types[var_name] = 'categorical_text'
            else:
                variable_types[var_name] = 'categorical'
        else:
            # No value labels - could be numeric or text
            if var_name.startswith('Q') and var_name[1:].isdigit():
                # Survey questions are typically categorical
                variable_types[var_name] = 'categorical'
            elif var_name in ['AGE', 'RESPNO']:
                variable_types[var_name] = 'numeric'
            else:
                variable_types[var_name] = 'unknown'
    
    return variable_types


def extract_question_texts(df: pd.DataFrame) -> Dict[str, str]:
    """
    Extract question texts for survey variables.
    
    Args:
        df: DataFrame with codebook data
        
    Returns:
        Dictionary mapping variable names to question texts
    """
    question_texts = {}
    
    for _, row in df.iterrows():
        var_name = row['variable']
        question = row['question']
        
        if pd.notna(var_name) and pd.notna(question):
            question_texts[var_name] = question
    
    return question_texts


def get_variable_info_from_official_codebook(var_name: str, codebook: Dict[str, Any]) -> Dict[str, Any]:
    """
    Get comprehensive information about a variable from the official codebook.
    
    Args:
        var_name: Variable name
        codebook: Official codebook dictionary
        
    Returns:
        Dictionary with comprehensive variable information
    """
    info = {
        'name': var_name,
        'label': codebook['var_labels'].get(var_name, var_name),
        'question': codebook['question_texts'].get(var_name, ''),
        'value_labels': codebook['value_labels'].get(var_name, {}),
        'variable_type': codebook['variable_types'].get(var_name, 'unknown'),
        'category': None
    }
    
    # Find category
    for category, variables in codebook['categories'].items():
        if var_name in variables:
            info['category'] = category
            break
    
    return info


def create_codebook_summary(codebook: Dict[str, Any]) -> Dict[str, Any]:
    """
    Create a summary of the codebook.
    
    Args:
        codebook: Official codebook dictionary
        
    Returns:
        Summary dictionary
    """
    summary = {
        'total_variables': codebook.get('total_variables', 0),
        'variables_with_value_labels': codebook.get('variables_with_value_labels', 0),
        'categories': {},
        'variable_types': {},
        'source': codebook.get('source', 'Unknown')
    }
    
    # Count variables by category
    for category, variables in codebook.get('categories', {}).items():
        summary['categories'][category] = len(variables)
    
    # Count variables by type
    for var_name, var_type in codebook.get('variable_types', {}).items():
        if var_type not in summary['variable_types']:
            summary['variable_types'][var_type] = 0
        summary['variable_types'][var_type] += 1
    
    return summary


def export_codebook_to_json(codebook: Dict[str, Any], output_path: str = "data/reference/official_codebook.json"):
    """
    Export the codebook to JSON format.
    
    Args:
        codebook: Official codebook dictionary
        output_path: Path to save the JSON file
    """
    try:
        # Create a serializable version
        export_data = {
            'var_labels': codebook.get('var_labels', {}),
            'value_labels': codebook.get('value_labels', {}),
            'question_texts': codebook.get('question_texts', {}),
            'categories': codebook.get('categories', {}),
            'variable_types': codebook.get('variable_types', {}),
            'source': codebook.get('source', ''),
            'total_variables': codebook.get('total_variables', 0),
            'variables_with_value_labels': codebook.get('variables_with_value_labels', 0)
        }
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(export_data, f, indent=2, ensure_ascii=False)
        
        print(f"Codebook exported to {output_path}")
        
    except Exception as e:
        print(f"Error exporting codebook: {e}")


def load_codebook_from_json(json_path: str = "data/reference/official_codebook.json") -> Dict[str, Any]:
    """
    Load codebook from JSON file.
    
    Args:
        json_path: Path to the JSON file
        
    Returns:
        Codebook dictionary
    """
    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading codebook from JSON: {e}")
        return {}
