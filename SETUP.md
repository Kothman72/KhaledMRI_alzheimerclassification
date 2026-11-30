# Setup Guide - Alzheimer's MRI Classification Streamlit App

## 🚀 Quick Start (30 seconds)

### Windows
```bash
# 1. Double-click run.bat in the project folder
run.bat
```

### macOS/Linux
```bash
# 1. Make the script executable
chmod +x run.sh

# 2. Run it
./run.sh
```

Then open http://localhost:8501 in your browser.

---

## 📋 Complete Setup Instructions

### 1. Prerequisites

- **Python 3.8 or higher** - Download from https://www.python.org
- **Kaggle Account** - Sign up at https://www.kaggle.com
- **Kaggle API Token** - Generate from your account settings

### 2. Verify Python Installation

```bash
python --version
# or
py -3 --version
```

### 3. Install Kaggle CLI & Dependencies

```bash
cd C:\Users\YourUsername\Desktop\KhaledMRI_alzheimerclassification

# Install all requirements in one command
pip install -r requirements.txt
```

**What gets installed:**
- `streamlit` - Web app framework
- `kaggle` - Kaggle API client
- `pandas` - Data manipulation
- `numpy` - Numerical computations

### 4. Configure Kaggle Credentials

#### Step A: Get Your API Token

1. Go to https://www.kaggle.com/settings/account
2. Scroll to "API" section
3. Click "Create New API Token"
4. This downloads `kaggle.json`

#### Step B: Place Credentials in Correct Location

**Windows:**
1. Open File Explorer
2. Navigate to: `C:\Users\YourUsername\.kaggle\`
3. If `.kaggle` folder doesn't exist, create it
4. Copy `kaggle.json` there

**macOS/Linux:**
```bash
# Create .kaggle directory if it doesn't exist
mkdir -p ~/.kaggle

# Copy the downloaded kaggle.json
cp ~/Downloads/kaggle.json ~/.kaggle/

# Set proper permissions (required!)
chmod 600 ~/.kaggle/kaggle.json
```

### 5. Test Kaggle Setup

```bash
# Try downloading kernel output (this tests your setup)
kaggle kernels output kothman72yahoocom/khaledmri-alzheimerclassification -p ./test_output

# If successful, you should see files downloaded
dir test_output
```

### 6. Run the Streamlit App

```bash
streamlit run app.py
```

Expected output:
```
  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.0.x:8501
```

Browser should open automatically to http://localhost:8501

---

## 🔧 Troubleshooting

### "Python is not recognized"

**Problem:** Python not found when running commands

**Solution:**
1. Reinstall Python from https://www.python.org
2. **Important:** Check "Add Python to PATH" during installation
3. Restart your terminal/command prompt

### "No module named streamlit"

**Problem:** Streamlit not installed

**Solution:**
```bash
# Ensure you're in the right directory
cd C:\Users\YourUsername\Desktop\KhaledMRI_alzheimerclassification

# Install requirements
pip install -r requirements.txt
```

### "Kaggle credentials not found"

**Problem:** App says credentials not configured

**Solution:**
1. Download API token from https://www.kaggle.com/settings/account
2. Create `.kaggle` folder: `C:\Users\YourUsername\.kaggle\` (Windows)
3. Place `kaggle.json` in that folder
4. Restart the Streamlit app

### "No prediction files found"

**Problem:** Downloaded files aren't showing up

**Solution:**
1. Check that your Kaggle kernel has completed running
2. Verify the kernel produces CSV or JSON output
3. Try clicking "Download latest predictions" again
4. Check the `kernel_output` folder manually

### "Download timed out"

**Problem:** Kernel download takes too long

**Solution:**
1. Wait a moment and try again
2. Your kernel may still be running - check on Kaggle
3. Edit `app.py` and increase timeout (line ~95):
   ```python
   # Change 300 to 600 for 10 minutes
   timeout=600
   ```

### Port 8501 Already in Use

**Problem:** "ERROR: Address already in use"

**Solution:**
```bash
# Use a different port
streamlit run app.py --server.port 8502
```

---

## 📚 File Structure

After setup, your folder looks like this:

```
KhaledMRI_alzheimerclassification/
│
├── app.py                              # Main Streamlit app (DO NOT EDIT unless you know Python)
├── requirements.txt                    # Dependencies list
├── README.md                           # Main documentation
├── SETUP.md                            # This file
├── run.bat                             # Quick start for Windows
├── run.sh                              # Quick start for macOS/Linux
│
├── .streamlit/
│   └── config.toml                     # Streamlit settings
│
├── khaledmri-alzheimerclassification.ipynb  # Original Jupyter notebook
│
└── kernel_output/                      # Auto-created when downloading
    ├── predictions.csv
    └── metadata.json
```

---

## 🎯 Using the App

### Once running at http://localhost:8501

**Left Sidebar:**
1. Set "Kaggle kernel username" (pre-filled with your kernel)
2. Set "Output directory" (default is fine)
3. Read setup instructions

**Main Area:**
1. Click "🔄 Download latest predictions" button
2. Wait for download to complete
3. View predictions table
4. See charts and metrics
5. Export results as CSV or JSON

---

## 🚀 Advanced: Customization

### Change App Colors

Edit `.streamlit\config.toml`:
```toml
[theme]
primaryColor = "#0066cc"        # Main color
backgroundColor = "#ffffff"     # Background
secondaryBackgroundColor = "#f0f2f6"  # Widget background
textColor = "#262730"           # Text color
```

### Change Port

```bash
streamlit run app.py --server.port 8080
```

### Run Without Browser Opening

```bash
streamlit run app.py --client.showErrorDetails false
```

---

## ✅ Verification Checklist

Before considering setup complete:

- [ ] Python installed and in PATH
- [ ] All dependencies installed (`pip list` shows streamlit, kaggle)
- [ ] Kaggle credentials file exists at `~/.kaggle/kaggle.json`
- [ ] `kaggle kernels output` command works from terminal
- [ ] `streamlit run app.py` starts without errors
- [ ] Browser opens to http://localhost:8501
- [ ] "Download latest predictions" button works

---

## 📞 Getting Help

1. **Streamlit Issues:** https://docs.streamlit.io
2. **Kaggle API Issues:** https://github.com/Kaggle/kaggle-api
3. **Python Help:** https://www.python.org/doc/

---

## 🛑 Stopping the App

Press `Ctrl+C` in the terminal where Streamlit is running, then close the browser tab.

---

**Last Updated:** 2026-11-29
