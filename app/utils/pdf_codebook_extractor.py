"""
PDF Codebook Extractor for Afrobarometer data.
This module helps extract variable labels and value labels from the official codebook PDF.
"""

import pandas as pd
import re
from typing import Dict, Any, List, Tuple
import streamlit as st


def extract_variable_labels_from_text(text_content: str) -> Dict[str, str]:
    """
    Extract variable labels from codebook text content.
    
    Args:
        text_content: Text content from the PDF codebook
        
    Returns:
        Dictionary mapping variable names to labels
    """
    var_labels = {}
    
    # Common patterns for variable definitions in Afrobarometer codebooks
    patterns = [
        r'(\w+)\s*-\s*(.+?)(?=\n|\r|$)',  # Variable - Description
        r'(\w+)\s*:\s*(.+?)(?=\n|\r|$)',  # Variable: Description
        r'(\w+)\s+(.+?)(?=\n|\r|$)',      # Variable Description
    ]
    
    lines = text_content.split('\n')
    
    for line in lines:
        line = line.strip()
        if not line:
            continue
            
        # Look for variable patterns
        for pattern in patterns:
            match = re.match(pattern, line, re.IGNORECASE)
            if match:
                var_name = match.group(1).strip()
                var_label = match.group(2).strip()
                
                # Clean up the label
                var_label = re.sub(r'[^\w\s\-\(\)]', '', var_label)
                var_label = ' '.join(var_label.split())
                
                if len(var_label) > 3 and len(var_name) > 1:
                    var_labels[var_name] = var_label
                break
    
    return var_labels


def extract_value_labels_from_text(text_content: str) -> Dict[str, Dict[int, str]]:
    """
    Extract value labels from codebook text content.
    
    Args:
        text_content: Text content from the PDF codebook
        
    Returns:
        Dictionary mapping variable names to value label dictionaries
    """
    value_labels = {}
    
    # Pattern to find value labels
    # Look for patterns like: 1 = Strongly Agree, 2 = Agree, etc.
    value_pattern = r'(\d+)\s*[=\-]\s*([^,\n\r]+)'
    
    lines = text_content.split('\n')
    current_var = None
    current_labels = {}
    
    for line in lines:
        line = line.strip()
        if not line:
            continue
        
        # Check if this line contains value labels
        matches = re.findall(value_pattern, line)
        if matches:
            for value, label in matches:
                value = int(value)
                label = label.strip()
                label = re.sub(r'[^\w\s\-\(\)]', '', label)
                label = ' '.join(label.split())
                
                if current_var and len(label) > 1:
                    current_labels[value] = label
            
            # If we have a current variable, save the labels
            if current_var and current_labels:
                value_labels[current_var] = current_labels.copy()
                current_labels = {}
        
        # Look for variable names that might indicate start of value labels
        var_match = re.match(r'(\w+)\s*[:\-]', line)
        if var_match:
            current_var = var_match.group(1)
            current_labels = {}
    
    return value_labels


def create_enhanced_codebook_from_pdf(pdf_text: str) -> Dict[str, Any]:
    """
    Create enhanced codebook from PDF text content.
    
    Args:
        pdf_text: Text content extracted from the PDF codebook
        
    Returns:
        Enhanced codebook dictionary
    """
    var_labels = extract_variable_labels_from_text(pdf_text)
    value_labels = extract_value_labels_from_text(pdf_text)
    
    return {
        'var_labels': var_labels,
        'value_labels': value_labels,
        'source': 'PDF Codebook',
        'extraction_date': pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')
    }


