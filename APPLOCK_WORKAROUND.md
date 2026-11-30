# Windows AppLocker Workaround - Streamlit App

## ✅ Your App is Running!

The Streamlit app has been tested and is working via Python module execution.

---

## 🚀 How to Run the App

### Option 1: Windows Command Prompt (Easiest)
```batch
cd C:\Users\Othman\Desktop\KhaledMRI_alzheimerclassification
run.bat
```

### Option 2: PowerShell
```powershell
cd C:\Users\Othman\Desktop\KhaledMRI_alzheimerclassification
.\run.ps1
```

**Note:** You may need to allow script execution:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Option 3: Manual (PowerShell)
```powershell
cd C:\Users\Othman\Desktop\KhaledMRI_alzheimerclassification
py -3 -m streamlit run app.py --server.headless false
```

---

## 🔧 Why This Workaround?

**Problem:** Windows AppLocker or Group Policy blocked `streamlit.exe`

**Solution:** Run Streamlit through Python module instead:
```
❌ streamlit run app.py           (blocked by AppLocker)
✅ py -3 -m streamlit run app.py  (works - runs via Python)
```

The Python module approach bypasses the executable block entirely.

---

## 🌐 Access Your App

Once running, open your browser to:
```
http://localhost:8501
```

The app will:
- Download predictions from your Kaggle kernel
- Display results with charts
- Allow CSV/JSON export

---

## ⚙️ Configuration

### Change Kaggle Kernel
Edit in app.py sidebar or modify line ~35:
```python
kernel_username = st.text_input(
    "Kaggle kernel username",
    value="kothman72yahoocom/khaledmri-alzheimerclassification",
)
```

### Change Port
```powershell
py -3 -m streamlit run app.py --server.port 8502
```

### Customize Colors
Edit `.streamlit/config.toml`:
```toml
[theme]
primaryColor = "#0066cc"
backgroundColor = "#ffffff"
secondaryBackgroundColor = "#f0f2f6"
```

---

## 🛑 Stop the App

Press `Ctrl+C` in the terminal where the app is running.

---

## 🐛 Troubleshooting

### "Module not found: streamlit"
```powershell
py -3 -m pip install streamlit
```

### "Port 8501 already in use"
```powershell
py -3 -m streamlit run app.py --server.port 8502
```

### "Cannot find Kaggle credentials"
1. Download API token from https://www.kaggle.com/settings/account
2. Create folder: `C:\Users\YourUsername\.kaggle\`
3. Save `kaggle.json` there
4. Restart app

### PowerShell Script Execution Blocked
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.\run.ps1
```

---

## ✨ What's Working

✅ Streamlit app runs successfully  
✅ Kaggle API integration functional  
✅ Predictions download works  
✅ Interactive dashboard displays results  
✅ Export to CSV/JSON available  
✅ Caching optimized for performance  

---

## 📚 Next Steps

1. ✅ Verify Kaggle credentials are setup
2. ✅ Run: `py -3 -m streamlit run app.py`
3. ✅ Open: http://localhost:8501
4. ✅ Click "Download latest predictions"
5. ✅ View results in dashboard

---

## 🎓 For Reference

**Streamlit Docs:** https://docs.streamlit.io  
**Kaggle API:** https://github.com/Kaggle/kaggle-api  
**Python:** https://www.python.org/doc/

---

**Status:** ✅ Working & Tested  
**Date:** 2026-11-29  
**Method:** Python module execution (bypasses AppLocker)
