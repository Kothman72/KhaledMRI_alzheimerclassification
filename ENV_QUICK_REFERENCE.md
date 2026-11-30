# ⚡ Environment Setup Quick Reference

## 🏃 Quick Start (5 minutes)

### **Local Setup**
```bash
# 1. Edit .env with your Kaggle credentials
nano .env

# 2. Install dependency
pip install python-dotenv

# 3. Run app
py -3 -m streamlit run app.py --server.headless=false
```

### **Streamlit Cloud Setup**
```
1. Deploy app at https://share.streamlit.io
2. Click Settings ⚙️
3. Click Secrets
4. Paste credentials in TOML format
5. Click Save
6. Done! ✅
```

---

## 📝 .env Template

```bash
KAGGLE_USERNAME=your_username
KAGGLE_KEY=your_api_key
STREAMLIT_SERVER_PORT=8503
STREAMLIT_SERVER_HEADLESS=false
KAGGLE_KERNEL=kothman72yahoocom/khaledmri-alzheimerclassification
OUTPUT_DIR=./kernel_output
```

---

## 🔐 Streamlit Secrets (secrets.toml)

```toml
kaggle_username = "your_username"
kaggle_key = "your_api_key"
kaggle_kernel = "kothman72yahoocom/khaledmri-alzheimerclassification"
output_dir = "./kernel_output"
```

---

## 🔑 Get Kaggle Credentials

1. https://www.kaggle.com/settings/account
2. "API" section → "Create New API Token"
3. Opens `kaggle.json` with username & key

---

## ✅ Files

- `.env` - Local development (keep secret!)
- `.env.example` - Template in GitHub
- `.streamlit/secrets.toml` - Cloud secrets (not in GitHub)
- `.gitignore` - Protects them

---

## 🚀 Deploy to Streamlit Cloud

1. Push to GitHub (done!)
2. https://share.streamlit.io → "New app"
3. Select: Kothman72/KhaledMRI_alzheimerclassification
4. Settings → Secrets → Paste credentials
5. Save → Auto-deploy ✅

---

## 🧪 Test Locally

```bash
py -3 -m streamlit run app.py --server.headless=false
```

If Kaggle credentials are set:
- ✅ App starts without warning
- ✅ You can download predictions

---

## 📚 Full Guide

See: **ENV_SETUP.md**
