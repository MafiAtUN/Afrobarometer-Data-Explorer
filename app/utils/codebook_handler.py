"""
Codebook handler for Afrobarometer data.
This module handles variable labels and value labels from the codebook.
"""

import pandas as pd
from typing import Dict, Any, Optional
import streamlit as st


def create_afrobarometer_codebook() -> Dict[str, Any]:
    """
    Create a comprehensive codebook for Afrobarometer variables.
    This is a manual mapping based on common Afrobarometer variables.
    You can expand this with information from the PDF codebook.
    """
    
    # Common Afrobarometer variable labels
    variable_labels = {
        # Country and demographic variables
        'COUNTRY': 'Country',
        'CTRY': 'Country',
        'URBRUR': 'Urban/Rural',
        'REGION': 'Region',
        'ETHNIC': 'Ethnic Group',
        'RELIG': 'Religion',
        'EDUC': 'Education Level',
        'GENDER': 'Gender',
        'AGE': 'Age',
        'Q1': 'Age',
        'Q2': 'Gender',
        'Q3': 'Education',
        'Q4': 'Occupation',
        'Q5': 'Living Conditions',
        
        # Political variables
        'Q6': 'Trust in President',
        'Q7': 'Trust in Parliament',
        'Q8': 'Trust in Electoral Commission',
        'Q9': 'Trust in Courts',
        'Q10': 'Trust in Police',
        'Q11': 'Trust in Army',
        'Q12': 'Trust in Traditional Leaders',
        'Q13': 'Trust in Religious Leaders',
        'Q14': 'Trust in Opposition Parties',
        'Q15': 'Trust in Local Government',
        'Q16': 'Trust in Tax Department',
        'Q17': 'Trust in Media',
        
        # Democracy and governance
        'Q18': 'Democracy vs Other Systems',
        'Q19': 'Satisfaction with Democracy',
        'Q20': 'Democracy Working Well',
        'Q21': 'Free to Choose Political Party',
        'Q22': 'Free to Vote Without Pressure',
        'Q23': 'Free to Join Any Organization',
        'Q24': 'Free to Say What You Think',
        'Q25': 'Free to Choose Religious Beliefs',
        
        # Economic variables
        'Q26': 'Economic Conditions - Country',
        'Q27': 'Economic Conditions - Personal',
        'Q28': 'Living Conditions - Past Year',
        'Q29': 'Living Conditions - Next Year',
        'Q30': 'Government Performance - Economy',
        'Q31': 'Government Performance - Jobs',
        'Q32': 'Government Performance - Prices',
        'Q33': 'Government Performance - Health',
        'Q34': 'Government Performance - Education',
        
        # Corruption
        'Q35': 'Corruption - President',
        'Q36': 'Corruption - Parliament',
        'Q37': 'Corruption - Government Officials',
        'Q38': 'Corruption - Police',
        'Q39': 'Corruption - Judges',
        'Q40': 'Corruption - Tax Officials',
        'Q41': 'Corruption - Local Government',
        
        # Social issues
        'Q42': 'Government Performance - Crime',
        'Q43': 'Government Performance - Water',
        'Q44': 'Government Performance - Electricity',
        'Q45': 'Government Performance - Roads',
        'Q46': 'Government Performance - Sanitation',
        
        # Identity and belonging
        'Q47': 'National Identity',
        'Q48': 'Ethnic Identity',
        'Q49': 'Religious Identity',
        'Q50': 'Regional Identity',
        
        # Media and information
        'Q51': 'News Source - Radio',
        'Q52': 'News Source - TV',
        'Q53': 'News Source - Newspapers',
        'Q54': 'News Source - Internet',
        'Q55': 'News Source - Social Media',
        
        # Participation
        'Q56': 'Voted in Last Election',
        'Q57': 'Attended Community Meeting',
        'Q58': 'Joined Others to Raise Issue',
        'Q59': 'Contacted Government Official',
        'Q60': 'Contacted Traditional Leader',
    }
    
    # Common value labels for Likert scales
    likert_5_labels = {
        1: 'Strongly Disagree',
        2: 'Disagree',
        3: 'Neither Agree nor Disagree',
        4: 'Agree',
        5: 'Strongly Agree'
    }
    
    likert_4_labels = {
        1: 'Not at all',
        2: 'A little bit',
        3: 'Somewhat',
        4: 'A lot'
    }
    
    trust_labels = {
        0: 'Not at all',
        1: 'Just a little',
        2: 'Somewhat',
        3: 'A lot'
    }
    
    satisfaction_labels = {
        1: 'Very badly',
        2: 'Fairly badly',
        3: 'Fairly well',
        4: 'Very well'
    }
    
    democracy_labels = {
        1: 'Democracy is preferable',
        2: 'Non-democratic government is preferable',
        3: 'Does not matter',
        4: 'Don\'t know'
    }
    
    economic_labels = {
        1: 'Very bad',
        2: 'Fairly bad',
        3: 'Fairly good',
        4: 'Very good'
    }
    
    corruption_labels = {
        0: 'None',
        1: 'Some of them',
        2: 'Most of them',
        3: 'All of them'
    }
    
    # Country labels (common Afrobarometer countries)
    country_labels = {
        1: 'Algeria',
        2: 'Angola',
        3: 'Benin',
        4: 'Botswana',
        5: 'Burkina Faso',
        6: 'Cameroon',
        7: 'Cape Verde',
        8: 'Côte d\'Ivoire',
        9: 'Egypt',
        10: 'Eswatini',
        11: 'Ethiopia',
        12: 'Gabon',
        13: 'Gambia',
        14: 'Ghana',
        15: 'Guinea',
        16: 'Kenya',
        17: 'Lesotho',
        18: 'Liberia',
        19: 'Madagascar',
        20: 'Malawi',
        21: 'Mali',
        22: 'Mauritius',
        23: 'Morocco',
        24: 'Mozambique',
        25: 'Namibia',
        26: 'Niger',
        27: 'Nigeria',
        28: 'São Tomé and Príncipe',
        29: 'Senegal',
        30: 'Sierra Leone',
        31: 'South Africa',
        32: 'Sudan',
        33: 'Tanzania',
        34: 'Togo',
        35: 'Tunisia',
        36: 'Uganda',
        37: 'Zambia',
        38: 'Zimbabwe',
        39: 'Mauritania'
    }
    
    # Gender labels
    gender_labels = {
        1: 'Male',
        2: 'Female'
    }
    
    # Education labels
    education_labels = {
        0: 'No formal schooling',
        1: 'Informal schooling only',
        2: 'Some primary schooling',
        3: 'Primary school completed',
        4: 'Some secondary school/high school',
        5: 'Secondary school/high school completed',
        6: 'Post-secondary qualifications, other than university',
        7: 'Some university',
        8: 'University completed',
        9: 'Post-graduate'
    }
    
    # Urban/Rural labels
    urban_rural_labels = {
        1: 'Urban',
        2: 'Rural'
    }
    
    # Voting labels
    voting_labels = {
        0: 'No',
        1: 'Yes'
    }
    
    # Create value labels dictionary
    value_labels = {}
    
    # Apply labels to appropriate variables
    trust_vars = ['Q6', 'Q7', 'Q8', 'Q9', 'Q10', 'Q11', 'Q12', 'Q13', 'Q14', 'Q15', 'Q16', 'Q17']
    satisfaction_vars = ['Q19', 'Q20', 'Q30', 'Q31', 'Q32', 'Q33', 'Q34', 'Q42', 'Q43', 'Q44', 'Q45', 'Q46']
    democracy_vars = ['Q18']
    economic_vars = ['Q26', 'Q27', 'Q28', 'Q29']
    corruption_vars = ['Q35', 'Q36', 'Q37', 'Q38', 'Q39', 'Q40', 'Q41']
    likert_5_vars = ['Q21', 'Q22', 'Q23', 'Q24', 'Q25']
    likert_4_vars = ['Q47', 'Q48', 'Q49', 'Q50']
    
    for var in trust_vars:
        value_labels[var] = trust_labels
    for var in satisfaction_vars:
        value_labels[var] = satisfaction_labels
    for var in democracy_vars:
        value_labels[var] = democracy_labels
    for var in economic_vars:
        value_labels[var] = economic_labels
    for var in corruption_vars:
        value_labels[var] = corruption_labels
    for var in likert_5_vars:
        value_labels[var] = likert_5_labels
    for var in likert_4_vars:
        value_labels[var] = likert_4_labels
    
    # Add specific variable labels
    value_labels['COUNTRY'] = country_labels
    value_labels['CTRY'] = country_labels
    value_labels['Q2'] = gender_labels
    value_labels['GENDER'] = gender_labels
    value_labels['Q3'] = education_labels
    value_labels['EDUC'] = education_labels
    value_labels['URBRUR'] = urban_rural_labels
    value_labels['Q56'] = voting_labels
    
    return {
        'var_labels': variable_labels,
        'value_labels': value_labels
    }


