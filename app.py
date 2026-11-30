"""
Alzheimer's MRI Classification - Streamlit App
Uses Kaggle kernel output for predictions instead of running model locally.
"""

import streamlit as st
import pandas as pd
import numpy as np
import os
import subprocess
import json
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Configure page
st.set_page_config(
    page_title="Alzheimer's MRI Classification",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom styling
st.markdown("""
<style>
    .metric-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
    .prediction-box {
        background-color: #e8f4f8;
        padding: 15px;
        border-left: 5px solid #0066cc;
        border-radius: 5px;
    }
</style>
""", unsafe_allow_html=True)


@st.cache_resource
def load_kaggle_config():
    """Load and validate Kaggle credentials."""
    kaggle_dir = Path.home() / ".kaggle"
    kaggle_json = kaggle_dir / "kaggle.json"
    
    if not kaggle_json.exists():
        return False, "Kaggle credentials not found at ~/.kaggle/kaggle.json"
    
    try:
        with open(kaggle_json) as f:
            config = json.load(f)
        return True, "Kaggle credentials loaded successfully"
    except Exception as e:
        return False, f"Error loading Kaggle credentials: {str(e)}"


@st.cache_data(ttl=3600)
def download_kaggle_kernel_output(kernel_username, output_dir="./kernel_output"):
    """
    Download kernel output from Kaggle using the Kaggle API.
    
    Args:
        kernel_username: Kaggle kernel username in format "username/kernel-slug"
        output_dir: Directory to save outputs
    
    Returns:
        Tuple of (success: bool, message: str, output_path: str)
    """
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    try:
        # Run Kaggle API command
        cmd = [
            "kaggle",
            "kernels",
            "output",
            kernel_username,
            "-p",
            str(output_path)
        ]
        
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=300
        )
        
        if result.returncode != 0:
            return False, f"Kaggle API error: {result.stderr}", None
        
        return True, "Kernel output downloaded successfully", str(output_path)
    
    except subprocess.TimeoutExpired:
        return False, "Download timed out (5 minutes)", None
    except FileNotFoundError:
        return False, "Kaggle CLI not found. Install with: pip install kaggle", None
    except Exception as e:
        return False, f"Error downloading kernel output: {str(e)}", None


@st.cache_data
def load_predictions_from_output(output_dir):
    """
    Load prediction results from kernel output directory.
    
    Returns:
        Tuple of (predictions_df, metadata, success: bool, message: str)
    """
    output_path = Path(output_dir)
    
    # Look for prediction files
    csv_files = list(output_path.glob("*.csv"))
    json_files = list(output_path.glob("*.json"))
    
    if not csv_files and not json_files:
        return None, None, False, f"No prediction files found in {output_dir}"
    
    # Try to load CSV predictions
    if csv_files:
        try:
            # Sort by most recent
            latest_csv = sorted(csv_files, key=lambda x: x.stat().st_mtime, reverse=True)[0]
            df = pd.read_csv(latest_csv)
            
            # Load metadata if available
            metadata = {}
            if json_files:
                latest_json = sorted(json_files, key=lambda x: x.stat().st_mtime, reverse=True)[0]
                with open(latest_json) as f:
                    metadata = json.load(f)
            
            return df, metadata, True, f"Loaded predictions from {latest_csv.name}"
        
        except Exception as e:
            return None, None, False, f"Error loading CSV: {str(e)}"
    
    return None, None, False, "Could not load any prediction data"


