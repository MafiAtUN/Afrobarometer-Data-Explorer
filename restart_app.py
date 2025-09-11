#!/usr/bin/env python3
"""
Script to restart the Streamlit app with cleared cache.
"""

import subprocess
import os
import time
from pathlib import Path

def restart_streamlit_app():
    """Restart the Streamlit app with cleared cache."""
    
    print("🔄 Restarting Streamlit app...")
    
    # Kill any existing Streamlit processes
    try:
        subprocess.run(["pkill", "-f", "streamlit"], check=False)
        print("✅ Stopped existing Streamlit processes")
    except:
        pass
    
    # Remove Streamlit cache directory if it exists
    cache_dir = Path(".streamlit")
    if cache_dir.exists():
        import shutil
        shutil.rmtree(cache_dir)
        print("✅ Cleared Streamlit cache")
    
    # Wait a moment
    time.sleep(2)
    
    # Start Streamlit app
    print("🚀 Starting Streamlit app...")
    try:
        subprocess.Popen(["streamlit", "run", "app.py"], 
                        stdout=subprocess.DEVNULL, 
                        stderr=subprocess.DEVNULL)
        print("✅ Streamlit app started successfully!")
        print("🌐 App should be available at: http://localhost:8501")
    except Exception as e:
        print(f"❌ Error starting Streamlit: {e}")

if __name__ == "__main__":
    restart_streamlit_app()
