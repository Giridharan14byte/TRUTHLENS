import asyncio
import aiohttp
import feedparser
import re
import wikipediaapi
from sentence_transformers import SentenceTransformer, util
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS
from bson import ObjectId
from rank_bm25 import BM25Okapi

# =====================================================
# MODEL
# =====================================================
model = SentenceTransformer("all-MiniLM-L6-v2")

SIMILARITY_THRESHOLD = 0.45
MAX_EVIDENCE = 12

# =====================================================
# API KEYS
# =====================================================
NEWS_API_KEY = "c799b6f2d67c4c3f9f77f249bd280629"
GNEWS_API_KEY = "fde472eb0d2fd4da3c3d46fd7eb7cbaa"
FACTCHECK_API_KEY = "AIzaSyB-jj53GmNfyvUt6tbhVnhNzCfbnPNsSKo"

SERPAPI_KEY = "ab4c4454196ad3bad2018eb5107f231c17fc18ffa538345389ad6f4c2f4b6a3d"
GOOGLE_CSE_ID = "1511f714bd97348a9"
GOOGLE_CSE_KEY = "AIzaSyASjAn1hJ4HatXyfVKO2Wl-e2DzIvh6sVQ"

# =====================================================
# WIKIPEDIA
# =====================================================
wiki = wikipediaapi.Wikipedia(
    user_agent="TruthLens/1.0",
    language="en"
)

# =====================================================
# RSS FEEDS
# =====================================================
RSS_FEEDS = [
    "https://feeds.bbci.co.uk/news/rss.xml",
    "https://www.indianexpress.com/section/news/feed/",
    "https://www.thehindu.com/news/feeder/default.rss",
    "https://timesofindia.indiatimes.com/rssfeedstopstories.cms",
    "https://www.ndtv.com/rss",
    "https://www.oneindia.com/rss/feeds/oneindia-fb.xml",
    "https://hindi.oneindia.com/rss/feeds/hindi-news-fb.xml",
    "https://telugu.oneindia.com/rss/feeds/telugu-news-fb.xml",
    "https://www.hindutamil.in/rss",
]

# =====================================================
# STOPWORDS
# =====================================================
CUSTOM_STOPWORDS = {"said","says","say","today","breaking","news","video"}
STOPWORDS = ENGLISH_STOP_WORDS.union(CUSTOM_STOPWORDS)

# =====================================================
# UTILITIES
# =====================================================
def extract_years(*texts):
    years = set()
    for t in texts:
        if t:
            years.update(re.findall(r"(19\d{2}|20\d{2})", str(t)))
    return list(map(int, years))

def extract_keywords(text, max_keywords=6):
    tokens = re.findall(r"[a-zA-Z]{3,}", text.lower())
    tokens = [t for t in tokens if t not in STOPWORDS]
    return list(dict.fromkeys(tokens))[:max_keywords]

def extract_sentences(article):
    text = f"{article.get('title','')} {article.get('description','')}"
    parts = re.split(r"[.?!]", text)
    return [p.strip() for p in parts if len(p.split()) >= 6]


# =====================================================
# FETCH FUNCTIONS (ASYNC)
# =====================================================
async def fetch_json(session, url, params=None):
    try:
        async with session.get(url, params=params, timeout=15) as resp:
            return await resp.json()
    except:
        return {}

async def fetch_wikipedia(query):
    results = []
    for q in [query] + [f"{query} {y}" for y in extract_years(query)]:
        try:
            page = wiki.page(q)
            if page.exists():
                results.append({
                    "title": page.title,
                    "description": page.summary[:2000],
                    "url": page.fullurl,
                    "source": "wikipedia",
                    "credibility": 0.95,
                })
        except:
            pass
    return results

async def fetch_factcheck_api(session, query):
    results = []

    url = "https://factchecktools.googleapis.com/v1alpha1/claims:search"

    params = {
        "query": query,
        "languageCode": "en",
        "pageSize": 10,
        "key": FACTCHECK_API_KEY,
    }

    data = await fetch_json(session, url, params)

    for claim in data.get("claims", []):
        for review in claim.get("claimReview", []):
            results.append({
                "title": review.get("title"),
                "description": review.get("textualRating"),
                "url": review.get("url"),
                "source": review.get("publisher", {}).get("name", "factcheck"),
                "credibility": 0.95,  # High trust
            })

    return results

async def fetch_gdelt(session, keywords):
    results = []
    query = " ".join(keywords)

    url = "https://api.gdeltproject.org/api/v2/doc/doc"
    params = {
        "query": query,
        "mode": "artlist",
        "maxrecords": 50,
        "format": "json"
    }

    data = await fetch_json(session, url, params)

    for item in data.get("articles", []):
        results.append({
            "title": item.get("title"),
            "description": item.get("seendate", ""),
            "url": item.get("url"),
            "source": "gdelt",
            "credibility": 0.75,
        })

    return results

