"""
app.py
FastAPI endpoint for phishing URL prediction.
Includes CORS, logging, batch endpoint, and feature explainability.
"""

import logging
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import joblib
import numpy as np
from feature_engineering import extract_features_from_url
from urllib.parse import urlparse
from typing import List, Optional, Dict
import uvicorn

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger("zrah-api")

app = FastAPI(
    title="Zrah",
    description="Zrah ML-powered API to detect phishing URLs using neural analysis and engineered features.",
    version="1.0.0",
)

# CORS middleware - allow all origins for development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load model and preprocessors
model = None
vectorizer = None
metadata = None
USE_PIPELINE = False

def load_model():
    global model, vectorizer, metadata, USE_PIPELINE
    try:
        model = joblib.load('phishing_model.pkl')
        vectorizer = joblib.load('vectorizer.pkl')
        try:
            metadata = joblib.load('model_metadata.pkl')
            logger.info(f"Model loaded: {metadata.get('model_name', 'Unknown')}")
        except:
            metadata = {}
            logger.info("Model loaded (no metadata found)")
        
        # Check model type
        if hasattr(model, 'named_steps'):
            USE_PIPELINE = True
        else:
            USE_PIPELINE = False
        logger.info(f"Model type: {'Pipeline' if USE_PIPELINE else 'Standalone'}")
    except Exception as e:
        logger.error(f"Error loading model: {e}")
        model = None

load_model()


# ---- Request/Response Models ----

class URLRequest(BaseModel):
    url: str

class BatchURLRequest(BaseModel):
    urls: List[str]

class FeatureBreakdown(BaseModel):
    url_length: int
    num_dots: int
    num_slashes: int
    num_special: int
    has_ip: int
    is_https: int
    domain_length: int
    path_length: int
    query_length: int
    num_subdomains: int
    has_suspicious_tld: int
    num_digits_in_domain: int
    url_entropy: float
    has_at: int
    double_slash_redirect: int

class PredictionResponse(BaseModel):
    url: str
    is_phishing: bool
    probability: float
    risk_level: str
    features: Optional[Dict] = None

class BatchPredictionResponse(BaseModel):
    results: List[PredictionResponse]
    total: int
    phishing_count: int
    legitimate_count: int

class ModelInfoResponse(BaseModel):
    model_config = {"protected_namespaces": ()}
    model_name: str
    model_type: str
    metrics: Optional[Dict] = None
    status: str


# ---- Helper Functions ----

def classify_risk(prob: float) -> str:
    """Classify probability into risk level."""
    if prob >= 0.8:
        return "CRITICAL"
    elif prob >= 0.6:
        return "HIGH"
    elif prob >= 0.4:
        return "MEDIUM"
    elif prob >= 0.2:
        return "LOW"
    else:
        return "SAFE"


def predict_single(url: str) -> PredictionResponse:
    """Make prediction for a single URL."""
    # Basic validation
    parsed = urlparse(url.strip())
    if not parsed.scheme:
        url = "http://" + url.strip()
        parsed = urlparse(url)
    if not parsed.netloc:
        raise HTTPException(status_code=400, detail=f"Invalid URL: {url}")

    try:
        features = extract_features_from_url(url)
        
        if USE_PIPELINE:
            proba = model.predict_proba([url])[0][1]
        else:
            tfidf_feat = vectorizer.transform([url])
            num_feat = np.array([list(features.values())])
            combined = np.hstack([tfidf_feat.toarray(), num_feat])
            proba = model.predict_proba(combined)[0][1]

        is_phishing = bool(proba >= 0.5)
        risk_level = classify_risk(proba)

        logger.info(f"Prediction: {url[:60]}... -> {'PHISHING' if is_phishing else 'LEGIT'} ({proba:.4f})")

        return PredictionResponse(
            url=url,
            is_phishing=is_phishing,
            probability=float(proba),
            risk_level=risk_level,
            features=features,
        )
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Prediction error for {url}: {e}")
        raise HTTPException(status_code=500, detail=f"Prediction error: {str(e)}")


# ---- Endpoints ----

@app.post("/predict", response_model=PredictionResponse)
async def predict(request: URLRequest):
    """Predict if a single URL is phishing."""
    if model is None:
        raise HTTPException(status_code=500, detail="Model not loaded")
    return predict_single(request.url)


@app.post("/api/v1/predict", response_model=PredictionResponse)
async def predict_v1(request: URLRequest):
    """Predict if a single URL is phishing (v1 API)."""
    if model is None:
        raise HTTPException(status_code=500, detail="Model not loaded")
    return predict_single(request.url)


@app.post("/api/v1/batch", response_model=BatchPredictionResponse)
async def batch_predict(request: BatchURLRequest):
    """Predict phishing status for multiple URLs at once."""
    if model is None:
        raise HTTPException(status_code=500, detail="Model not loaded")
    
    if len(request.urls) > 100:
        raise HTTPException(status_code=400, detail="Maximum 100 URLs per batch")
    
    results = []
    for url in request.urls:
        try:
            result = predict_single(url)
            results.append(result)
        except HTTPException as e:
            results.append(PredictionResponse(
                url=url,
                is_phishing=False,
                probability=0.0,
                risk_level="ERROR",
                features=None,
            ))
    
    phishing_count = sum(1 for r in results if r.is_phishing)
    
    return BatchPredictionResponse(
        results=results,
        total=len(results),
        phishing_count=phishing_count,
        legitimate_count=len(results) - phishing_count,
    )


@app.get("/health")
async def health():
    """Health check endpoint."""
    return {
        "status": "ok",
        "model_loaded": model is not None,
    }


@app.get("/api/v1/model-info", response_model=ModelInfoResponse)
async def model_info():
    """Get information about the loaded model."""
    if metadata:
        return ModelInfoResponse(
            model_name=metadata.get('model_name', 'Unknown'),
            model_type=metadata.get('model_type', 'Unknown'),
            metrics=metadata.get('metrics'),
            status="loaded" if model is not None else "not loaded",
        )
    return ModelInfoResponse(
        model_name="Unknown",
        model_type="Unknown",
        metrics=None,
        status="loaded" if model is not None else "not loaded",
    )


if __name__ == "__main__":
    logger.info("Starting Zrah API on port 8001...")
    uvicorn.run(app, host="0.0.0.0", port=8001)