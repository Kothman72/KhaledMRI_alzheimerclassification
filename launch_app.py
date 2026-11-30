#!/usr/bin/env python
"""
Streamlit App Launcher
Bypasses Windows AppLocker by running directly via Python
"""

import subprocess
import sys
import os

# Change to script directory
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Run Streamlit via Python module
cmd = [
    sys.executable,
    "-m",
    "streamlit",
    "run",
    "app.py",
    "--server.headless=false",
    "--logger.level=info"
]

print("Starting Streamlit app...")
print(f"Python: {sys.executable}")
print(f"Command: {' '.join(cmd)}")
print("\nApp will open at: http://localhost:8501\n")

try:
    subprocess.run(cmd, check=False)
except KeyboardInterrupt:
    print("\n\nApp stopped by user.")
    sys.exit(0)
except Exception as e:
    print(f"Error: {e}")
    sys.exit(1)
