#!/usr/bin/env python3
"""
Test script to verify Parquet file integrity and loading.
"""

import pandas as pd
import json
from pathlib import Path

def test_parquet_file():
    """Test the Parquet file and metadata."""
    
    parquet_file = Path("data/raw_data/afrobarometer_round9_data.parquet")
    metadata_file = Path("data/raw_data/afrobarometer_round9_metadata.json")
    
    print("🧪 Testing Parquet File Integrity")
    print("=" * 50)
    
    # Test Parquet file
    if not parquet_file.exists():
        print(f"❌ Parquet file not found: {parquet_file}")
        return False
    
    print(f"✅ Parquet file exists: {parquet_file}")
    print(f"   Size: {parquet_file.stat().st_size / (1024*1024):.1f} MB")
    
    try:
        # Load Parquet data
        df = pd.read_parquet(parquet_file)
        print(f"✅ Parquet data loaded successfully")
        print(f"   Shape: {df.shape}")
        print(f"   Columns: {len(df.columns)}")
        
        # Test a few columns
        sample_cols = df.columns[:5].tolist()
        print(f"   Sample columns: {sample_cols}")
        
    except Exception as e:
        print(f"❌ Error loading Parquet: {e}")
        return False
    
    # Test metadata file
    if not metadata_file.exists():
        print(f"❌ Metadata file not found: {metadata_file}")
        return False
    
    print(f"✅ Metadata file exists: {metadata_file}")
    print(f"   Size: {metadata_file.stat().st_size / (1024*1024):.1f} MB")
    
    try:
        # Load metadata
        with open(metadata_file, 'r', encoding='utf-8') as f:
            metadata = json.load(f)
        
        print(f"✅ Metadata loaded successfully")
        print(f"   Variable labels: {len(metadata.get('var_labels', {}))}")
        print(f"   Value labels: {len(metadata.get('value_labels', {}))}")
        
    except Exception as e:
        print(f"❌ Error loading metadata: {e}")
        return False
    
    print("\n🎉 All tests passed! Parquet file is working correctly.")
    return True

if __name__ == "__main__":
    test_parquet_file()
