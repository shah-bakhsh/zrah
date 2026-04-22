"""
train_model.py
Train ML models on extracted features + TF-IDF token features.
Save best model and vectorizer.
Includes cross-validation for robust evaluation.
"""

import pandas as pd
import numpy as np
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    classification_report, confusion_matrix
)
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline, FeatureUnion
from sklearn.base import BaseEstimator, TransformerMixin
from urllib.parse import urlparse


# Custom transformer to extract numeric features
class NumericFeatureExtractor(BaseEstimator, TransformerMixin):
    def fit(self, X, y=None):
        return self
    def transform(self, X):
        # X is expected to be a list/array of URLs
        from feature_engineering import extract_features_from_url
        feats = [extract_features_from_url(url) for url in X]
        return pd.DataFrame(feats).values


# Combined pipeline: TF-IDF on URL string + numeric features
def build_pipeline(classifier=None):
    if classifier is None:
        classifier = LogisticRegression(max_iter=1000, random_state=42)
    return Pipeline([
        ('features', FeatureUnion([
            ('tfidf', Pipeline([
                ('vect', TfidfVectorizer(analyzer='char_wb', ngram_range=(3,5), max_features=5000)),
            ])),
            ('numeric', NumericFeatureExtractor()),
        ])),
        ('scaler', StandardScaler(with_mean=False)),  # with_mean=False for sparse compatibility
        ('clf', classifier)
    ])


def print_metrics(name, y_true, y_pred):
    """Print detailed metrics including confusion matrix."""
    print(f"\n{'='*60}")
    print(f"  {name} Results")
    print(f"{'='*60}")
    
    metrics = {
        'Accuracy': accuracy_score(y_true, y_pred),
        'Precision': precision_score(y_true, y_pred, zero_division=0),
        'Recall': recall_score(y_true, y_pred, zero_division=0),
        'F1 Score': f1_score(y_true, y_pred, zero_division=0),
    }
    for k, v in metrics.items():
        print(f"  {k:>12}: {v:.4f}")
    
    # Confusion Matrix
    cm = confusion_matrix(y_true, y_pred)
    print(f"\n  Confusion Matrix:")
    print(f"                  Predicted")
    print(f"                Legit  Phish")
    print(f"  Actual Legit  {cm[0][0]:>5}  {cm[0][1]:>5}")
    print(f"  Actual Phish  {cm[1][0]:>5}  {cm[1][1]:>5}")
    print(f"{'='*60}")
    
    return metrics


def main():
    # Load features dataset
    try:
        df = pd.read_csv('features.csv')
    except FileNotFoundError:
        print("features.csv not found. Run feature_engineering.py first.")
        return

    # We need original URLs for TF-IDF; reload urls_dataset
    url_df = pd.read_csv('urls_dataset.csv')
    
    print(f"Dataset loaded: {len(url_df)} URLs")
    print(f"  Legitimate: {len(url_df[url_df['label'] == 0])}")
    print(f"  Phishing:   {len(url_df[url_df['label'] == 1])}")
    
    # Ensure same order (features.csv was created from url_df)
    X_urls = np.array(url_df['url'].tolist())
    y = np.array(url_df['label'].tolist())

    # Split
    X_train_urls, X_test_urls, y_train, y_test = train_test_split(
        X_urls, y, test_size=0.2, random_state=42, stratify=y
    )
    
    print(f"\nTrain size: {len(X_train_urls)}, Test size: {len(X_test_urls)}")

    # =====================================================
    # Model 1: Logistic Regression Pipeline
    # =====================================================
    print("\n>>> Training Logistic Regression with combined features...")
    lr_pipe = build_pipeline(LogisticRegression(max_iter=1000, random_state=42))
    lr_pipe.fit(X_train_urls, y_train)
    y_pred_lr = lr_pipe.predict(X_test_urls)
    lr_metrics = print_metrics("Logistic Regression", y_test, y_pred_lr)

    # Cross-validation
    print("  Running 5-fold cross-validation...")
    cv_scores = cross_val_score(
        build_pipeline(LogisticRegression(max_iter=1000, random_state=42)),
        X_urls, y, cv=5, scoring='f1'
    )
    print(f"  CV F1 scores: {[f'{s:.4f}' for s in cv_scores]}")
    print(f"  CV F1 mean:   {cv_scores.mean():.4f} (+/- {cv_scores.std():.4f})")

    # =====================================================
    # Model 2: Random Forest
    # =====================================================
    print("\n>>> Training Random Forest...")
    # Use same vectorizer and numeric extractor separately for RF
    vect = TfidfVectorizer(analyzer='char_wb', ngram_range=(3,5), max_features=5000)
    X_train_tfidf = vect.fit_transform(X_train_urls)
    X_test_tfidf = vect.transform(X_test_urls)

    numeric_extractor = NumericFeatureExtractor()
    X_train_num = numeric_extractor.transform(X_train_urls)
    X_test_num = numeric_extractor.transform(X_test_urls)

    from scipy.sparse import hstack
    X_train_combined = hstack([X_train_tfidf, X_train_num])
    X_test_combined = hstack([X_test_tfidf, X_test_num])

    rf = RandomForestClassifier(n_estimators=200, random_state=42, n_jobs=-1)
    rf.fit(X_train_combined, y_train)
    y_pred_rf = rf.predict(X_test_combined)
    rf_metrics = print_metrics("Random Forest", y_test, y_pred_rf)

    # =====================================================
    # Model 3: Gradient Boosting
    # =====================================================
    print("\n>>> Training Gradient Boosting...")
    gb = GradientBoostingClassifier(n_estimators=100, random_state=42, max_depth=5)
    gb.fit(X_train_combined.toarray(), y_train)
    y_pred_gb = gb.predict(X_test_combined.toarray())
    gb_metrics = print_metrics("Gradient Boosting", y_test, y_pred_gb)
    
    # =====================================================
    # Select Best Model
    # =====================================================
    all_models = {
        'Logistic Regression': (lr_metrics, lr_pipe, 'pipeline'),
        'Random Forest': (rf_metrics, rf, 'standalone'),
        'Gradient Boosting': (gb_metrics, gb, 'standalone'),
    }
    
    best_name = max(all_models, key=lambda k: all_models[k][0]['F1 Score'])
    best_metrics, best_model, model_type = all_models[best_name]
    
    print(f"\n{'*'*60}")
    print(f"  BEST MODEL: {best_name} (F1: {best_metrics['F1 Score']:.4f})")
    print(f"{'*'*60}")
    
    # Save best model
    if model_type == 'pipeline':
        joblib.dump(best_model, 'phishing_model.pkl')
        joblib.dump(vect, 'vectorizer.pkl')  # Save for consistency
    else:
        joblib.dump(best_model, 'phishing_model.pkl')
        joblib.dump(vect, 'vectorizer.pkl')
        joblib.dump(numeric_extractor, 'numeric_extractor.pkl')
    
    # Save model metadata
    metadata = {
        'model_name': best_name,
        'model_type': model_type,
        'metrics': best_metrics,
        'train_size': len(X_train_urls),
        'test_size': len(X_test_urls),
        'total_features': X_train_combined.shape[1] if model_type == 'standalone' else 'pipeline',
    }
    joblib.dump(metadata, 'model_metadata.pkl')
    
    print(f"\nModel saved: phishing_model.pkl")
    print(f"Vectorizer saved: vectorizer.pkl")
    print(f"Metadata saved: model_metadata.pkl")
    print("Training complete!")


if __name__ == "__main__":
    main()