def merge_codebooks(existing_codebook: Dict[str, Any], 
                   pdf_codebook: Dict[str, Any]) -> Dict[str, Any]:
    """
    Merge existing codebook with PDF-extracted codebook.
    
    Args:
        existing_codebook: Existing codebook from create_afrobarometer_codebook()
        pdf_codebook: Codebook extracted from PDF
        
    Returns:
        Merged codebook with PDF taking precedence
    """
    # Merge variable labels (PDF takes precedence)
    merged_var_labels = {**existing_codebook.get('var_labels', {}), 
                        **pdf_codebook.get('var_labels', {})}
    
    # Merge value labels (PDF takes precedence)
    merged_value_labels = {**existing_codebook.get('value_labels', {}), 
                          **pdf_codebook.get('value_labels', {})}
    
    return {
        'var_labels': merged_var_labels,
        'value_labels': merged_value_labels,
        'source': 'Merged (Existing + PDF)',
        'pdf_extraction_date': pdf_codebook.get('extraction_date'),
        'total_variables': len(merged_var_labels),
        'variables_with_value_labels': len(merged_value_labels)
    }


def display_codebook_extraction_ui():
    """
    Display UI for codebook extraction from PDF.
    """
    st.subheader("📄 Extract Codebook from PDF")
    
    st.info("""
    To extract the official codebook from your PDF file, you can:
    
    1. **Convert PDF to text**: Use an online PDF-to-text converter or tool like `pdftotext`
    2. **Paste the text content** in the text area below
    3. **Click 'Extract Codebook'** to parse variable and value labels
    4. **Review and merge** with existing codebook
    """)
    
    # Text input for PDF content
    pdf_text = st.text_area(
        "Paste PDF text content here:",
        height=300,
        help="Copy and paste the text content from the PDF codebook"
    )
    
    if st.button("Extract Codebook from PDF Text"):
        if pdf_text.strip():
            try:
                # Extract codebook from text
                pdf_codebook = create_enhanced_codebook_from_pdf(pdf_text)
                
                # Display results
                st.success(f"Extracted {len(pdf_codebook['var_labels'])} variable labels and {len(pdf_codebook['value_labels'])} value label sets")
                
                # Show sample of extracted data
                col1, col2 = st.columns(2)
                
                with col1:
                    st.subheader("Sample Variable Labels")
                    sample_vars = list(pdf_codebook['var_labels'].items())[:10]
                    for var, label in sample_vars:
                        st.write(f"**{var}**: {label}")
                
                with col2:
                    st.subheader("Sample Value Labels")
                    sample_values = list(pdf_codebook['value_labels'].items())[:3]
                    for var, labels in sample_values:
                        st.write(f"**{var}**:")
                        for value, label in list(labels.items())[:5]:
                            st.write(f"  {value}: {label}")
                
                # Option to save extracted codebook
                if st.button("Save Extracted Codebook"):
                    # This would save to a file or update the existing codebook
                    st.success("Codebook extracted and ready to merge!")
                    
            except Exception as e:
                st.error(f"Error extracting codebook: {str(e)}")
        else:
            st.warning("Please paste the PDF text content first.")


def get_pdf_extraction_instructions() -> str:
    """
    Get instructions for extracting text from PDF.
    
    Returns:
        Instructions string
    """
    return """
    ## How to Extract Text from PDF Codebook
    
    ### Option 1: Online Tools
    1. Go to an online PDF-to-text converter (e.g., SmallPDF, ILovePDF)
    2. Upload your `AB_R9.MergeCodebook_25Jun24.final_.pdf` file
    3. Download the extracted text file
    4. Copy and paste the content into the text area above
    
    ### Option 2: Command Line (if you have pdftotext installed)
    ```bash
    pdftotext "data/reference/AB_R9.MergeCodebook_25Jun24.final_.pdf" codebook.txt
    ```
    
    ### Option 3: Python Script
    ```python
    import PyPDF2
    
    with open('data/reference/AB_R9.MergeCodebook_25Jun24.final_.pdf', 'rb') as file:
        reader = PyPDF2.PdfReader(file)
        text = ""
        for page in reader.pages:
            text += page.extract_text()
    
    print(text)
    ```
    
    ### What to Look For
    The codebook typically contains:
    - Variable names (like Q1, Q2, COUNTRY, etc.)
    - Variable descriptions/labels
    - Value labels (like 1 = Strongly Agree, 2 = Agree, etc.)
    - Response categories and their meanings
    """
