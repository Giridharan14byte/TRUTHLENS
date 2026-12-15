# services/source_credibility.py

from urllib.parse import urlparse

# Trust scores (can be expanded later)
SOURCE_CREDIBILITY_MAP = {
    "bbc.co.uk": 0.95,
    "bbc.com": 0.95,
    "reuters.com": 0.95,
    "apnews.com": 0.94,
    "thehindu.com": 0.92,
    "indianexpress.com": 0.9,
    "ndtv.com": 0.88,
    "economictimes.indiatimes.com": 0.85,
    "timesofindia.indiatimes.com": 0.82,
    "oneindia.com": 0.7,
    "hindutamil.in": 0.75,
    "news18.com": 0.75,
    "youtube.com": 0.3,
    "facebook.com": 0.2,
    "twitter.com": 0.2,
}

DEFAULT_CREDIBILITY = 0.6


def get_domain(url: str):
    try:
        return urlparse(url).netloc.replace("www.", "")
    except:
        return ""


def compute_source_credibility(url: str) -> float:
    if not url:
        return DEFAULT_CREDIBILITY

    domain = get_domain(url)

    for known, score in SOURCE_CREDIBILITY_MAP.items():
        if known in domain:
            return score

    return DEFAULT_CREDIBILITY