def enhance_metadata_with_codebook(metadata: Dict[str, Any]) -> Dict[str, Any]:
    """
    Enhance metadata with codebook information.
    
    Args:
        metadata: Original metadata from pyreadstat
        
    Returns:
        Enhanced metadata with codebook information
    """
    # Try to load official codebook first
    try:
        from app.utils.official_codebook_loader import create_enhanced_official_codebook
        official_codebook = create_enhanced_official_codebook()
        
        if official_codebook and official_codebook.get('var_labels'):
            # Use official codebook
            enhanced_var_labels = {**official_codebook['var_labels'], **metadata.get('var_labels', {})}
            enhanced_value_labels = {**official_codebook['value_labels'], **metadata.get('value_labels', {})}
            
            return {
                'var_labels': enhanced_var_labels,
                'value_labels': enhanced_value_labels,
                'original_meta': metadata.get('original_meta', {}),
                'codebook_source': 'Official Afrobarometer Round 9 Code List',
                'categories': official_codebook.get('categories', {}),
                'question_texts': official_codebook.get('question_texts', {}),
                'variable_types': official_codebook.get('variable_types', {})
            }
    except Exception as e:
        print(f"Could not load official codebook: {e}")
    
    # Fallback to manual codebook
    codebook = create_afrobarometer_codebook()
    
    # Merge with existing metadata (codebook takes precedence for missing labels)
    enhanced_var_labels = {**codebook['var_labels'], **metadata.get('var_labels', {})}
    enhanced_value_labels = {**codebook['value_labels'], **metadata.get('value_labels', {})}
    
    return {
        'var_labels': enhanced_var_labels,
        'value_labels': enhanced_value_labels,
        'original_meta': metadata.get('original_meta', {}),
        'codebook_source': 'Manual Afrobarometer Codebook'
    }


