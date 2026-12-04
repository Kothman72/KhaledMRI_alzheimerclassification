"""
Alzheimer's MRI Classification - Streamlit App
Upload an MRI image and get the model's prediction.
The model is downloaded from the Kaggle notebook output on first run (see kaggle_config.py).
"""

import os

import numpy as np
import pandas as pd
import streamlit as st
from dotenv import load_dotenv
from PIL import Image

load_dotenv()

# On Streamlit Community Cloud, credentials come from the app's Secrets settings.
for _key in ("KAGGLE_USERNAME", "KAGGLE_KEY"):
    try:
        for _name in (_key, _key.lower()):
            if _name in st.secrets:
                os.environ[_key] = str(st.secrets[_name])
                break
    except Exception:
        pass

from kaggle_config import CLASS_NAMES, IMG_SIZE, get_model_path  # noqa: E402

st.set_page_config(
    page_title="Alzheimer's MRI Classification",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Custom CSS for enhanced UI
st.markdown("""
    <style>
        /* No sidebar: the app is just upload -> prediction */
        [data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"],
        [data-testid="collapsedControl"] {
            display: none;
        }

        /* Main styling */
        .main {
            padding: 2rem;
        }
        
        /* Header styling */
        h1 {
            color: #0066cc;
            text-align: center;
            padding: 1rem 0;
            border-bottom: 3px solid #0066cc;
            margin-bottom: 2rem;
        }
        
        h2 {
            color: #0066cc;
            margin-top: 2rem;
            padding-top: 1rem;
        }
        
        /* Card styling */
        .prediction-card {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 2rem;
            border-radius: 10px;
            text-align: center;
            margin: 1rem 0;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        }
        
        .prediction-card-high {
            background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
        }
        
        .prediction-card-medium {
            background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        }
        
        .prediction-card-low {
            background: linear-gradient(135deg, #fa709a 0%, #fee140 100%);
        }
        
        .metric-box {
            background-color: #f0f2f6;
            padding: 1.5rem;
            border-radius: 8px;
            margin: 1rem 0;
            border-left: 4px solid #0066cc;
        }
        
        .info-box {
            background-color: #e3f2fd;
            border-left: 4px solid #2196F3;
            padding: 1rem;
            border-radius: 5px;
            margin: 1rem 0;
        }
        
        .warning-box {
            background-color: #fff3e0;
            border-left: 4px solid #ff9800;
            padding: 1rem;
            border-radius: 5px;
            margin: 1rem 0;
        }
        
        /* Button styling */
        .stButton > button {
            background-color: #0066cc;
            color: white;
            border-radius: 5px;
            padding: 0.75rem 2rem;
            font-weight: bold;
            width: 100%;
        }
        
        .stButton > button:hover {
            background-color: #0052a3;
        }
        
        /* Chart styling */
        .chart-container {
            background-color: #f8f9fa;
            padding: 1.5rem;
            border-radius: 8px;
            margin: 1.5rem 0;
        }
        
        /* Disclaimer */
        .disclaimer {
            font-size: 0.85rem;
            color: #666;
            font-style: italic;
            padding: 1rem;
            border-top: 1px solid #ddd;
            margin-top: 2rem;
        }
    </style>
""", unsafe_allow_html=True)


@st.cache_resource(show_spinner="⏳ Loading model (first run downloads it from Kaggle)...")
def load_model_once():
    import tensorflow as tf  # noqa: F401  (Keras 3 runs on the TensorFlow backend)
    from keras.models import load_model

    return load_model(get_model_path(), compile=False)


def preprocess(image):
    image = image.convert("RGB").resize(IMG_SIZE)
    return np.asarray(image, dtype=np.float32)[np.newaxis] / 255.0


def get_severity_label(confidence):
    """Return severity label and color based on confidence."""
    if confidence >= 0.85:
        return "🔴 High Confidence", "High"
    elif confidence >= 0.70:
        return "🟡 Moderate Confidence", "Medium"
    else:
        return "🟢 Low Confidence", "Low"


def get_class_description(class_name):
    """Return clinical description for each dementia class."""
    descriptions = {
        "MildDemented": "Mild cognitive decline with noticeable memory loss and difficulty with complex tasks.",
        "ModerateDemented": "Moderate cognitive decline with increased confusion and behavioral changes.",
        "NonDemented": "No significant dementia indicators. Brain MRI appears normal.",
        "VeryMildDemented": "Very mild cognitive decline, often difficult to detect without clinical assessment.",
    }
    return descriptions.get(class_name, "Unknown classification")


def main():
    # Header
    st.markdown("<h1>🧠 Alzheimer's MRI Classification System</h1>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown("""
        **Advanced Brain MRI Analysis using Deep Learning**
        
        This AI-powered system analyzes brain MRI scans to identify dementia indicators.
        Upload an MRI image to get an instant prediction and confidence score.
        """)
    
    with col2:
        st.info("📊 **Model Info**\n- Architecture: CNN\n- Input: 128×128 RGB\n- Classes: 4")
    
    # Main content
    st.markdown("<h2>Upload MRI Image</h2>", unsafe_allow_html=True)
    
    uploaded = st.file_uploader("Select an MRI image (JPG, PNG)", type=["jpg", "jpeg", "png"])
    
    if uploaded is None:
        st.markdown("""
        <div class="info-box">
        <strong>📌 How to use:</strong>
        <ol>
            <li>Upload a brain MRI scan image (JPEG or PNG format)</li>
            <li>The model will analyze the image in real-time</li>
            <li>View the prediction and confidence score</li>
            <li>See detailed classification breakdown</li>
        </ol>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="warning-box">
        <strong>⚠️ Important Disclaimer:</strong><br>
        This tool is for educational and research purposes only. 
        It should NOT be used for medical diagnosis without professional review.
        Always consult qualified healthcare professionals.
        </div>
        """, unsafe_allow_html=True)
        return

    # Display uploaded image
    image = Image.open(uploaded)
    
    col1, col2 = st.columns([1, 1])
    with col1:
        st.markdown("<h3>Uploaded MRI Image</h3>", unsafe_allow_html=True)
        st.image(image, width="stretch", caption=uploaded.name)
    
    with col2:
        st.markdown("<h3>Analysis Results</h3>", unsafe_allow_html=True)
        
        try:
            model = load_model_once()
        except Exception as e:
            st.error(f"❌ Could not load the model: {e}")
            st.info("Make sure your Kaggle credentials are properly configured.")
            return

        # Get prediction
        probabilities = model.predict(preprocess(image), verbose=0)[0]
        best_idx = int(np.argmax(probabilities))
        best_class = CLASS_NAMES[best_idx]
        best_confidence = probabilities[best_idx]
        
        # Display main prediction
        severity_label, severity_type = get_severity_label(best_confidence)
        
        card_class = "prediction-card "
        if severity_type == "High":
            card_class += "prediction-card-high"
        elif severity_type == "Medium":
            card_class += "prediction-card-medium"
        else:
            card_class += "prediction-card-low"
        
        st.markdown(f"""
        <div class="{card_class}">
            <h2 style="margin: 0; font-size: 2rem;">{best_class}</h2>
            <p style="margin: 0.5rem 0 0 0; font-size: 1.3rem;">{best_confidence:.1%} Confidence</p>
            <p style="margin: 0.5rem 0 0 0; font-size: 0.9rem;">{severity_label}</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Class description
        st.markdown(f"""
        <div class="metric-box">
            <strong>📋 Classification Details:</strong><br>
            {get_class_description(best_class)}
        </div>
        """, unsafe_allow_html=True)
    
    # Detailed probability breakdown
    st.markdown("<h2>Probability Breakdown</h2>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Create visualization
        prob_df = pd.DataFrame({"Probability": [float(p) for p in probabilities]}, index=CLASS_NAMES)
        st.bar_chart(prob_df)
    
    with col2:
        st.markdown("<strong>Score Summary:</strong>")
        for name, prob in zip(CLASS_NAMES, probabilities):
            bar_length = int(prob * 20)
            bar = "█" * bar_length + "░" * (20 - bar_length)
            st.text(f"{name}\n{bar} {prob:.1%}\n")
    
    # Additional metrics
    st.markdown("<h2>Analysis Metrics</h2>", unsafe_allow_html=True)
    
    metric_col1, metric_col2, metric_col3, metric_col4 = st.columns(4)
    
    with metric_col1:
        st.metric("Top Prediction", best_class, f"{best_confidence:.1%}")
    
    with metric_col2:
        runner_up_idx = np.argsort(probabilities)[-2]
        st.metric("Runner-up", CLASS_NAMES[runner_up_idx], f"{probabilities[runner_up_idx]:.1%}")
    
    with metric_col3:
        confidence_gap = best_confidence - np.sort(probabilities)[-2]
        st.metric("Confidence Gap", f"{confidence_gap:.1%}", "High" if confidence_gap > 0.2 else "Low")
    
    with metric_col4:
        entropy = -np.sum(probabilities * np.log(probabilities + 1e-10))
        st.metric("Model Uncertainty", f"{entropy:.2f}", "Low" if entropy < 1.0 else "High")
    
    # Export options
    st.markdown("<h2>Export Results</h2>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Prepare CSV export
        csv_data = f"""Prediction Analysis Report
MRI Filename: {uploaded.name}
========================================

PRIMARY PREDICTION:
Class: {best_class}
Confidence: {best_confidence:.1%}

ALL CLASS PROBABILITIES:
{chr(10).join([f'{name}: {p:.2%}' for name, p in zip(CLASS_NAMES, probabilities)])}

MODEL METRICS:
Confidence Gap: {confidence_gap:.2%}
Entropy: {entropy:.2f}
========================================
"""
        st.download_button(
            label="📥 Download Report (TXT)",
            data=csv_data,
            file_name=f"mri_analysis_{uploaded.name.rsplit('.', 1)[0]}.txt",
            mime="text/plain",
        )
    
    with col2:
        # Prepare JSON export
        json_data = {
            "filename": uploaded.name,
            "prediction": best_class,
            "confidence": float(best_confidence),
            "probabilities": {name: float(p) for name, p in zip(CLASS_NAMES, probabilities)},
            "metrics": {
                "confidence_gap": float(confidence_gap),
                "entropy": float(entropy)
            }
        }
        import json
        st.download_button(
            label="📥 Download Report (JSON)",
            data=json.dumps(json_data, indent=2),
            file_name=f"mri_analysis_{uploaded.name.rsplit('.', 1)[0]}.json",
            mime="application/json",
        )
    
    # Disclaimer
    st.markdown("""
    <div class="disclaimer">
    ⚠️ <strong>Medical Disclaimer:</strong> This AI model is a research tool for educational purposes only. 
    It is NOT intended for clinical diagnosis or treatment decisions. All results should be reviewed and validated 
    by qualified medical professionals. The accuracy of predictions depends on image quality and may not be 100% reliable.
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
