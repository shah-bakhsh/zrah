"""
dashboard.py
Streamlit dashboard for Zrah: Advanced Phishing Detection.
Features: risk gauge, feature breakdown, batch scanning, scan history.
"""

import streamlit as st
import joblib
import numpy as np
import pandas as pd
from datetime import datetime
from feature_engineering import extract_features_from_url
import os
import base64
from PIL import Image

def get_image_base64(image_path):
    try:
        with open(image_path, "rb") as img_file:
            return base64.b64encode(img_file.read()).decode()
    except Exception as e:
        return ""

logo_base64 = get_image_base64("logo.jpg")


# ---- Page Config ----
st.set_page_config(
    page_title="Zrah",
    page_icon=Image.open("logo.jpg"),
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---- Custom CSS for Premium Zrah Look ----
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;700&display=swap');
    
    /* Base styling */
    .stApp {
        font-family: 'Outfit', sans-serif;
        background-color: #0b0f19;
        color: #e2e8f0;
    }
    
    /* Typography */
    h1, h2, h3, h4, h5, h6 {
        font-family: 'Outfit', sans-serif;
    }
    
    /* Title Gradient */
    .zrah-title {
        text-align: center;
        background: linear-gradient(135deg, #00d2ff 0%, #3a7bd5 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 3.5rem;
        font-weight: 800;
        letter-spacing: -0.05em;
        margin-bottom: 0.2rem;
        text-transform: uppercase;
        animation: glow 2s ease-in-out infinite alternate;
    }
    
    @keyframes glow {
        from { text-shadow: 0 0 10px rgba(0, 210, 255, 0.2); }
        to { text-shadow: 0 0 20px rgba(0, 210, 255, 0.6); }
    }
    
    .zrah-subtitle {
        text-align: center;
        color: #94a3b8;
        font-size: 1.2rem;
        font-weight: 300;
        margin-bottom: 3rem;
        letter-spacing: 0.05em;
    }
    
    /* Risk Banners - Glassmorphism */
    .risk-banner {
        padding: 1.5rem;
        border-radius: 16px;
        text-align: center;
        font-size: 1.4rem;
        font-weight: 600;
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        margin-bottom: 2rem;
        transition: transform 0.3s ease;
    }
    .risk-banner:hover {
        transform: translateY(-2px);
    }
    
    .risk-critical {
        background: rgba(220, 38, 38, 0.15);
        color: #fca5a5;
        border-color: rgba(220, 38, 38, 0.3);
        box-shadow: 0 8px 32px rgba(220, 38, 38, 0.2);
    }
    
    .risk-high {
        background: rgba(234, 88, 12, 0.15);
        color: #fdba74;
        border-color: rgba(234, 88, 12, 0.3);
        box-shadow: 0 8px 32px rgba(234, 88, 12, 0.2);
    }
    
    .risk-medium {
        background: rgba(245, 158, 11, 0.15);
        color: #fcd34d;
        border-color: rgba(245, 158, 11, 0.3);
        box-shadow: 0 8px 32px rgba(245, 158, 11, 0.2);
    }
    
    .risk-low {
        background: rgba(37, 99, 235, 0.15);
        color: #93c5fd;
        border-color: rgba(37, 99, 235, 0.3);
        box-shadow: 0 8px 32px rgba(37, 99, 235, 0.2);
    }
    
    .risk-safe {
        background: rgba(22, 163, 74, 0.15);
        color: #86efac;
        border-color: rgba(22, 163, 74, 0.3);
        box-shadow: 0 8px 32px rgba(22, 163, 74, 0.2);
    }
    
    /* Metric Cards */
    .metric-card {
        background: rgba(15, 23, 42, 0.6);
        border: 1px solid rgba(56, 189, 248, 0.2);
        padding: 1.5rem;
        border-radius: 16px;
        text-align: center;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.2);
        backdrop-filter: blur(12px);
        transition: all 0.3s ease;
    }
    
    .metric-card:hover {
        border-color: rgba(56, 189, 248, 0.6);
        box-shadow: 0 8px 30px rgba(56, 189, 248, 0.15);
        transform: translateY(-5px);
    }
    
    .metric-card h3 {
        color: #7dd3fc;
        font-size: 0.9rem;
        font-weight: 500;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin: 0;
    }
    
    .metric-card p {
        color: #ffffff;
        font-family: 'JetBrains Mono', monospace;
        font-size: 1.8rem;
        font-weight: 700;
        margin: 0.5rem 0 0 0;
    }
    
    /* Inputs & Buttons */
    .stTextInput > div > div > input {
        background-color: rgba(15, 23, 42, 0.8) !important;
        border: 1px solid rgba(56, 189, 248, 0.3) !important;
        color: #fff !important;
        border-radius: 8px !important;
        padding: 0.75rem 1rem !important;
        font-family: 'JetBrains Mono', monospace;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #38bdf8 !important;
        box-shadow: 0 0 0 2px rgba(56, 189, 248, 0.2) !important;
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #0284c7 0%, #0369a1 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
        letter-spacing: 0.05em;
        transition: all 0.3s ease !important;
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, #0369a1 0%, #075985 100%) !important;
        box-shadow: 0 4px 15px rgba(2, 132, 199, 0.4) !important;
        transform: translateY(-1px) !important;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 1rem;
        background-color: transparent;
    }
    
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px 8px 0 0;
        padding: 12px 24px;
        background-color: rgba(15, 23, 42, 0.4);
        border: 1px solid transparent;
        color: #94a3b8;
        font-weight: 500;
        transition: all 0.2s;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: rgba(15, 23, 42, 0.8) !important;
        border-top: 2px solid #38bdf8 !important;
        color: #38bdf8 !important;
    }
    
    /* Dataframes */
    .stDataFrame {
        background-color: rgba(15, 23, 42, 0.6);
        border-radius: 12px;
        padding: 1rem;
        border: 1px solid rgba(56, 189, 248, 0.1);
    }
    
    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #080c14;
        border-right: 1px solid rgba(56, 189, 248, 0.1);
    }
    
    .sidebar-brand-container {
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        padding: 1.5rem 0;
        border-bottom: 1px solid rgba(56, 189, 248, 0.15);
        margin-bottom: 1.5rem;
    }
    
    .sidebar-logo {
        width: 140px;
        height: auto;
        border-radius: 12px;
        object-fit: contain;
    }
    
    .sidebar-brand-text {
        color: #00d2ff;
        font-size: 1.8rem;
        font-weight: 800;
        letter-spacing: 0.05em;
        margin-top: 15px;
        margin-bottom: 0;
    }
    
    .sidebar-section-title {
        color: #38bdf8;
        font-weight: 600;
        text-transform: uppercase;
        font-size: 0.85rem;
        letter-spacing: 0.1em;
        margin-top: 1.5rem;
        margin-bottom: 0.5rem;
        border-bottom: 1px solid rgba(56, 189, 248, 0.2);
        padding-bottom: 0.5rem;
    }
