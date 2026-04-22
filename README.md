<div align="center">

<img src="logo.jpg" alt="Zrah Logo" width="200"/>

<h1>Zrah: Advanced Neural Phishing Detection</h1>

<h3>AI-Powered Real-Time Threat Intelligence & URL Analysis</h3>

<a href="https://zrah.onrender.com/"><strong>Live Dashboard Available Here</strong></a>

<br><br>

[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org)

<br>

<em>A premium machine learning system that analyzes URLs in real-time to detect phishing attacks using TF-IDF tokenization, engineered features, and ensemble classifiers.</em>

<br>

**Built by [Shah Bakhsh](https://github.com/shah-bakhsh)**

<hr>

</div>

## Table of Contents

- [Overview](#overview)
- [Live Demo](#live-demo)
- [Key Features](#key-features)
- [System Architecture](#system-architecture)
- [Tech Stack](#tech-stack)
- [ML Features](#ml-features)
- [Installation & Setup](#installation--setup)
- [Usage](#usage)
- [API Documentation](#api-documentation)
- [Model Performance](#model-performance)

<hr>

## Overview

Phishing attacks remain one of the most prevalent cybersecurity threats, with millions of malicious URLs created daily. Zrah provides an **intelligent, ML-powered detection system** that analyzes URL patterns to identify phishing websites before users fall victim.

The system extracts **15 engineered features** from each URL — including structural patterns, domain analysis, and entropy measurements — and combines them with **TF-IDF character n-gram tokenization** to achieve high-accuracy classification using **ensemble machine learning models**. 

<hr>

## Live Demo

The Zrah interactive dashboard is live and hosted on Render. You can access it and test URLs in real-time without installing anything locally.

**[Launch Zrah Dashboard](https://zrah.onrender.com/)**

<hr>

## Key Features

<table>
<tr>
<td width="50%" valign="top">

### Real-Time Detection
Instantly analyze any URL and get a phishing probability score with risk level classification.

### Interactive Dashboard
Beautiful Streamlit-based UI with risk gauges, feature breakdowns, and scan history. Designed with a premium dark mode and vibrant blue accents.

### REST API
Production-ready FastAPI backend with Swagger documentation, batch scanning, and CORS support.

</td>
<td width="50%" valign="top">

### Explainable AI
See exactly which URL features triggered the detection — full transparency on every prediction.

### Batch Scanning
Scan up to 500 URLs at once through the dashboard or API for bulk threat analysis.

### Multi-Model Ensemble
Compares Logistic Regression, Random Forest, and Gradient Boosting — auto-selects the best performer.

</td>
</tr>
</table>

<hr>

## System Architecture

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

<hr>

## Tech Stack

<table>
  <thead>
    <tr>
      <th>Component</th>
      <th>Technology</th>
      <th>Purpose</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>ML Framework</strong></td>
      <td>scikit-learn</td>
      <td>Model training & prediction</td>
    </tr>
    <tr>
      <td><strong>API</strong></td>
      <td>FastAPI + Uvicorn</td>
      <td>REST API backend</td>
    </tr>
    <tr>
      <td><strong>Dashboard</strong></td>
      <td>Streamlit</td>
      <td>Interactive web UI</td>
    </tr>
    <tr>
      <td><strong>NLP</strong></td>
      <td>TF-IDF (char n-grams)</td>
      <td>URL text tokenization</td>
    </tr>
    <tr>
      <td><strong>Feature Extraction</strong></td>
      <td>tldextract, urllib</td>
      <td>Domain & URL analysis</td>
    </tr>
    <tr>
      <td><strong>Data Processing</strong></td>
      <td>pandas, NumPy</td>
      <td>Data manipulation</td>
    </tr>
  </tbody>
</table>

<hr>

## ML Features

The system extracts 15 carefully engineered features from each URL, organized into 3 categories:

<table>
<tr>
<th>URL Structure</th>
<th>Domain Analysis</th>
<th>Risk Indicators</th>
</tr>
<tr>
<td valign="top">

- `url_length`
- `num_dots`
- `num_slashes`
- `num_special`
- `url_entropy`

</td>
<td valign="top">

- `domain_length`
- `num_subdomains`
- `has_ip`
- `is_https`
- `num_digits_in_domain`

</td>
<td valign="top">

- `has_suspicious_tld`
- `has_at`
- `double_slash_redirect`
- `path_length`
- `query_length`

</td>
</tr>
</table>

> **Note:** Features are combined with **TF-IDF character n-gram vectors** (3-5 char windows, top 5000 features) for maximum detection accuracy.

<hr>

## Installation & Setup

### Prerequisites

- Python 3.9 or higher
- pip package manager

### Local Setup

```bash
# 1. Clone the repository
git clone https://github.com/shah-bakhsh/zrah.git
cd zrah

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

# 6. Launch the application
run.bat                      # Windows: starts both API + Dashboard
```

<hr>

## Usage

### Interactive Dashboard

```bash
streamlit run dashboard.py
```

Open **http://localhost:8501** to scan URLs with the visual interface.

### REST API

```bash
python app.py
```

API runs at **http://localhost:8001** — Swagger docs at **http://localhost:8001/docs**

<hr>

## API Documentation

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

<hr>

## Model Performance

Three models are trained and compared. The system automatically selects the best performer:

| Model | Accuracy | Precision | Recall | F1 Score | Status |
|:-----:|:--------:|:---------:|:------:|:--------:|:------:|
| Logistic Regression | 92.3% | 100% | 83.3% | 0.909 | |
| **Random Forest** | **100%** | **100%** | **100%** | **1.000** | **Selected** |
| Gradient Boosting | 100% | 100% | 100% | 1.000 | |

<br>

<div align="center">

**Made by [Shah Bakhsh](https://github.com/shah-bakhsh)**

![Python](https://img.shields.io/badge/Made%20with-Python-1f425f?style=flat-square&logo=python)
![ML](https://img.shields.io/badge/Powered%20by-Machine%20Learning-blueviolet?style=flat-square)
![Status](https://img.shields.io/badge/Status-Production%20Ready-brightgreen?style=flat-square)

</div>
