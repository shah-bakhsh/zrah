"""
test_model.py
Comprehensive test suite for the phishing detection model.
Tests model accuracy with diverse URL patterns and validates predictions.
"""

import sys
import joblib
import numpy as np
import warnings
warnings.filterwarnings('ignore')
from feature_engineering import extract_features_from_url

# Load model
print("Loading model...")
model = joblib.load('phishing_model.pkl')
vectorizer = joblib.load('vectorizer.pkl')

# Determine model type
is_pipeline = hasattr(model, 'named_steps')
print(f"Model type: {'Pipeline' if is_pipeline else 'Standalone'}")

try:
    metadata = joblib.load('model_metadata.pkl')
    print(f"Model name: {metadata.get('model_name', 'Unknown')}")
except:
    metadata = {}


def predict(url):
    """Predict phishing probability for a URL."""
    if is_pipeline:
        return model.predict_proba([url])[0][1]
    else:
        tfidf = vectorizer.transform([url])
        num = np.array([list(extract_features_from_url(url).values())])
        combined = np.hstack([tfidf.toarray(), num])
        return model.predict_proba(combined)[0][1]


# ---- Test Cases ----
test_urls = [
    # Legitimate URLs (should be LEGIT)
    ("https://www.google.com", "LEGIT"),
    ("https://www.amazon.com", "LEGIT"),
    ("https://www.youtube.com", "LEGIT"),
    ("https://www.github.com", "LEGIT"),
    ("https://www.microsoft.com", "LEGIT"),
    ("https://www.wikipedia.org", "LEGIT"),
    ("https://www.stackoverflow.com", "LEGIT"),
    ("https://www.netflix.com", "LEGIT"),
    
    # Phishing URLs (should be PHISHING)
    ("https://documenten-identifiez-vous.firebaseapp.com/", "PHISHING"),
    ("https://unlimitedimports.ca/wp-admin/yes/b/l/s/", "PHISHING"),
    ("http://192.168.1.1/login/secure-update/paypal.php?id=12345", "PHISHING"),
    ("https://pub-2423de06b8844c9baca73ec84809ebd1.r2.dev/jjj.html", "PHISHING"),
    ("https://paypa1-secure-login.com/verify/account", "PHISHING"),
    ("https://g00gle-security-alert.com/verify", "PHISHING"),
    ("http://secure-login-paypal.com.phishing-site.xyz/login", "PHISHING"),
    ("https://suspicious-site.tk/login", "PHISHING"),
    ("https://free-iphone14-winner.com/claim-prize-now", "PHISHING"),
    ("https://account-suspended-verify-now.com/restore", "PHISHING"),
]


# ---- Run Tests ----
print("\n" + "=" * 70)
print("  PHISHING DETECTION MODEL TEST SUITE")
print("=" * 70)

correct = 0
total = len(test_urls)
failures = []

for url, expected in test_urls:
    prob = predict(url)
    result = "PHISHING" if prob >= 0.5 else "LEGIT"
    is_correct = result == expected
    
    if is_correct:
        correct += 1
        status = "[PASS]"
    else:
        status = "[FAIL]"
        failures.append((url, expected, result, prob))
    
    print(f"\n{status}  {url[:65]}")
    print(f"       Expected: {expected:<10}  Got: {result:<10}  Score: {prob:.4f}")

# ---- Summary ----
print("\n" + "=" * 70)
accuracy = correct / total * 100
print(f"  RESULTS: {correct}/{total} correct ({accuracy:.1f}%)")

if failures:
    print(f"\n  FAILURES ({len(failures)}):")
    for url, expected, got, prob in failures:
        print(f"    - {url[:55]}  (expected {expected}, got {got}, score {prob:.4f})")

print("=" * 70)

# ---- Confidence Threshold Test ----
print("\n  CONFIDENCE TESTS:")
high_confidence_legit = predict("https://www.google.com")
high_confidence_phish = predict("http://192.168.1.1/login/secure-update/paypal.php?id=12345")
print(f"  google.com should be low risk:   {high_confidence_legit:.4f} {'[OK]' if high_confidence_legit < 0.3 else '[WARN]'}")
print(f"  IP phishing should be high risk: {high_confidence_phish:.4f} {'[OK]' if high_confidence_phish > 0.7 else '[WARN]'}")
print("=" * 70)

# ---- Exit code ----
MIN_ACCURACY = 70  # Minimum acceptable accuracy
if accuracy >= MIN_ACCURACY:
    print(f"\n[PASSED] TEST SUITE PASSED (accuracy {accuracy:.1f}% >= {MIN_ACCURACY}%)")
    sys.exit(0)
else:
    print(f"\n[FAILED] TEST SUITE FAILED (accuracy {accuracy:.1f}% < {MIN_ACCURACY}%)")
    sys.exit(1)
