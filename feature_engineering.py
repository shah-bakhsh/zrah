"""
feature_engineering.py
Extract features from URLs and save to features.csv.
Also provides extract_features_from_url() function for single URL prediction.
"""

import pandas as pd
import numpy as np
import re
import math
from collections import Counter
from urllib.parse import urlparse, parse_qs
import tldextract  # install via: pip install tldextract
import ipaddress


# Suspicious TLDs commonly used in phishing
SUSPICIOUS_TLDS = {
    'tk', 'ml', 'ga', 'cf', 'gq', 'xyz', 'top', 'club', 'work',
    'buzz', 'info', 'online', 'site', 'website', 'space', 'pw',
    'cc', 'ws', 'link', 'click', 'download', 'stream', 'racing',
    'win', 'bid', 'loan', 'trade', 'date', 'review', 'party',
}


def having_ip_address(url):
    """Check if URL contains an IP address."""
    try:
        host = urlparse(url).netloc.split(':')[0]
        ipaddress.ip_address(host)
        return 1
    except:
        return 0


def count_dots(url):
    return url.count('.')


def count_slashes(url):
    return url.count('/')


def count_special_chars(url):
    return url.count('@') + url.count('-') + url.count('_')


def url_length(url):
    return len(url)


def is_https(url):
    return 1 if urlparse(url).scheme == 'https' else 0


def has_suspicious_tld(url):
    """Check if the URL uses a suspicious/free TLD often used in phishing."""
    ext = tldextract.extract(url)
    return 1 if ext.suffix.lower() in SUSPICIOUS_TLDS else 0


def num_digits_in_domain(url):
    """Count digits in the domain name (phishing domains often have random digits)."""
    ext = tldextract.extract(url)
    domain = ext.domain
    return sum(c.isdigit() for c in domain)


def url_entropy(url):
    """Calculate Shannon entropy of the URL string (higher = more random/suspicious)."""
    if not url:
        return 0.0
    freq = Counter(url)
    length = len(url)
    entropy = -sum((count / length) * math.log2(count / length) for count in freq.values())
    return round(entropy, 4)


def extract_features_from_url(url):
    """Extract a dictionary of features for a single URL."""
    parsed = urlparse(url)
    ext = tldextract.extract(url)
    domain = ext.domain + '.' + ext.suffix if ext.suffix else ext.domain
    path = parsed.path
    query = parsed.query

    features = {
        'url_length': len(url),
        'num_dots': count_dots(url),
        'num_slashes': count_slashes(url),
        'num_special': count_special_chars(url),
        'has_ip': having_ip_address(url),
        'is_https': is_https(url),
        'domain_length': len(domain),
        'path_length': len(path),
        'query_length': len(query),
        'num_subdomains': len(ext.subdomain.split('.')) if ext.subdomain else 0,
        'has_suspicious_tld': has_suspicious_tld(url),
        'num_digits_in_domain': num_digits_in_domain(url),
        'url_entropy': url_entropy(url),
    }
    # Additional heuristics
    features['has_at'] = 1 if '@' in url else 0
    features['double_slash_redirect'] = 1 if url.find('//', 7) != -1 else 0  # after protocol
    return features


def extract_features_dataframe(df):
    """Apply feature extraction to a DataFrame with 'url' column."""
    feature_list = []
    for idx, row in df.iterrows():
        feats = extract_features_from_url(row['url'])
        feats['label'] = row['label']
        feature_list.append(feats)
    return pd.DataFrame(feature_list)


def main():
    # Load dataset
    try:
        df = pd.read_csv('urls_dataset.csv')
    except FileNotFoundError:
        print("urls_dataset.csv not found. Run data_collection.py first.")
        return

    print(f"Loaded {len(df)} URLs from dataset.")
    print(f"  - Legitimate: {len(df[df['label'] == 0])}")
    print(f"  - Phishing:   {len(df[df['label'] == 1])}")

    print("\nExtracting features...")
    features_df = extract_features_dataframe(df)
    features_df.to_csv('features.csv', index=False)
    print(f"Features saved to features.csv. Shape: {features_df.shape}")
    print(f"Feature columns: {list(features_df.columns)}")

    # Show example for 5 sample URLs
    print("\nSample features for 5 URLs:")
    sample = df.sample(min(5, len(df)), random_state=42)
    for _, row in sample.iterrows():
        feats = extract_features_from_url(row['url'])
        label_str = "PHISHING" if row['label'] == 1 else "LEGIT"
        print(f"  [{label_str}] {row['url'][:60]}...")
        for k, v in feats.items():
            print(f"    {k}: {v}")
        print()


if __name__ == "__main__":
    main()