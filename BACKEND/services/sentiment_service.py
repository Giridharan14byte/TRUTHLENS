from transformers import pipeline

_classifier = pipeline(
    "text-classification",
    model="cardiffnlp/twitter-roberta-base-sentiment",
    top_k=None
)

LABEL_MAP = {
    "LABEL_0": "NEGATIVE",
    "LABEL_1": "NEUTRAL",
    "LABEL_2": "POSITIVE"
}


def analyze_sentiment(text: str):
    preds = _classifier(text)[0]

    best = max(preds, key=lambda x: x["score"])

    return {
        "label": LABEL_MAP.get(best["label"], "NEUTRAL"),
        "confidence": round(float(best["score"]), 4),
        "distribution": [
            {
                "label": LABEL_MAP.get(p["label"], p["label"]),
                "score": round(float(p["score"]), 4)
            }
            for p in preds
        ]
    }