</style>
""", unsafe_allow_html=True)


# ---- Load Model ----
@st.cache_resource
def load_model():
    """Load model and vectorizer (cached)."""
    try:
        model = joblib.load('phishing_model.pkl')
        vectorizer = joblib.load('vectorizer.pkl')
        try:
            metadata = joblib.load('model_metadata.pkl')
        except:
            metadata = {}
        return model, vectorizer, metadata
    except Exception as e:
        st.error(f"Error loading Zrah core model: {e}")
        return None, None, {}


model, vectorizer, metadata = load_model()


def classify_risk(prob):
    """Classify probability into risk level."""
    if prob >= 0.8:
        return "CRITICAL", "risk-critical"
    elif prob >= 0.6:
        return "HIGH", "risk-high"
    elif prob >= 0.4:
        return "MEDIUM", "risk-medium"
    elif prob >= 0.2:
        return "LOW", "risk-low"
    else:
        return "SAFE", "risk-safe"


def predict_url(url):
    """Make prediction for a single URL."""
    features = extract_features_from_url(url)
    
    if hasattr(model, 'named_steps'):
        # Pipeline model
        proba = model.predict_proba([url])[0][1]
    else:
        # Standalone model (Random Forest / Gradient Boosting)
        tfidf_feat = vectorizer.transform([url])
        num_feat = np.array([list(features.values())])
        combined = np.hstack([tfidf_feat.toarray(), num_feat])
        proba = model.predict_proba(combined)[0][1]
    
    return proba, features


# ---- Initialize Session State ----
if 'history' not in st.session_state:
    st.session_state.history = []


# ---- Sidebar ----
with st.sidebar:
    # Premium integrated logo placement
    if logo_base64:
        st.markdown(
            f'''
            <div class="sidebar-brand-container">
                <img src="data:image/jpeg;base64,{logo_base64}" class="sidebar-logo">
                <h1 class="sidebar-brand-text">ZRAH</h1>
            </div>
            ''',
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            '''
            <div class="sidebar-brand-container">
                <h1 class="sidebar-brand-text">ZRAH</h1>
            </div>
            ''',
            unsafe_allow_html=True
        )
        
    st.markdown('<div class="sidebar-section-title">Core Engine Status</div>', unsafe_allow_html=True)
    if metadata:
        st.success(f"Online: {metadata.get('model_name', 'Zrah Engine')}")
        metrics = metadata.get('metrics', {})
        if metrics:
            st.markdown(f"""
            - **Accuracy:** `{metrics.get('Accuracy', 0):.2%}`
            - **Precision:** `{metrics.get('Precision', 0):.2%}`
            - **Recall:** `{metrics.get('Recall', 0):.2%}`
            """)
    else:
        st.warning("Engine Offline")
    
    st.markdown('<div class="sidebar-section-title">Threat Intelligence</div>', unsafe_allow_html=True)
    st.markdown("""
    <div style="font-size: 0.9rem; color: #94a3b8;">
    <span style="color:#ef4444">■</span> CRITICAL (80-100%)<br>
    <span style="color:#f97316">■</span> HIGH (60-79%)<br>
    <span style="color:#eab308">■</span> MEDIUM (40-59%)<br>
    <span style="color:#3b82f6">■</span> LOW (20-39%)<br>
    <span style="color:#22c55e">■</span> SAFE (0-19%)
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="sidebar-section-title">Session Stats</div>', unsafe_allow_html=True)
    total_scans = len(st.session_state.history)
    phishing_found = sum(1 for h in st.session_state.history if h['result'] == 'Phishing')
    
    c1, c2 = st.columns(2)
    c1.metric("Scans", total_scans)
    c2.metric("Threats", phishing_found)


