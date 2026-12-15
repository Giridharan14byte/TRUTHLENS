import hashlib
from datetime import datetime
from db.mongo import evidence_collection


def hash_text(title, text):
    raw = (title or "") + (text or "")
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def save_evidence(item):
    hash_val = hash_text(item.get("title"), item.get("text"))

    existing = evidence_collection.find_one({"hash": hash_val})
    if existing:
        return existing["_id"]

    doc = {
        "title": item.get("title"),
        "text": item.get("text"),
        "url": item.get("url"),
        "source": item.get("source"),
        "language": item.get("language", "en"),
        "similarity_score": item.get("similarity"),
        "published_at": item.get("published_at"),
        "fetched_at": datetime.utcnow(),
        "hash": hash_val
    }

    return evidence_collection.insert_one(doc).inserted_id
