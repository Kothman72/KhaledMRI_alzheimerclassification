# 🔐 Environment Variables Setup Guide

## Overview

This guide explains how to set up environment variables for the Alzheimer's MRI Classification app.

**Two scenarios:**
1. **Local Development** - Using `.env` file
2. **Streamlit Cloud** - Using Streamlit dashboard

---

## 📋 What Environment Variables Are

Environment variables are secret settings stored outside your code:
- 🔑 **Kaggle API credentials**
- ⚙️ **Configuration settings**
- 🌐 **Deployment-specific options**

They keep secrets out of GitHub! ✅

---

## 🏠 Local Development Setup

### **Step 1: Get Your Kaggle Credentials**

1. Go to: https://www.kaggle.com/settings/account
2. Scroll to **"API"** section
3. Click **"Create New API Token"**
4. This downloads `kaggle.json` with:
   - `username`
   - `key` (API token)

### **Step 2: Edit `.env` File**

Open `.env` in your project folder and fill in:

```bash
# Replace with YOUR credentials
KAGGLE_USERNAME=your_kaggle_username
KAGGLE_KEY=your_kaggle_api_key

# Keep these as default
STREAMLIT_SERVER_PORT=8503
STREAMLIT_SERVER_HEADLESS=false
STREAMLIT_LOGGER_LEVEL=info
KAGGLE_KERNEL=kothman72yahoocom/khaledmri-alzheimerclassification
OUTPUT_DIR=./kernel_output
```

**Example:**
```bash
KAGGLE_USERNAME=john_doe
KAGGLE_KEY=a1b2c3d4e5f6g7h8i9j0
```

### **Step 3: Save and Run**

```powershell
# Install dependencies (if not done)
py -3 -m pip install -r requirements.txt

# Run the app
py -3 -m streamlit run app.py --server.headless=false
```

The app will automatically load variables from `.env`! ✅

---

## ☁️ Streamlit Cloud Deployment

### **Step 1: Push Code to GitHub**

Already done! ✅

```powershell
git status  # Should show nothing to commit
```

### **Step 2: Create Streamlit Cloud App**

1. Go to: https://share.streamlit.io
2. Click: **"New app"**
3. Enter:
   - Repository: `Kothman72/KhaledMRI_alzheimerclassification`
   - Branch: `main`
   - Main file: `app.py`
4. Click: **"Deploy"**

### **Step 3: Add Secrets to Streamlit Cloud**

**Once deployed:**

1. Click your app's **"Settings"** ⚙️
2. Click **"Secrets"** tab
3. Add this content (copy-paste):

```toml
kaggle_username = "your_kaggle_username"
kaggle_key = "your_actual_kaggle_api_key"
kaggle_kernel = "kothman72yahoocom/khaledmri-alzheimerclassification"
output_dir = "./kernel_output"
```

4. Click **"Save"**
5. App auto-restarts with secrets loaded! ✅

---

## 📁 File Structure

```
Project Root/
├── .env                 ← Local development (NOT in GitHub)
├── .env.example         ← Template (in GitHub, shows what's needed)
├── .streamlit/
│   ├── config.toml      ← Public configuration
│   └── secrets.toml     ← Local secrets (NOT in GitHub)
├── .gitignore           ← Protects .env and secrets
└── app.py               ← Loads from .env or st.secrets
```

---

## 🔒 Security Checklist

### **Local (.env)**
- ✅ Never commit `.env` to GitHub
- ✅ Keep on your machine only
- ✅ Each developer has their own `.env`
- ✅ `.gitignore` prevents accidental commit

### **Streamlit Cloud (secrets.toml)**
- ✅ Add through dashboard (not in repo)
- ✅ Encrypted by Streamlit
- ✅ Not visible in GitHub
- ✅ Available to all app instances

### **What NOT to Do**
- ❌ Never hardcode credentials in app.py
- ❌ Never commit .env to GitHub
- ❌ Never share kaggle.json files
- ❌ Never paste secrets in comments

---

## 🧪 Test Your Setup

### **Locally**

```powershell
# Check if .env is loaded
py -3 -c "from dotenv import load_dotenv; import os; load_dotenv(); print(os.getenv('KAGGLE_USERNAME'))"

# Should print your username
```

### **On Streamlit Cloud**

App will show:
- ✅ **Green checkmark** = Credentials found
- ⚠️ **Yellow warning** = Credentials not set up yet

---

## 📝 Environment Variables Reference

| Variable | Local | Cloud | Purpose |
|----------|-------|-------|---------|
| `KAGGLE_USERNAME` | .env | secrets.toml | Kaggle account username |
| `KAGGLE_KEY` | .env | secrets.toml | Kaggle API key/token |
| `KAGGLE_KERNEL` | .env | secrets.toml | Kernel slug to download from |
| `OUTPUT_DIR` | .env | secrets.toml | Where to save predictions |
| `STREAMLIT_SERVER_PORT` | .env | (auto) | Local server port |
| `STREAMLIT_SERVER_HEADLESS` | .env | (auto) | Browser auto-open |
| `STREAMLIT_LOGGER_LEVEL` | .env | (auto) | Log verbosity |

---

## 🔄 Updating Credentials

### **Local**
1. Edit `.env`
2. Save
3. Restart app (Ctrl+C, then run again)

### **Streamlit Cloud**
1. Go to app settings
2. Click "Secrets"
3. Update the TOML
4. Click "Save"
5. App auto-restarts

---

## 📞 Troubleshooting

### "Module not found: dotenv"
```powershell
py -3 -m pip install python-dotenv
```

### "Credentials not found (warning on sidebar)"
- **Local:** Add to `.env` and restart app
- **Cloud:** Add to Streamlit dashboard "Secrets"

### ".env file not found"
```powershell
# Copy template
Copy-Item .env.example .env
# Then edit it with your credentials
```

### Variables not loading
```powershell
# Check .env location (should be in project root)
Test-Path ".\.env"

# Verify format
Get-Content .env
```

---

## 🎯 Summary

| Task | Local | Cloud |
|------|-------|-------|
| **Create file** | Edit `.env` | (automatic) |
| **Add credentials** | Copy-paste values | Copy-paste in dashboard |
| **Protect from GitHub** | `.gitignore` does it | Streamlit handles it |
| **Test** | Run app locally | View app online |
| **Update** | Edit `.env` + restart | Edit secrets + "Save" |

---

## ✅ You're Ready!

Your app now:
- ✅ Loads credentials safely
- ✅ Protects secrets from GitHub
- ✅ Works locally and on cloud
- ✅ Supports team development
- ✅ Scales to production

---

**Next Step:** 
1. Fill in your Kaggle credentials in `.env`
2. Test locally: `py -3 -m streamlit run app.py`
3. Deploy to Streamlit Cloud
4. Add secrets through Streamlit dashboard

**Happy deploying! 🚀**
