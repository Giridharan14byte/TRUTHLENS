from transformers import pipeline

classifier = pipeline(
    "sentiment-analysis",
    model="distilbert-base-uncased-finetuned-sst-2-english"
)

def classify_text(text: str):
    result = classifier(text)[0]
    return {
        "label": result["label"],
        "confidence": float(result["score"])
    }
