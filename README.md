# Alzheimer's MRI Classification - Streamlit App

This Streamlit application fetches and displays predictions from your Kaggle kernel without running the model locally.

## Features

- 🔄 Download predictions directly from your Kaggle kernel
- 📊 Display and analyze prediction results
- 📥 View detailed metrics and class distributions
- 📤 Export predictions as CSV or JSON
- ⚙️ Easy configuration through the sidebar

## Prerequisites

1. **Python 3.8+**
2. **Kaggle CLI** - Install with:
   ```bash
   pip install kaggle
   ```
3. **Kaggle Account** - Create one at [kaggle.com](https://www.kaggle.com)
4. **Kaggle API Token** - Download from your Kaggle account settings

## Setup

### Step 1: Install Kaggle CLI

```bash
pip install -r requirements.txt
```

### Step 2: Configure Kaggle Credentials

1. Go to https://www.kaggle.com/settings/account
2. Click "Create New API Token" 
3. This downloads `kaggle.json`
4. Place it in `~/.kaggle/kaggle.json`:

**Windows:**
```
C:\Users\YourUsername\.kaggle\kaggle.json
```

**macOS/Linux:**
```
~/.kaggle/kaggle.json
chmod 600 ~/.kaggle/kaggle.json
```

### Step 3: Verify Setup

Test your Kaggle CLI:
```bash
kaggle kernels output kothman72yahoocom/khaledmri-alzheimerclassification -p ./test_output
```

## Running the App

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## How It Works

1. **Configuration**: Set your Kaggle kernel username in the sidebar
2. **Download**: Click "Download latest predictions" to fetch output from your kernel
3. **View**: Automatically displays predictions, metrics, and visualizations
4. **Export**: Download results as CSV or JSON

## File Structure

```
KhaledMRI_alzheimerclassification/
├── app.py                      # Main Streamlit application
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── .streamlit/
│   └── config.toml            # Streamlit configuration
├── khaledmri-alzheimerclassification.ipynb  # Original notebook
└── kernel_output/             # Downloaded kernel outputs (auto-created)
    ├── predictions.csv        # Prediction results
    └── metadata.json          # Metadata and metrics
```

## Expected Kernel Output Format

Your Kaggle kernel should output predictions in one of these formats:

### CSV Format (Recommended)
```csv
image_id,prediction,confidence,class
1001,Mild Demented,0.95,1
1002,Non Demented,0.88,0
1003,Moderate Demented,0.92,2
```

### JSON Format
```json
[
  {"image_id": "1001", "prediction": "Mild Demented", "confidence": 0.95},
  {"image_id": "1002", "prediction": "Non Demented", "confidence": 0.88}
]
```

## Troubleshooting

### "Kaggle credentials not found"
- Ensure `kaggle.json` is in `~/.kaggle/`
- Check file permissions (should be readable)

### "Kaggle CLI not found"
```bash
pip install --upgrade kaggle
```

### "No prediction files found"
- Verify your kernel outputs CSV or JSON files
- Check the kernel slug in the sidebar settings
- Ensure your kernel has completed execution

### "Download timed out"
- Your kernel may be large or busy
- Try downloading again after waiting a few minutes
- Increase timeout in `app.py` if needed

## Customization

### Change Colors
Edit `.streamlit/config.toml`:
```toml
[theme]
primaryColor = "#YOUR_COLOR"
backgroundColor = "#FFFFFF"
```

### Modify Output Directory
Edit the sidebar default value in `app.py` or set via environment variable:
```bash
streamlit run app.py -- --output_dir ./my_outputs
```

## Performance Tips

- 🔄 Outputs are cached for 1 hour (modify `@st.cache_data(ttl=3600)` to change)
- 📊 Large datasets load faster with the cache
- 🔃 Clear cache with "C" key while app is running

## Support

- **Streamlit Docs**: https://docs.streamlit.io
- **Kaggle API Docs**: https://github.com/Kaggle/kaggle-api
- **Issue with kernel**: Check your Kaggle kernel for errors

## License

Your Alzheimer's MRI Classification project
