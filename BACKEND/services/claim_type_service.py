from transformers import pipeline

classifier = pipeline(
    "zero-shot-classification",
    model="facebook/bart-large-mnli"
)

LABELS = [
    "politics",
    "sports",
    "health",
    "finance",
    "entertainment",
    "technology",
    "general news"
]

KEYWORD_RULES = {
    "sports": ["ipl", "match", "won", "score", "tournament", "player"],
    "politics": ["government", "election", "minister", "policy", "party"],
    "health": ["covid", "disease", "vaccine", "health", "doctor"],
    "finance": ["stock", "market", "shares", "rupee", "economy"],
    "technology": ["ai", "software", "app", "tech", "iphone"],
    "entertainment": ["movie", "actor", "film", "song", "trailer"]
}


def rule_based_type(text: str):
    text = text.lower()
    for label, words in KEYWORD_RULES.items():
        if any(w in text for w in words):
            return label
    return None


def classify_claim_type(text: str):
    rule = rule_based_type(text)
    if rule:
        return {
            "type": rule,
            "confidence": 0.75,
            "method": "rule"
        }

    result = classifier(text, LABELS)

    return {
        "type": result["labels"][0],
        "confidence": round(result["scores"][0], 3),
        "method": "ml"
    }