async def fetch_newsapi(session, keywords):
    results = []
    url = f"https://newsapi.org/v2/everything?q={' '.join(keywords)}&pageSize=30&apiKey={NEWS_API_KEY}"
    data = await fetch_json(session, url)
    for a in data.get("articles", []):
        results.append({
            "title": a.get("title"),
            "description": a.get("description"),
            "url": a.get("url"),
            "source": "newsapi",
            "credibility": 0.7,
        })
    return results

async def fetch_gnews(session, keywords):
    results = []
    url = f"https://gnews.io/api/v4/search?q={' '.join(keywords)}&lang=en&max=30&token={GNEWS_API_KEY}"
    data = await fetch_json(session, url)
    for a in data.get("articles", []):
        results.append({
            "title": a.get("title"),
            "description": a.get("description"),
            "url": a.get("url"),
            "source": "gnews",
            "credibility": 0.7,
        })
    return results

async def fetch_serpapi(session, query):
    results = []
    url = "https://serpapi.com/search"
    params = {"q": query, "engine": "google", "num": 20, "api_key": SERPAPI_KEY}
    data = await fetch_json(session, url, params)
    for r in data.get("organic_results", []):
        results.append({
            "title": r.get("title"),
            "description": r.get("snippet"),
            "url": r.get("link"),
            "source": "serpapi",
            "credibility": 0.85
        })
    return results

async def fetch_google_cse(session, query):
    results = []
    url = "https://www.googleapis.com/customsearch/v1"
    params = {"q": query, "cx": GOOGLE_CSE_ID, "key": GOOGLE_CSE_KEY, "num": 10}
    data = await fetch_json(session, url, params)
    for item in data.get("items", []):
        results.append({
            "title": item.get("title"),
            "description": item.get("snippet"),
            "url": item.get("link"),
            "source": "google_cse",
            "credibility": 0.85
        })
    return results

async def fetch_rss(keywords):
    results = []
    for feed in RSS_FEEDS:
        try:
            data = feedparser.parse(feed)
            for e in data.entries[:25]:
                text = f"{e.title} {e.get('summary','')}".lower()
                if any(k in text for k in keywords):
                    results.append({
                        "title": e.title,
                        "description": e.get("summary"),
                        "url": e.link,
                        "source": "rss",
                        "credibility": 0.65,
                    })
        except:
            pass
    return results


def filter_by_claim_year(articles, claim_year):
    if not claim_year:
        return articles

    strict = []
    loose = []

    for a in articles:
        years = extract_years(a.get("title"), a.get("description"))
        a["years"] = years

        if claim_year in years:
            strict.append(a)
        elif any(abs(y - claim_year) <= 1 for y in years):
            loose.append(a)

    # If we have perfect matches → use them
    if strict:
        return strict

    # Else allow ±1 year (sports finals spill into next year sometimes)
    if loose:
        return loose

    # If nothing matched → better return empty than wrong year
    return []


# =====================================================
# MAIN ASYNC EVIDENCE PIPELINE
# =====================================================
async def fetch_evidence(query: str, claim_year: int | None = None):
    keywords = extract_keywords(query)
    if not keywords:
        return []

    async with aiohttp.ClientSession() as session:
        tasks = [
            fetch_wikipedia(query),
            fetch_factcheck_api(session, query),
            fetch_newsapi(session, keywords),
            fetch_gnews(session, keywords),
            fetch_gdelt(session, keywords), 
            fetch_serpapi(session, query),
            fetch_google_cse(session, query),
            fetch_rss(keywords)
        ]
        results = await asyncio.gather(*tasks)

    # Flatten
    articles = [item for sublist in results for item in sublist]
    


    # BM25 + semantic scoring
    corpus = [f"{a.get('title','')} {a.get('description','')}" for a in articles]
    tokenized = [c.lower().split() for c in corpus]
    bm25 = BM25Okapi(tokenized)
    bm25_scores = bm25.get_scores(query.lower().split())

    query_embedding = model.encode(query, convert_to_tensor=True)
    evidence = []

    for idx, article in enumerate(articles):
        for sent in extract_sentences(article):
            sent_emb = model.encode(sent, convert_to_tensor=True)
            semantic = util.cos_sim(query_embedding, sent_emb).item()
            keyword = bm25_scores[idx] / 10.0
            final = 0.6 * semantic + 0.4 * keyword
            if final >= SIMILARITY_THRESHOLD:
                evidence.append({
                    "_id": str(ObjectId()),
                    "title": article.get("title"),
                    "text": sent,
                    "url": article.get("url"),
                    "source": article.get("source"),
                    "similarity": round(final, 3),
                    "credibility": article.get("credibility"),
                    "years": extract_years(sent, article.get("title"))
                })

    evidence.sort(key=lambda x: (x["similarity"], x["credibility"]), reverse=True)
    return evidence[:MAX_EVIDENCE]
