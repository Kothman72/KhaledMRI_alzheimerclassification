# 🚀 Quick Command Reference

## Your Kaggle Kernel

```
kothman72yahoocom/alzheimer-classification
```

---

## Download Kernel Output

```bash
kaggle kernels output kothman72yahoocom/alzheimer-classification -p ./kernel_output
```

---

## Run Streamlit App

```powershell
# Windows PowerShell
py -3 -m streamlit run app.py --server.headless=false
```

```bash
# macOS/Linux
python3 -m streamlit run app.py --server.headless=false
```

---

## Alternative Launchers

```powershell
# Windows Batch
run.bat
```

```bash
# Bash
bash run.sh
```

```powershell
# Python launcher (reliable)
py -3 launch_app.py
```

---

## Environment Setup

### Local (.env)
```
KAGGLE_USERNAME=your_username
KAGGLE_KEY=your_api_key
KAGGLE_KERNEL=kothman72yahoocom/alzheimer-classification
OUTPUT_DIR=./kernel_output
STREAMLIT_SERVER_PORT=8503
```

### Cloud (secrets.toml)
```toml
KAGGLE_USERNAME = "your_username"
KAGGLE_KEY = "your_api_key"
KAGGLE_KERNEL = "kothman72yahoocom/alzheimer-classification"
OUTPUT_DIR = "./kernel_output"
STREAMLIT_SERVER_PORT = 8503
```

---

## Verify Setup

```bash
# Test Kaggle CLI
kaggle kernels output kothman72yahoocom/alzheimer-classification -p ./test

# If successful, should see files downloaded
```

---

## Open App

After running `streamlit run app.py`:

```
Local URL: http://localhost:8503
```

---

## Deploy to Cloud

1. Go to https://share.streamlit.io
2. Click "New app"
3. Select your GitHub repository
4. Add secrets (username, API key)
5. Deploy!

---

## Important Directories

```
~/.kaggle/kaggle.json          ← Your Kaggle credentials
./kernel_output/               ← Downloaded predictions
./.env                         ← Local credentials (not in GitHub)
./.streamlit/secrets.toml      ← Cloud credentials template
```

---

## File Locations

```
Windows:    C:\Users\YourName\.kaggle\kaggle.json
macOS:      ~/.kaggle/kaggle.json
Linux:      ~/.kaggle/kaggle.json
```

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| **streamlit.exe blocked** | Use: `py -3 -m streamlit run app.py` |
| **Kaggle credentials not found** | Ensure `~/.kaggle/kaggle.json` exists |
| **Import errors** | Run: `pip install -r requirements.txt` |
| **Port already in use** | Use: `--server.port 8502` |
| **Kernel not found** | Check kernel name: `kothman72yahoocom/alzheimer-classification` |

---

## Important Links

- **Kaggle Settings:** https://www.kaggle.com/settings/account
- **Streamlit Cloud:** https://share.streamlit.io
- **GitHub Repo:** https://github.com/Kothman72/KhaledMRI_alzheimerclassification
- **Streamlit Docs:** https://docs.streamlit.io

---

## Full Documentation

For detailed guides, see:
- `00_START_HERE.md` - Quick overview
- `QUICKSTART.md` - Visual setup guide
- `SETUP.md` - Detailed instructions
- `ENV_SETUP.md` - Environment configuration
- `PROJECT_STATUS.md` - Complete project guide

---

**Everything is configured and ready to use!** ✅
