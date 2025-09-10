"""
Export utilities for the Afrobarometer Streamlit app.
"""

import pandas as pd
import io
from datetime import datetime
from typing import Dict, Any


def export_to_csv(df: pd.DataFrame, filename: str = None) -> str:
    """
    Export DataFrame to CSV format.
    
    Args:
        df: DataFrame to export
        filename: Optional filename
        
    Returns:
        CSV data as string
    """
    if filename is None:
        filename = f"afrobarometer_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    
    return df.to_csv(index=False)


def export_labeled_data_to_csv(df: pd.DataFrame, metadata: Dict[str, Any], filename: str = None) -> str:
    """
    Export DataFrame with readable labels to CSV format.
    
    Args:
        df: DataFrame to export
        metadata: Metadata dictionary
        filename: Optional filename
        
    Returns:
        CSV data as string
    """
    if filename is None:
        filename = f"afrobarometer_labeled_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    
    from app.utils.data_loader import get_labeled_dataframe
    df_labeled = get_labeled_dataframe(df, metadata)
    
    return df_labeled.to_csv(index=False)


def export_to_excel(df: pd.DataFrame, metadata: Dict[str, Any], filename: str = None, 
                   include_labeled: bool = True) -> bytes:
    """
    Export DataFrame to Excel format with metadata and labeled data.
    
    Args:
        df: DataFrame to export
        metadata: Metadata dictionary
        filename: Optional filename
        include_labeled: Whether to include labeled data sheets
        
    Returns:
        Excel data as bytes
    """
    if filename is None:
        filename = f"afrobarometer_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    
    excel_buffer = io.BytesIO()
    
    with pd.ExcelWriter(excel_buffer, engine='openpyxl') as writer:
        # Write main data
        df.to_excel(writer, sheet_name='Data', index=False)
        
        # Add labeled data if requested
        if include_labeled:
            from app.utils.data_loader import get_labeled_dataframe
            df_labeled = get_labeled_dataframe(df, metadata)
            df_labeled.to_excel(writer, sheet_name='Labeled_Data', index=False)
        
        # Add metadata sheet if available
        if metadata.get('var_labels'):
            var_labels_df = pd.DataFrame(
                list(metadata['var_labels'].items()), 
                columns=['Variable', 'Label']
            )
            var_labels_df.to_excel(writer, sheet_name='Variable_Labels', index=False)
        
        # Add value labels if available
        if metadata.get('value_labels'):
            value_labels_data = []
            for var_name, value_labels in metadata['value_labels'].items():
                for value, label in value_labels.items():
                    value_labels_data.append({
                        'Variable': var_name,
                        'Value': value,
                        'Label': label
                    })
            
            if value_labels_data:
                value_labels_df = pd.DataFrame(value_labels_data)
                value_labels_df.to_excel(writer, sheet_name='Value_Labels', index=False)
        
        # Add data summary sheet
        summary_data = []
        for col in df.columns:
            var_label = metadata.get('var_labels', {}).get(col, col)
            summary_data.append({
                'Variable': col,
                'Label': var_label,
                'Data_Type': str(df[col].dtype),
                'Missing_Count': df[col].isnull().sum(),
                'Missing_Percentage': (df[col].isnull().sum() / len(df)) * 100,
                'Unique_Values': df[col].nunique(),
                'Has_Value_Labels': col in metadata.get('value_labels', {})
            })
        
        summary_df = pd.DataFrame(summary_data)
        summary_df.to_excel(writer, sheet_name='Data_Summary', index=False)
    
    return excel_buffer.getvalue()


def export_to_json(df: pd.DataFrame, filename: str = None) -> str:
    """
    Export DataFrame to JSON format.
    
    Args:
        df: DataFrame to export
        filename: Optional filename
        
    Returns:
        JSON data as string
    """
    if filename is None:
        filename = f"afrobarometer_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    
    return df.to_json(orient='records', indent=2)


def generate_summary_report(df: pd.DataFrame, metadata: Dict[str, Any], 
                          country_label: str = "All Countries") -> str:
    """
    Generate a summary report in markdown format.
    
    Args:
        df: DataFrame
        metadata: Metadata dictionary
        country_label: Country label for the report
        
    Returns:
        Markdown report as string
    """
    var_types = {
        'numeric': df.select_dtypes(include=['number']).columns.tolist(),
        'categorical': df.select_dtypes(include=['object', 'category']).columns.tolist()
    }
    
    missing_summary = df.isnull().sum()
    missing_percent = (missing_summary / len(df)) * 100
    
    report = f"""# Afrobarometer Data Summary Report
Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## Dataset Information
- **Country**: {country_label}
- **Total Observations**: {len(df):,}
- **Total Variables**: {len(df.columns):,}
- **Numeric Variables**: {len(var_types['numeric'])}
- **Categorical Variables**: {len(var_types['categorical'])}

## Data Quality
- **Missing Data Percentage**: {(df.isnull().sum().sum() / (len(df) * len(df.columns)) * 100):.1f}%
- **Complete Cases**: {len(df.dropna()):,}
- **Variables with Missing Data**: {len(missing_summary[missing_summary > 0])}

## Variable Summary
"""
    
    if len(var_types['numeric']) > 0:
        report += f"\n### Numeric Variables ({len(var_types['numeric'])})\n"
        for var in var_types['numeric'][:10]:
            var_label = metadata.get('var_labels', {}).get(var, var)
            report += f"- {var_label} ({var})\n"
    
    if len(var_types['categorical']) > 0:
        report += f"\n### Categorical Variables ({len(var_types['categorical'])})\n"
        for var in var_types['categorical'][:10]:
            var_label = metadata.get('var_labels', {}).get(var, var)
            report += f"- {var_label} ({var})\n"
    
    # Add missing data summary
    if len(missing_summary[missing_summary > 0]) > 0:
        report += f"\n### Top 10 Variables with Missing Data\n"
        top_missing = missing_summary[missing_summary > 0].sort_values(ascending=False).head(10)
        for var, count in top_missing.items():
            var_label = metadata.get('var_labels', {}).get(var, var)
            pct = (count / len(df)) * 100
            report += f"- {var_label}: {count:,} ({pct:.1f}%)\n"
    
    return report


def get_export_filename(base_name: str, format: str, country_label: str = None) -> str:
    """
    Generate export filename.
    
    Args:
        base_name: Base name for the file
        format: File format (csv, xlsx, json)
        country_label: Country label to include in filename
        
    Returns:
        Generated filename
    """
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    
    if country_label and country_label != "All Countries":
        country_suffix = country_label.replace(' ', '_').replace(',', '').replace('(', '').replace(')', '')
        filename = f"{base_name}_{country_suffix}_{timestamp}.{format}"
    else:
        filename = f"{base_name}_{timestamp}.{format}"
    
    return filename