# ---- Main Header ----
st.markdown('<h1 class="zrah-title">ZRAH</h1>', unsafe_allow_html=True)
st.markdown('<p class="zrah-subtitle">Advanced Threat Protection & Neural URL Analysis</p>', unsafe_allow_html=True)

# ---- Main Tabs ----
tab1, tab2, tab3 = st.tabs(["Deep Scan", "Batch Analysis", "Threat Logs"])


# ---- Tab 1: Single URL Scan ----
with tab1:
    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2 = st.columns([5, 1])
    with col1:
        url_input = st.text_input(
            "Target URL",
            placeholder="https://suspicious-target.com/login",
            label_visibility="collapsed",
        )
    with col2:
        scan_btn = st.button("INITIATE SCAN", width='stretch', type="primary")
    
    if scan_btn and url_input:
        if model is None:
            st.error("Zrah Engine is offline. Please initialize core models.")
        else:
            with st.spinner("Initializing neural analysis..."):
                try:
                    prob, features = predict_url(url_input)
                    is_phishing = prob >= 0.5
                    risk_level, risk_class = classify_risk(prob)
                    
                    st.markdown("<br>", unsafe_allow_html=True)
                    
                    # Risk Banner
                    if is_phishing:
                        st.markdown(
                            f'<div class="risk-banner {risk_class}">THREAT DETECTED | Risk Level: {risk_level} | Confidence: {prob:.1%}</div>',
                            unsafe_allow_html=True
                        )
                    else:
                        st.markdown(
                            f'<div class="risk-banner {risk_class}">SECURE TARGET | Risk Level: {risk_level} | Confidence: {1-prob:.1%}</div>',
                            unsafe_allow_html=True
                        )
                    
                    st.markdown("<br>", unsafe_allow_html=True)
                    
                    # Metrics Row
                    m1, m2, m3, m4 = st.columns(4)
                    with m1:
                        st.markdown(f'<div class="metric-card"><h3>Threat Score</h3><p>{prob:.1%}</p></div>', unsafe_allow_html=True)
                    with m2:
                        st.markdown(f'<div class="metric-card"><h3>Classification</h3><p>{risk_level}</p></div>', unsafe_allow_html=True)
                    with m3:
                        st.markdown(f'<div class="metric-card"><h3>Payload Length</h3><p>{features["url_length"]}b</p></div>', unsafe_allow_html=True)
                    with m4:
                        st.markdown(f'<div class="metric-card"><h3>Data Entropy</h3><p>{features["url_entropy"]:.2f}</p></div>', unsafe_allow_html=True)
                    
                    st.markdown("<br><br>", unsafe_allow_html=True)
                    
                    # Feature Breakdown
                    st.markdown("### Forensic Feature Breakdown")
                    st.markdown("<hr style='border-color: rgba(56, 189, 248, 0.2);'>", unsafe_allow_html=True)
                    
                    feat_col1, feat_col2, feat_col3 = st.columns(3)
                    
                    with feat_col1:
                        st.markdown("#### Structure Analysis")
                        st.markdown(f"- **Total Length:** `{features['url_length']}`")
                        st.markdown(f"- **Dot Count:** `{features['num_dots']}`")
                        st.markdown(f"- **Slash Count:** `{features['num_slashes']}`")
                        st.markdown(f"- **Special Chars:** `{features['num_special']}`")
                        st.markdown(f"- **Information Entropy:** `{features['url_entropy']:.3f}`")
                    
                    with feat_col2:
                        st.markdown("#### Domain Heuristics")
                        st.markdown(f"- **Domain Length:** `{features['domain_length']}`")
                        st.markdown(f"- **Subdomain Tiers:** `{features['num_subdomains']}`")
                        st.markdown(f"- **IP Obfuscation:** {'Detected' if features['has_ip'] else 'Clean'}")
                        st.markdown(f"- **SSL/TLS Protocol:** {'Active' if features['is_https'] else 'Missing'}")
                        st.markdown(f"- **Numeric Density:** `{features['num_digits_in_domain']}`")
                    
                    with feat_col3:
                        st.markdown("#### Risk Indicators")
                        st.markdown(f"- **Suspicious TLD:** {'Match' if features['has_suspicious_tld'] else 'Clean'}")
                        st.markdown(f"- **Credential Splitting (@):** {'Detected' if features['has_at'] else 'Clean'}")
                        st.markdown(f"- **Redirect Anomaly (//):** {'Detected' if features['double_slash_redirect'] else 'Clean'}")
                        st.markdown(f"- **Path Depth:** `{features['path_length']}`")
                        st.markdown(f"- **Query Complexity:** `{features['query_length']}`")
                    
                    # Save to history
                    st.session_state.history.append({
                        'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        'url': url_input,
                        'result': 'Phishing' if is_phishing else 'Legitimate',
                        'risk_level': risk_level,
                        'probability': f"{prob:.4f}",
                    })
                    
                except Exception as e:
                    st.error(f"Analysis failure: {str(e)}")


