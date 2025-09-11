#!/usr/bin/env python3
"""
Convert Afrobarometer .sav file to Parquet format for smaller file size.
This script preserves all data and metadata while significantly reducing file size.
"""

import pandas as pd
import pyreadstat
import json
from pathlib import Path
import sys

def convert_sav_to_parquet():
    """Convert the .sav file to Parquet format with metadata preservation."""
    
    # File paths
    sav_file = Path("data/raw_data/R9.Merge_39ctry.20Nov23.final_.release_Updated.4Jun25-3.sav")
    parquet_file = Path("data/raw_data/afrobarometer_round9_data.parquet")
    metadata_file = Path("data/raw_data/afrobarometer_round9_metadata.json")
    
    print("🔄 Converting .sav file to Parquet format...")
    print(f"📁 Input: {sav_file}")
    print(f"📁 Output: {parquet_file}")
    print(f"📁 Metadata: {metadata_file}")
    
    # Check if .sav file exists
    if not sav_file.exists():
        print(f"❌ Error: {sav_file} not found!")
        print("💡 Please download the data file first:")
        print("   python download_data.py")
        return False
    
    try:
        # Read the .sav file with metadata
        print("\n📖 Reading .sav file...")
        df, meta = pyreadstat.read_sav(str(sav_file))
        
        print(f"✅ Data loaded successfully!")
        print(f"   Shape: {df.shape}")
        print(f"   Columns: {len(df.columns)}")
        
        # Clean data types for Streamlit compatibility
        print("\n🧹 Cleaning data types for Streamlit compatibility...")
        
        # Convert object columns to string to avoid Arrow serialization issues
        for col in df.columns:
            if df[col].dtype == 'object':
                # Convert to string, handling NaN values
                df[col] = df[col].astype(str).replace('nan', None)
        
        # Save as Parquet (much more efficient)
        print("\n💾 Saving as Parquet...")
        df.to_parquet(parquet_file, index=False, compression='snappy', engine='pyarrow')
        
        # Save metadata as JSON
        print("💾 Saving metadata...")
        metadata_dict = {
            'var_labels': meta.column_labels if hasattr(meta, 'column_labels') else {},
            'value_labels': meta.variable_value_labels if hasattr(meta, 'variable_value_labels') else {},
            'file_encoding': meta.file_encoding if hasattr(meta, 'file_encoding') else 'unknown',
            'file_format_version': meta.file_format_version if hasattr(meta, 'file_format_version') else 'unknown',
            'creation_time': meta.creation_time if hasattr(meta, 'creation_time') else 'unknown',
            'modification_time': meta.modification_time if hasattr(meta, 'modification_time') else 'unknown',
            'variable_count': len(df.columns),
            'case_count': len(df)
        }
        
        with open(metadata_file, 'w', encoding='utf-8') as f:
            json.dump(metadata_dict, f, indent=2, ensure_ascii=False, default=str)
        
        # Check file sizes
        sav_size = sav_file.stat().st_size
        parquet_size = parquet_file.stat().st_size
        metadata_size = metadata_file.stat().st_size
        total_new_size = parquet_size + metadata_size
        
        print(f"\n📊 File size comparison:")
        print(f"   Original .sav: {sav_size / (1024*1024):.1f} MB")
        print(f"   New .parquet:  {parquet_size / (1024*1024):.1f} MB")
        print(f"   Metadata JSON: {metadata_size / (1024*1024):.1f} MB")
        print(f"   Total new:     {total_new_size / (1024*1024):.1f} MB")
        print(f"   Size reduction: {((sav_size - total_new_size) / sav_size * 100):.1f}%")
        
        print(f"\n✅ Conversion completed successfully!")
        print(f"✅ Data preserved: {df.shape[0]:,} rows × {df.shape[1]} columns")
        print(f"✅ Metadata preserved: {len(metadata_dict['var_labels'])} variable labels")
        print(f"✅ Value labels preserved: {len(metadata_dict['value_labels'])} variables")
        
        return True
        
    except Exception as e:
        print(f"❌ Error during conversion: {e}")
        return False

def test_parquet_loading():
    """Test that the Parquet file can be loaded correctly."""
    
    parquet_file = Path("data/raw_data/afrobarometer_round9_data.parquet")
    metadata_file = Path("data/raw_data/afrobarometer_round9_metadata.json")
    
    print("\n🧪 Testing Parquet loading...")
    
    try:
        # Load Parquet data
        df = pd.read_parquet(parquet_file)
        
        # Load metadata
        with open(metadata_file, 'r', encoding='utf-8') as f:
            metadata = json.load(f)
        
        print(f"✅ Parquet loading successful!")
        print(f"   Shape: {df.shape}")
        print(f"   Variable labels: {len(metadata['var_labels'])}")
        print(f"   Value labels: {len(metadata['value_labels'])}")
        
        # Test a few columns
        sample_cols = df.columns[:5].tolist()
        print(f"   Sample columns: {sample_cols}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error testing Parquet: {e}")
        return False

if __name__ == "__main__":
    print("🚀 Afrobarometer .sav to Parquet Converter")
    print("=" * 50)
    
    # Convert the file
    success = convert_sav_to_parquet()
    
    if success:
        # Test the conversion
        test_success = test_parquet_loading()
        
        if test_success:
            print("\n🎉 All done! The .sav file has been successfully converted to Parquet.")
            print("💡 You can now exclude the .sav file from Git and use the smaller Parquet file.")
        else:
            print("\n⚠️  Conversion completed but testing failed. Please check the files.")
    else:
        print("\n❌ Conversion failed. Please check the error messages above.")
        sys.exit(1)
