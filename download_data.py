#!/usr/bin/env python3
"""
Afrobarometer Data Downloader

This script downloads the official Afrobarometer Round 9 data file
from the official website and sets up the data directory structure.

Usage:
    python download_data.py

The script will:
1. Create the data/raw_data/ directory if it doesn't exist
2. Download the official .sav file from Afrobarometer
3. Verify the download was successful
4. Display information about the downloaded file
"""

import os
import sys
import requests
from pathlib import Path
import hashlib
from urllib.parse import urlparse

# Official Afrobarometer data URL
AFROBAROMETER_DATA_URL = "https://www.afrobarometer.org/wp-content/uploads/2025/06/R9.Merge_39ctry.20Nov23.final_.release_Updated.4Jun25-3.sav"

# Local file path
DATA_DIR = Path("data/raw_data")
DATA_FILE = DATA_DIR / "R9.Merge_39ctry.20Nov23.final_.release_Updated.4Jun25-3.sav"

def create_data_directory():
    """Create the data directory structure."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    print(f"✅ Created data directory: {DATA_DIR}")

def download_file(url, filepath, chunk_size=8192):
    """
    Download a file from URL with progress indication.
    
    Args:
        url: URL to download from
        filepath: Local file path to save to
        chunk_size: Size of chunks to download at a time
    """
    print(f"📥 Downloading from: {url}")
    print(f"💾 Saving to: {filepath}")
    
    try:
        # Make request with streaming
        response = requests.get(url, stream=True)
        response.raise_for_status()
        
        # Get file size for progress indication
        total_size = int(response.headers.get('content-length', 0))
        
        downloaded = 0
        with open(filepath, 'wb') as f:
            for chunk in response.iter_content(chunk_size=chunk_size):
                if chunk:
                    f.write(chunk)
                    downloaded += len(chunk)
                    
                    # Show progress
                    if total_size > 0:
                        percent = (downloaded / total_size) * 100
                        print(f"\r📊 Progress: {percent:.1f}% ({downloaded:,} / {total_size:,} bytes)", end='', flush=True)
        
        print(f"\n✅ Download completed successfully!")
        return True
        
    except requests.exceptions.RequestException as e:
        print(f"\n❌ Download failed: {e}")
        return False
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        return False

def verify_download(filepath):
    """Verify that the downloaded file exists and has content."""
    if not filepath.exists():
        print(f"❌ File not found: {filepath}")
        return False
    
    file_size = filepath.stat().st_size
    if file_size == 0:
        print(f"❌ Downloaded file is empty: {filepath}")
        return False
    
    print(f"✅ File verification successful!")
    print(f"📁 File size: {file_size:,} bytes ({file_size / (1024*1024):.1f} MB)")
    return True

def test_data_loading(filepath):
    """Test if the downloaded file can be loaded with pyreadstat."""
    try:
        import pyreadstat
        
        print("🧪 Testing data loading...")
        df, meta = pyreadstat.read_sav(str(filepath))
        
        print(f"✅ Data loading test successful!")
        print(f"📊 Dataset shape: {df.shape[0]:,} rows × {df.shape[1]:,} columns")
        print(f"📋 Sample variables: {list(df.columns[:5])}")
        
        return True
        
    except ImportError:
        print("⚠️  pyreadstat not installed. Install with: pip install pyreadstat")
        return False
    except Exception as e:
        print(f"❌ Data loading test failed: {e}")
        return False

def check_data_file():
    """Check if the data file exists and is valid."""
    if DATA_FILE.exists() and verify_download(DATA_FILE):
        return True
    return False

def prompt_download():
    """Prompt user to download the data file."""
    print("🌍 Afrobarometer Data Downloader")
    print("=" * 50)
    print("📊 The Afrobarometer Round 9 data file is required to run this application.")
    print("📁 Data file not found or invalid.")
    print()
    print("🔗 Official data source:")
    print(f"   {AFROBAROMETER_DATA_URL}")
    print()
    
    while True:
        response = input("❓ Would you like to download the data file now? (Y/n): ").strip().lower()
        if response in ['', 'y', 'yes']:
            return True
        elif response in ['n', 'no']:
            print("❌ Data file is required to run the application.")
            print("💡 You can download it manually later and place it in:")
            print(f"   {DATA_FILE}")
            return False
        else:
            print("Please enter 'y' for yes or 'n' for no.")

def main():
    """Main function to download and verify the Afrobarometer data."""
    # Check if file already exists and is valid
    if check_data_file():
        print(f"✅ Data file found and verified: {DATA_FILE}")
        return True
    
    # Prompt user to download
    if not prompt_download():
        return False
    
    # Create directory structure
    create_data_directory()
    
    # Download the file
    print(f"\n🚀 Starting download...")
    success = download_file(AFROBAROMETER_DATA_URL, DATA_FILE)
    
    if not success:
        print("❌ Download failed. Please check your internet connection and try again.")
        print("💡 You can download manually from:")
        print(f"   {AFROBAROMETER_DATA_URL}")
        return False
    
    # Verify download
    print(f"\n🔍 Verifying download...")
    if not verify_download(DATA_FILE):
        print("❌ Download verification failed.")
        return False
    
    # Test data loading
    print(f"\n🧪 Testing data loading...")
    if not test_data_loading(DATA_FILE):
        print("⚠️  Data loading test failed, but file was downloaded.")
        print("💡 You may need to install pyreadstat: pip install pyreadstat")
    
    print(f"\n🎉 Setup complete!")
    print(f"📁 Data file: {DATA_FILE}")
    print(f"🚀 You can now run: streamlit run app.py")
    return True

def ensure_data_available():
    """
    Ensure the Afrobarometer data file is available.
    This function can be imported and called from other modules.
    
    Returns:
        bool: True if data is available, False otherwise
    """
    if check_data_file():
        return True
    
    # If running in interactive mode, prompt for download
    if __name__ == "__main__" or sys.stdin.isatty():
        return main()
    else:
        # If running non-interactively (e.g., from Streamlit), just return False
        print("❌ Data file not found. Please run 'python download_data.py' to download it.")
        return False

if __name__ == "__main__":
    main()