# ---- Tab 2: Batch Scan ----
with tab2:
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("### Multi-Target Analysis")
    st.markdown("Input multiple URLs for parallel processing by the Zrah Engine.")
    
    batch_input = st.text_area(
        "Targets",
        height=200,
        placeholder="https://target1.com\nhttps://target2.xyz/login",
        label_visibility="collapsed",
    )
    
    if st.button("EXECUTE BATCH SCAN", type="primary"):
        if model is None:
            st.error("Zrah Engine offline.")
        elif batch_input.strip():
            urls = [u.strip() for u in batch_input.strip().split('\n') if u.strip()]
            
            if len(urls) > 500:
                st.error("Protocol limit: Maximum 500 URLs per batch.")
            else:
                results = []
                progress_bar = st.progress(0, text="Initializing batch processor...")
                
                for i, url in enumerate(urls):
                    try:
                        prob, features = predict_url(url)
                        risk_level, _ = classify_risk(prob)
                        results.append({
                            'Target URL': url[:80],
                            'Verdict': 'THREAT' if prob >= 0.5 else 'SECURE',
                            'Risk Level': risk_level,
                            'Score': f"{prob:.1%}",
                            'Raw Prob': prob,
                        })
                    except Exception as e:
                        results.append({
                            'Target URL': url[:80],
                            'Verdict': 'ERROR',
                            'Risk Level': 'N/A',
                            'Score': 'N/A',
                            'Raw Prob': 0,
                        })
                    progress_bar.progress((i + 1) / len(urls), text=f"Processing {i+1}/{len(urls)}...")
                
                progress_bar.empty()
                
                # Summary
                df_results = pd.DataFrame(results)
                phishing_count = sum(1 for r in results if 'THREAT' in r['Verdict'])
                legit_count = sum(1 for r in results if 'SECURE' in r['Verdict'])
                
                st.markdown("<br>", unsafe_allow_html=True)
                s1, s2, s3 = st.columns(3)
                s1.metric("Targets Processed", len(results))
                s2.metric("Threats Neutralized", phishing_count)
                s3.metric("Secure Targets", legit_count)
                
                st.markdown("<br>", unsafe_allow_html=True)
                st.dataframe(
                    df_results[['Target URL', 'Verdict', 'Risk Level', 'Score']],
                    width='stretch',
                    hide_index=True,
                )


# ---- Tab 3: Scan History ----
with tab3:
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("### Session Threat Logs")
    
    if st.session_state.history:
        df_hist = pd.DataFrame(st.session_state.history)
        
        # Summary metrics
        h1, h2, h3 = st.columns(3)
        h1.metric("Total Operations", len(df_hist))
        h2.metric("Known Threats", len(df_hist[df_hist['result'] == 'Phishing']))
        h3.metric("Verified Safe", len(df_hist[df_hist['result'] == 'Legitimate']))
        
        st.markdown("<br>", unsafe_allow_html=True)
        st.dataframe(df_hist, width='stretch', hide_index=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        col_clear, col_download = st.columns(2)
        with col_clear:
            if st.button("PURGE LOGS", width='stretch'):
                st.session_state.history = []
                st.rerun()
        with col_download:
            csv = df_hist.to_csv(index=False)
            st.download_button(
                "EXPORT FORENSICS (CSV)",
                csv,
                "zrah_threat_logs.csv",
                "text/csv",
                width='stretch',
            )
    else:
        st.info("Log index empty. Awaiting operations.")