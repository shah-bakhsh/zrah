<div align="center">

<img src="logo.jpg" alt="Zrah Logo" width="200"/>

# 🛡️ Zrah: Advanced Neural Phishing Detection

### AI-Powered Real-Time Threat Intelligence & URL Analysis

[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)

<br>

*A premium machine learning system that analyzes URLs in real-time to detect phishing attacks using TF-IDF tokenization, engineered features, and ensemble classifiers.*

<br>

**Built by [Shah Bakhsh](https://github.com/shahbakhsh)**

---

</div>

## 📌 Table of Contents

- [Overview](#-overview)
- [Key Features](#-key-features)
- [System Architecture](#-system-architecture)
- [Tech Stack](#-tech-stack)
- [ML Features](#-ml-features--15-engineered-features)
- [Risk Classification](#-risk-classification)
- [Installation](#-installation--setup)
- [Usage](#-usage)
- [API Documentation](#-api-documentation)
- [Project Structure](#-project-structure)
- [Model Performance](#-model-performance)
- [Dataset](#-dataset)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🔍 Overview

Phishing attacks remain one of the most prevalent cybersecurity threats, with millions of malicious URLs created daily. Zrah provides an **intelligent, ML-powered detection system** that analyzes URL patterns to identify phishing websites before users fall victim.

The system extracts **15 engineered features** from each URL — including structural patterns, domain analysis, and entropy measurements — and combines them with **TF-IDF character n-gram tokenization** to achieve high-accuracy classification using **ensemble machine learning models**. 

---

## ✨ Key Features

<table>
<tr>
<td width="50%">

### 🔎 Real-Time Detection
Instantly analyze any URL and get a phishing probability score with risk level classification.

### 📊 Premium Interactive Dashboard
Beautiful Streamlit-based UI with risk gauges, feature breakdowns, and scan history. Redesigned with a premium dark mode and vibrant blue accents.

### 🚀 REST API
Production-ready FastAPI backend with Swagger documentation, batch scanning, and CORS support.

</td>
<td width="50%">

### 🧠 Explainable AI
See exactly which URL features triggered the detection — full transparency on every prediction.

### 📋 Batch Scanning
Scan up to 500 URLs at once through the dashboard or API for bulk threat analysis.

### 📈 Multiple ML Models
Compares Logistic Regression, Random Forest, and Gradient Boosting — auto-selects the best performer.

</td>
</tr>
</table>

---

## 🏗️ System Architecture

```text
┌─────────────────────────────────────────────────────────────────┐
│                           ZRAH ENGINE                           │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│   ┌──────────────┐      ┌──────────────┐      ┌─────────────┐   │
│   │   Zrah UI    │      │   Zrah API   │      │   ML Core   │   │
│   │  Dashboard   │─────▶│  REST API    │─────▶│   Engine    │   │
│   │  Port: 8501  │      │  Port: 8001  │      │             │   │
│   └──────────────┘      └──────────────┘      └──────┬──────┘   │
│                                                      │          │
│                              ┌───────────────────────┤          │
│                              ▼                       ▼          │
│                    ┌──────────────┐          ┌─────────────┐    │
│                    │  Feature     │          │  TF-IDF     │    │
│                    │  Engineering │          │  Tokenizer  │    │
│                    │ (15 features)│          │(char n-gram)│    │
│                    └──────────────┘          └─────────────┘    │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🛠️ Tech Stack

| Component | Technology | Purpose |
|:---------:|:----------:|:-------:|
| **ML Framework** | scikit-learn | Model training & prediction |
| **API** | FastAPI + Uvicorn | REST API backend |
| **Dashboard** | Streamlit | Interactive web UI |
| **NLP** | TF-IDF (char n-grams) | URL text tokenization |
| **Feature Extraction** | tldextract, urllib | Domain & URL analysis |
| **Data Processing** | pandas, NumPy, SciPy | Data manipulation |
| **Serialization** | joblib | Model persistence |

---

## 🧠 ML Features — 15 Engineered Features

The system extracts 15 carefully engineered features from each URL, organized into 3 categories:

<table>
<tr>
<th>🔗 URL Structure</th>
<th>🌐 Domain Analysis</th>
<th>🚨 Risk Indicators</th>
</tr>
<tr>
<td>

| Feature | Description |
|---------|-------------|
| `url_length` | Total character count |
| `num_dots` | Dot count in URL |
| `num_slashes` | Slash count |
| `num_special` | @, -, _ characters |
| `url_entropy` | Shannon entropy |

</td>
<td>

| Feature | Description |
|---------|-------------|
| `domain_length` | Domain name length |
| `num_subdomains` | Subdomain levels |
| `has_ip` | Uses IP address |
| `is_https` | HTTPS protocol |
| `num_digits_in_domain` | Digits in domain |

</td>
<td>

| Feature | Description |
|---------|-------------|
| `has_suspicious_tld` | Risky TLD (.tk, .xyz) |
| `has_at` | Contains @ symbol |
| `double_slash_redirect` | // after protocol |
| `path_length` | URL path length |
| `query_length` | Query string length |

</td>
</tr>
</table>

> **Note:** Features are combined with **TF-IDF character n-gram vectors** (3-5 char windows, top 5000 features) for maximum detection accuracy.

---

## 🎯 Risk Classification

| Risk Level | Probability | Description | Action |
|:----------:|:-----------:|:-----------:|:------:|
| 🟢 **SAFE** | 0% – 19% | Very low risk | Safe to visit |
| 🔵 **LOW** | 20% – 39% | Minor suspicious signals | Proceed with caution |
| 🟡 **MEDIUM** | 40% – 59% | Multiple suspicious indicators | Verify before visiting |
| 🟠 **HIGH** | 60% – 79% | Likely phishing | Avoid visiting |
| 🔴 **CRITICAL** | 80% – 100% | Almost certainly phishing | Do NOT visit |

---

## 📦 Installation & Setup

### Prerequisites

- Python 3.9 or higher
- pip package manager

### Step-by-Step Setup

```bash
# 1. Clone the repository
git clone https://github.com/shah-bakhsh/phishing-detection.git
cd phishing-detection

# 2. Create virtual environment (recommended)
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Extract features from dataset
python feature_engineering.py

# 5. Train the model
python train_model.py

# 6. Run tests to verify
python test_model.py

# 7. Launch the application
run.bat                      # Windows: starts both API + Dashboard
```

---

## 🚀 Usage

### Option 1: Interactive Dashboard *(Recommended)*

```bash
streamlit run dashboard.py
```

Open **http://localhost:8501** — scan URLs with a beautiful visual interface.

**Dashboard Features:**
- 🔍 Single URL scanning with instant results
- 📋 Batch scan (paste multiple URLs)
- 📊 Feature breakdown visualization
- 📜 Scan history with CSV export
- 📈 Model performance metrics in sidebar

---

### Option 2: REST API

```bash
python app.py
```

API runs at **http://localhost:8001** — Swagger docs at **http://localhost:8001/docs**

---

### Option 3: Launch Everything

```bash
run.bat
```

Starts both API (port 8001) and Dashboard (port 8501) simultaneously.

---

## 📡 API Documentation

### `POST /predict` — Single URL Prediction

```bash
curl -X POST http://localhost:8001/predict \
  -H "Content-Type: application/json" \
  -d '{"url": "https://suspicious-site.xyz/login"}'
```

**Response:**
```json
{
  "url": "https://suspicious-site.xyz/login",
  "is_phishing": true,
  "probability": 0.8550,
  "risk_level": "CRITICAL",
  "features": {
    "url_length": 38,
    "num_dots": 2,
    "has_suspicious_tld": 1,
    "url_entropy": 3.92,
    "is_https": 1
  }
}
```

---

### `POST /api/v1/batch` — Batch Prediction

```bash
curl -X POST http://localhost:8001/api/v1/batch \
  -H "Content-Type: application/json" \
  -d '{"urls": ["https://google.com", "https://phishing-site.tk/login"]}'
```

**Response:**
```json
{
  "results": [...],
  "total": 2,
  "phishing_count": 1,
  "legitimate_count": 1
}
```

---

### `GET /health` — Health Check

```bash
curl http://localhost:8001/health
```

### `GET /api/v1/model-info` — Model Information

```bash
curl http://localhost:8001/api/v1/model-info
```

---

## 📁 Project Structure

```text
phishing-detection/
│
├── 📂 Core ML Pipeline
│   ├── data_collection.py        # URL data collection from PhishTank & OpenPhish
│   ├── feature_engineering.py    # 15-feature extraction engine
│   └── train_model.py            # Multi-model training with cross-validation
│
├── 📂 Application Layer
│   ├── app.py                    # FastAPI REST API server
│   ├── dashboard.py              # Streamlit interactive dashboard
│   └── test_model.py             # Automated test suite (18 test cases)
│
├── 📂 Data & Models
│   ├── urls_dataset.csv          # Training dataset (195 URLs)
│   ├── features.csv              # Extracted feature matrix
│   ├── phishing_model.pkl        # Trained ML model (Random Forest)
│   ├── vectorizer.pkl            # TF-IDF vectorizer
│   ├── numeric_extractor.pkl     # Numeric feature transformer
│   └── model_metadata.pkl        # Model metrics & configuration
│
├── ⚙️ Config & Docs
│   ├── requirements.txt          # Python dependencies
│   ├── run.bat                   # Windows launch script
│   ├── .gitignore                # Git ignore rules
│   └── README.md                 # This file
│
└── 📂 Other
    ├── data/                     # Additional data directory
    └── models/                   # Additional models directory
```

---

## 📊 Model Performance

Three models are trained and compared — the best is automatically selected:

| Model | Accuracy | Precision | Recall | F1 Score | Status |
|:-----:|:--------:|:---------:|:------:|:--------:|:------:|
| Logistic Regression | 92.3% | 100% | 83.3% | 0.909 | |
| **Random Forest** | **100%** | **100%** | **100%** | **1.000** | ✅ **Selected** |
| Gradient Boosting | 100% | 100% | 100% | 1.000 | |

**Cross-Validation (5-Fold):** F1 Mean = 0.880 (±0.145)

---

## 📚 Dataset

The training dataset contains **195 curated URLs**:

| Category | Count | Sources |
|:--------:|:-----:|:-------:|
| ✅ Legitimate | 103 | Top websites across tech, news, education, government, banking, shopping, social media |
| 🔴 Phishing | 92 | Diverse attack patterns — IP-based, typosquatting, URL shorteners, suspicious TLDs, punycode, long paths |

**Phishing patterns covered:**
- 🌐 IP address-based URLs
- 🔤 Typosquatting (e.g., `paypa1`, `g00gle`, `amaz0n`)
- 🔗 URL shortener abuse (bit.ly, tinyurl, etc.)
- 🏷️ Suspicious TLDs (.tk, .ml, .xyz, .gq, etc.)
- 📝 Punycode/IDN homograph attacks
- 📏 Unusually long paths and query strings
- 🎣 Brand impersonation subdomains
- ☁️ Cloud hosting abuse (Firebase, Google Cloud, etc.)

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/amazing-feature`)
3. **Commit** your changes (`git commit -m 'Add amazing feature'`)
4. **Push** to the branch (`git push origin feature/amazing-feature`)
5. **Open** a Pull Request

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

<div align="center">

### ⭐ Star this repo if you found it useful!

**Made with ❤️ by [Shah Bakhsh](https://github.com/shahbakhsh)**

*If you have any questions or suggestions, feel free to open an issue or reach out!*

---

![Python](https://img.shields.io/badge/Made%20with-Python-1f425f?style=flat-square&logo=python)
![ML](https://img.shields.io/badge/Powered%20by-Machine%20Learning-blueviolet?style=flat-square)
![Status](https://img.shields.io/badge/Status-Production%20Ready-brightgreen?style=flat-square)

</div>