def display_predictions(predictions_df, metadata):
    """Display prediction results in Streamlit."""
    st.subheader("📊 Prediction Results")
    
    # Display metadata if available
    if metadata:
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric(
                "Model Accuracy",
                f"{metadata.get('accuracy', 'N/A'):.2%}" if isinstance(metadata.get('accuracy'), (int, float)) else "N/A"
            )
        with col2:
            st.metric(
                "Total Predictions",
                metadata.get('total_samples', len(predictions_df))
            )
        with col3:
            st.metric(
                "Generated",
                metadata.get('timestamp', 'N/A')
            )
    
    # Display predictions table
    st.write("**Detailed Predictions:**")
    st.dataframe(predictions_df, use_container_width=True)
    
    # Display class distribution if prediction column exists
    if 'prediction' in predictions_df.columns or 'class' in predictions_df.columns:
        pred_col = 'prediction' if 'prediction' in predictions_df.columns else 'class'
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**Class Distribution:**")
            class_dist = predictions_df[pred_col].value_counts()
            st.bar_chart(class_dist)
        
        with col2:
            st.write("**Prediction Summary:**")
            summary = predictions_df[pred_col].value_counts().to_frame()
            st.dataframe(summary, use_container_width=True)


def main():
    """Main application flow."""
    # Sidebar
    with st.sidebar:
        st.title("⚙️ Configuration")
        
        st.subheader("Kaggle Kernel Settings")
        kernel_username = st.text_input(
            "Kaggle kernel username",
            value=os.getenv("KAGGLE_KERNEL", "kothman72yahoocom/khaledmri-alzheimerclassification"),
            help="Format: username/kernel-slug"
        )
        
        output_dir = st.text_input(
            "Output directory",
            value=os.getenv("OUTPUT_DIR", "./kernel_output"),
            help="Where to save downloaded kernel outputs"
        )
        
        st.divider()
        st.subheader("ℹ️ About")
        st.markdown("""
        This app uses predictions from your Kaggle kernel instead of running 
        the model locally. 
        
        **Requirements:**
        - Kaggle CLI installed: `pip install kaggle`
        - Kaggle credentials at `~/.kaggle/kaggle.json`
        """)
    
    # Main content
    st.title("🧠 Alzheimer's MRI Classification")
    st.markdown("Using Kaggle kernel output for predictions")
    
    # Check Kaggle credentials
    creds_ok, creds_msg = load_kaggle_config()
    if not creds_ok:
        st.warning(f"⚠️ {creds_msg}")
        st.info("""
        **Setup Instructions:**
        1. Install Kaggle CLI: `pip install kaggle`
        2. Download your API token from https://www.kaggle.com/settings/account
        3. Save it to `~/.kaggle/kaggle.json`
        4. Set permissions: `chmod 600 ~/.kaggle/kaggle.json` (Linux/Mac)
        """)
        return
    
    # Download kernel output
    st.subheader("📥 Download Kernel Output")
    
    if st.button("🔄 Download latest predictions", type="primary"):
        with st.spinner("Downloading from Kaggle..."):
            success, message, output_path = download_kaggle_kernel_output(
                kernel_username,
                output_dir
            )
            
            if success:
                st.success(f"✅ {message}")
                st.info(f"Output saved to: `{output_path}`")
            else:
                st.error(f"❌ {message}")
                return
    
    # Load and display predictions
    try:
        predictions_df, metadata, load_success, load_message = load_predictions_from_output(output_dir)
        
        if load_success and predictions_df is not None:
            st.success(f"✅ {load_message}")
            display_predictions(predictions_df, metadata)
            
            # Export options
            st.divider()
            st.subheader("📤 Export Results")
            
            col1, col2 = st.columns(2)
            
            with col1:
                csv = predictions_df.to_csv(index=False)
                st.download_button(
                    label="Download as CSV",
                    data=csv,
                    file_name=f"predictions_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                    mime="text/csv",
                    width="stretch"
                )
            
            with col2:
                json_data = predictions_df.to_json(orient='records')
                st.download_button(
                    label="Download as JSON",
                    data=json_data,
                    file_name=f"predictions_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                    mime="application/json",
                    width="stretch"
                )
        
        else:
            st.info(f"ℹ️ {load_message}")
            st.markdown("""
            **Next steps:**
            1. Click the **Download latest predictions** button above
            2. Wait for the kernel output to download
            3. Predictions will appear here automatically
            """)
    
    except Exception as e:
        st.error(f"Error loading predictions: {str(e)}")


if __name__ == "__main__":
    main()
