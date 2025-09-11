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
    
    # Merge with existing metadata
    enhanced_var_labels = {**metadata.get('var_labels', {}), **codebook['var_labels']}
    enhanced_value_labels = {**metadata.get('value_labels', {}), **codebook['value_labels']}
    
    return {
        'var_labels': enhanced_var_labels,
        'value_labels': enhanced_value_labels,
        'original_meta': metadata.get('original_meta', {}),
        'codebook_source': 'Manual Afrobarometer Codebook'
    }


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
    Display enhanced codebook information in Streamlit with search functionality.
    
    Args:
        metadata: Enhanced metadata
        selected_vars: List of variables to display (if None, shows all)
    """
    st.subheader("📚 Variable Codebook")
    
    # Get all available variables
    all_vars = list(metadata.get('var_labels', {}).keys())
    
    if not all_vars:
        st.warning("No variable information available in the codebook.")
        return
    
    # Create search interface
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Search box for variables
        search_term = st.text_input(
            "🔍 Search Variables:",
            placeholder="Type variable name or description (e.g., 'Q3', 'education', 'trust')...",
            key="codebook_search"
        )
    
    with col2:
        # Filter options
        filter_type = st.selectbox(
            "Filter by Type:",
            ["All Variables", "Q3-Q116 (Survey Questions)", "Demographic Variables", "Country Variables"],
            key="codebook_filter"
        )
    
    # Filter variables based on search and type
    filtered_vars = filter_variables(all_vars, metadata, search_term, filter_type)
    
    if not filtered_vars:
        st.info("No variables found matching your search criteria.")
        return
    
    # Show count of filtered variables
    st.info(f"Found {len(filtered_vars)} variable(s) matching your criteria.")
    
    # Variable selection
    if len(filtered_vars) <= 50:  # Show all if 50 or fewer
        selected_var = st.selectbox(
            "Select Variable to View Details:",
            options=filtered_vars,
            format_func=lambda x: f"{metadata['var_labels'].get(x, x)} ({x})",
            key="codebook_variable_selector"
        )
        
        if selected_var:
            display_variable_details(selected_var, metadata)
    else:
        # For many variables, show in expandable sections
        st.write("**Select a variable to view its details:**")
        
        # Group variables for better organization
        var_groups = group_variables(filtered_vars, metadata)
        
        for group_name, group_vars in var_groups.items():
            with st.expander(f"{group_name} ({len(group_vars)} variables)"):
                for var_name in group_vars:
                    if st.button(
                        f"{metadata['var_labels'].get(var_name, var_name)} ({var_name})",
                        key=f"codebook_btn_{var_name}",
                        help="Click to view variable details"
                    ):
                        st.session_state['selected_codebook_var'] = var_name
                
                # Show details for selected variable
                if 'selected_codebook_var' in st.session_state and st.session_state['selected_codebook_var'] in group_vars:
                    st.markdown("---")
                    display_variable_details(st.session_state['selected_codebook_var'], metadata)


def filter_variables(all_vars: list, metadata: Dict[str, Any], search_term: str, filter_type: str) -> list:
    """
    Filter variables based on search term and type.
    
    Args:
        all_vars: List of all variable names
        metadata: Metadata dictionary
        search_term: Search term from user input
        filter_type: Type filter selection
        
    Returns:
        Filtered list of variables
    """
    filtered = all_vars.copy()
    
    # Apply type filter
    if filter_type == "Q3-Q116 (Survey Questions)":
        filtered = [var for var in filtered if 'Q' in var and '(' in var]
        # Extract Q number and check if it's between 3-116
        q_filtered = []
        for var in filtered:
            q_part = var.split('(')[-1].replace(')', '').strip()
            if q_part.startswith('Q'):
                try:
                    q_num = int(q_part[1:])
                    if 3 <= q_num <= 116:
                        q_filtered.append(var)
                except ValueError:
                    pass
        filtered = q_filtered
    elif filter_type == "Demographic Variables":
        demo_vars = ['Q1', 'Q2', 'Q3', 'Q4', 'Q5', 'GENDER', 'AGE', 'EDUC', 'URBRUR', 'REGION', 'ETHNIC', 'RELIG']
        filtered = [var for var in filtered if any(demo in var for demo in demo_vars)]
    elif filter_type == "Country Variables":
        filtered = [var for var in filtered if any(country in var.upper() for country in ['COUNTRY', 'CTRY', 'NATION'])]
    
    # Apply search filter
    if search_term:
        search_lower = search_term.lower()
        search_filtered = []
        for var in filtered:
            var_label = metadata['var_labels'].get(var, var).lower()
            if (search_lower in var.lower() or 
                search_lower in var_label or
                any(search_lower in str(value).lower() for value in metadata.get('value_labels', {}).get(var, {}).values())):
                search_filtered.append(var)
        filtered = search_filtered
    
    return sorted(filtered)


def group_variables(vars_list: list, metadata: Dict[str, Any]) -> Dict[str, list]:
    """
    Group variables by category for better organization.
    
    Args:
        vars_list: List of variable names
        metadata: Metadata dictionary
        
    Returns:
        Dictionary with grouped variables
    """
    groups = {
        "Demographic Variables": [],
        "Political & Governance": [],
        "Economic Issues": [],
        "Social Issues": [],
        "Media & Information": [],
        "Other Variables": []
    }
    
    for var in vars_list:
        var_label = metadata['var_labels'].get(var, var).lower()
        
        if any(keyword in var_label for keyword in ['age', 'gender', 'education', 'occupation', 'living', 'ethnic', 'religion', 'urban', 'rural']):
            groups["Demographic Variables"].append(var)
        elif any(keyword in var_label for keyword in ['trust', 'democracy', 'government', 'parliament', 'president', 'election', 'vote', 'political']):
            groups["Political & Governance"].append(var)
        elif any(keyword in var_label for keyword in ['economic', 'job', 'price', 'income', 'poverty', 'wealth']):
            groups["Economic Issues"].append(var)
        elif any(keyword in var_label for keyword in ['crime', 'health', 'water', 'electricity', 'road', 'sanitation', 'corruption']):
            groups["Social Issues"].append(var)
        elif any(keyword in var_label for keyword in ['media', 'news', 'radio', 'tv', 'newspaper', 'internet', 'social']):
            groups["Media & Information"].append(var)
        else:
            groups["Other Variables"].append(var)
    
    # Remove empty groups
    return {k: v for k, v in groups.items() if v}


def display_variable_details(var_name: str, metadata: Dict[str, Any]):
    """
    Display detailed information for a specific variable.
    
    Args:
        var_name: Variable name
        metadata: Metadata dictionary
    """
    st.markdown(f"### {metadata['var_labels'].get(var_name, var_name)} ({var_name})")
    
    # Variable description
    var_label = metadata['var_labels'].get(var_name, var_name)
    st.write(f"**Variable Label:** {var_label}")
    
    # Value labels
    value_labels = metadata.get('value_labels', {}).get(var_name, {})
    
    if value_labels:
        st.write("**Value Labels:**")
        
        # Create a nice table for value labels
        import pandas as pd
        value_df = pd.DataFrame([
            {"Code": code, "Label": label} 
            for code, label in sorted(value_labels.items())
        ])
        
        st.dataframe(value_df, use_container_width=True, hide_index=True)
        
        # Show summary statistics
        st.write("**Summary:**")
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Codes", len(value_labels))
        with col2:
            st.metric("Min Code", min(value_labels.keys()) if value_labels else "N/A")
        with col3:
            st.metric("Max Code", max(value_labels.keys()) if value_labels else "N/A")
    else:
        st.info("No value labels available for this variable.")
    
    # Additional metadata if available
    if 'question_texts' in metadata and var_name in metadata['question_texts']:
        st.write("**Question Text:**")
        st.write(metadata['question_texts'][var_name])
    
    if 'variable_types' in metadata and var_name in metadata['variable_types']:
        st.write(f"**Variable Type:** {metadata['variable_types'][var_name]}")
    
    if 'categories' in metadata and var_name in metadata['categories']:
        st.write("**Category:**")
        st.write(metadata['categories'][var_name])
