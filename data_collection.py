"""
data_collection.py
Collect phishing URLs from PhishTank & OpenPhish, legitimate URLs from a sample list.
Saves cleaned dataset to urls_dataset.csv.
"""

import requests
import csv
import pandas as pd
import time
from urllib.parse import urlparse

PHISHTANK_URL = "http://data.phishtank.com/data/online-valid.csv"
OPENPHISH_URL = "https://openphish.com/feed.txt"
ALEXA_TOP_1M = "http://s3.amazonaws.com/alexa-static/top-1m.csv.zip"  # optional

def fetch_phishtank():
    """Download PhishTank verified phishing URLs."""
    try:
        df = pd.read_csv(PHISHTANK_URL)
        # PhishTank CSV columns: phish_id, url, phish_detail_url, ...
        urls = df['url'].dropna().tolist()
        print(f"Fetched {len(urls)} URLs from PhishTank")
        return urls
    except Exception as e:
        print(f"PhishTank fetch error: {e}")
        return []

def fetch_openphish():
    """Download OpenPhish feed (plaintext list)."""
    try:
        resp = requests.get(OPENPHISH_URL, timeout=10)
        urls = resp.text.strip().split('\n')
        urls = [u.strip() for u in urls if u.strip()]
        print(f"Fetched {len(urls)} URLs from OpenPhish")
        return urls
    except Exception as e:
        print(f"OpenPhish fetch error: {e}")
        return []

def fetch_legitimate_urls():
    """
    Get legitimate URLs.
    For demo purposes, we use a built-in list of popular websites.
    In production, download Alexa top 1M (commented below).
    """
    # Built-in fallback list
    legit = [
        "https://www.google.com",
        "https://www.youtube.com",
        "https://www.facebook.com",
        "https://www.amazon.com",
        "https://www.wikipedia.org",
        "https://www.twitter.com",
        "https://www.instagram.com",
        "https://www.linkedin.com",
        "https://www.netflix.com",
        "https://www.microsoft.com",
        "https://www.apple.com",
        "https://www.nytimes.com",
        "https://www.github.com",
        "https://www.stackoverflow.com",
        "https://www.quora.com",
    ]
    # Optional: fetch Alexa CSV (requires unzip and pandas)
    # try:
    #     df = pd.read_csv(ALEXA_TOP_1M, compression='zip', header=None, names=['rank','domain'])
    #     domains = df['domain'].head(1000).tolist()
    #     legit = ['http://' + d for d in domains]
    # except: pass
    print(f"Using {len(legit)} legitimate URLs (sample list)")
    return legit

def is_valid_url(url):
    """Basic URL validation."""
    try:
        result = urlparse(url)
        return all([result.scheme, result.netloc])
    except:
        return False

def clean_urls(url_list, label):
    """Deduplicate, validate, and create DataFrame."""
    cleaned = []
    seen = set()
    for u in url_list:
        u = u.strip()
        if not u or u in seen:
            continue
        if not u.startswith(('http://', 'https://')):
            u = 'http://' + u
        if is_valid_url(u):
            cleaned.append({'url': u, 'label': label})
            seen.add(u)
    return cleaned

def main():
    print("Collecting phishing URLs...")
    phish_urls = fetch_phishtank() + fetch_openphish()
    phish_data = clean_urls(phish_urls, label=1)
    print(f"Cleaned phishing URLs: {len(phish_data)}")

    print("Collecting legitimate URLs...")
    legit_urls = fetch_legitimate_urls()
    legit_data = clean_urls(legit_urls, label=0)
    print(f"Cleaned legitimate URLs: {len(legit_data)}")

    # Combine and balance (if possible)
    all_data = phish_data + legit_data
    df = pd.DataFrame(all_data)

    # Optional: balance classes by sampling
    min_count = min(df['label'].value_counts())
    if min_count > 0:
        df_balanced = df.groupby('label').apply(lambda x: x.sample(min_count, random_state=42)).reset_index(drop=True)
    else:
        df_balanced = df

    df_balanced.to_csv('urls_dataset.csv', index=False)
    print(f"Dataset saved to urls_dataset.csv with {len(df_balanced)} rows.")
    print(df_balanced['label'].value_counts())

if __name__ == "__main__":
    main()