def get_comprehensive_variable_info(var_name: str, metadata: Dict[str, Any]) -> Dict[str, Any]:
    """
    Get comprehensive information about a variable including all available labels.
    
    Args:
        var_name: Variable name
        metadata: Enhanced metadata dictionary
        
    Returns:
        Dictionary with comprehensive variable information
    """
    var_label = metadata['var_labels'].get(var_name, var_name)
    value_labels = metadata['value_labels'].get(var_name, {})
    
    return {
        'name': var_name,
        'label': var_label,
        'value_labels': value_labels,
        'has_value_labels': bool(value_labels),
        'label_count': len(value_labels) if value_labels else 0
    }


def create_variable_categories(metadata: Dict[str, Any]) -> Dict[str, list]:
    """
    Categorize variables by type based on their labels and names.
    
    Args:
        metadata: Enhanced metadata dictionary
        
    Returns:
        Dictionary with variable categories
    """
    var_labels = metadata.get('var_labels', {})
    value_labels = metadata.get('value_labels', {})
    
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
        'other': []
    }
    
    # Define category keywords
    category_keywords = {
        'demographic': ['age', 'gender', 'education', 'religion', 'ethnic', 'urban', 'rural', 'country'],
        'political_trust': ['trust', 'president', 'parliament', 'courts', 'police', 'army', 'electoral'],
        'democracy_governance': ['democracy', 'freedom', 'vote', 'political', 'government'],
        'economic': ['economic', 'living', 'conditions', 'jobs', 'prices', 'economy'],
        'corruption': ['corruption', 'bribe'],
        'social_services': ['health', 'education', 'water', 'electricity', 'roads', 'sanitation'],
        'identity': ['identity', 'national', 'ethnic', 'religious', 'regional'],
        'media': ['news', 'radio', 'tv', 'newspaper', 'internet', 'social media'],
        'participation': ['vote', 'meeting', 'contact', 'organization', 'raise issue']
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


def get_variable_suggestions(metadata: Dict[str, Any], category: str = None) -> Dict[str, str]:
    """
    Get variable suggestions for analysis based on category.
    
    Args:
        metadata: Enhanced metadata dictionary
        category: Variable category to filter by
        
    Returns:
        Dictionary mapping variable names to labels
    """
    var_labels = metadata.get('var_labels', {})
    
    if category:
        categories = create_variable_categories(metadata)
        var_names = categories.get(category, [])
    else:
        var_names = list(var_labels.keys())
    
    suggestions = {}
    for var_name in var_names:
        if var_name in var_labels:
            suggestions[var_name] = var_labels[var_name]
    
    return suggestions


def get_variable_description(var_name: str, metadata: Dict[str, Any]) -> str:
    """
    Get a detailed description of a variable.
    
    Args:
        var_name: Variable name
        metadata: Enhanced metadata
        
    Returns:
        Variable description
    """
    var_label = metadata['var_labels'].get(var_name, var_name)
    value_labels = metadata['value_labels'].get(var_name, {})
    
    description = f"**{var_label}** ({var_name})"
    
    if value_labels:
        description += "\n\n**Possible Values:**\n"
        for value, label in value_labels.items():
            description += f"- {value}: {label}\n"
    
    return description


def display_codebook_info(metadata: Dict[str, Any], selected_vars: list = None):
    """
    Display codebook information in Streamlit.
    
    Args:
        metadata: Enhanced metadata
        selected_vars: List of variables to display (if None, shows all)
    """
    st.subheader("📚 Variable Codebook")
    
    # Show codebook source
    codebook_source = metadata.get('codebook_source', 'Unknown')
    st.info(f"**Codebook Source:** {codebook_source}")
    
    # Show summary statistics
    if 'categories' in metadata:
        st.subheader("📊 Codebook Summary")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            total_vars = len(metadata.get('var_labels', {}))
            st.metric("Total Variables", total_vars)
        
        with col2:
            labeled_vars = len(metadata.get('value_labels', {}))
            st.metric("Variables with Labels", labeled_vars)
        
        with col3:
            categories = metadata.get('categories', {})
            total_categories = len([cat for cat, vars in categories.items() if vars])
            st.metric("Variable Categories", total_categories)
        
        # Show category breakdown
        st.subheader("📋 Variables by Category")
        for category, variables in categories.items():
            if variables:
                with st.expander(f"{category.replace('_', ' ').title()} ({len(variables)} variables)"):
                    # Show first 10 variables in this category
                    for var_name in variables[:10]:
                        var_label = metadata['var_labels'].get(var_name, var_name)
                        st.write(f"• **{var_name}**: {var_label}")
                    
                    if len(variables) > 10:
                        st.write(f"... and {len(variables) - 10} more variables")
    
    # Variable search and filter
    st.subheader("🔍 Variable Search")
    
    col1, col2 = st.columns(2)
    
    with col1:
        search_term = st.text_input("Search variables:", placeholder="Enter variable name or label...")
    
    with col2:
        if 'categories' in metadata:
            category_filter = st.selectbox(
                "Filter by category:",
                ["All"] + list(metadata['categories'].keys())
            )
        else:
            category_filter = "All"
    
    # Filter variables based on search and category
    all_vars = list(metadata['var_labels'].keys())
    filtered_vars = all_vars
    
    if search_term:
        search_lower = search_term.lower()
        filtered_vars = [
            var for var in filtered_vars
            if search_lower in var.lower() or search_lower in metadata['var_labels'].get(var, '').lower()
        ]
    
    if category_filter != "All" and 'categories' in metadata:
        category_vars = metadata['categories'].get(category_filter, [])
        filtered_vars = [var for var in filtered_vars if var in category_vars]
    
    # Display filtered variables
    if selected_vars is None:
        display_vars = filtered_vars[:20]  # Limit to first 20 for performance
    else:
        display_vars = [var for var in selected_vars if var in filtered_vars]
    
    st.write(f"Showing {len(display_vars)} of {len(filtered_vars)} variables")
    
    for var_name in display_vars:
        var_label = metadata['var_labels'].get(var_name, var_name)
        
        # Get additional info if available
        question_text = metadata.get('question_texts', {}).get(var_name, '')
        variable_type = metadata.get('variable_types', {}).get(var_name, 'unknown')
        
        with st.expander(f"{var_label} ({var_name})"):
            st.markdown(get_variable_description(var_name, metadata))
            
            if question_text:
                st.write(f"**Question:** {question_text}")
            
            if variable_type != 'unknown':
                st.write(f"**Variable Type:** {variable_type.replace('_', ' ').title()}")
    
    if len(filtered_vars) > 20:
        st.info(f"Showing first 20 variables. Use search to find specific variables.")
