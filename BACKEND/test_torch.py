import torch
from transformers import pipeline

classifier = pipeline(
    "text-classification",
    model="distilbert-base-uncased-finetuned-sst-2-english",
    device=-1  # CPU only
)

def classify_text(text: str):
    result = classifier(text)
    return result
