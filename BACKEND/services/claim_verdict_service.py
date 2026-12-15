import torch
import numpy as np
from transformers import AutoTokenizer, AutoModelForSequenceClassification

# ------------------------------------
# MiniLM (Fast TruthLens Claim Model)
# ------------------------------------
MODEL_NAME = "cross-encoder/nli-MiniLM2-L6-H768"
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForSequenceClassification.from_pretrained(MODEL_NAME)
model.to(DEVICE)
model.eval()

# NLI labels → TruthLens labels
LABEL_MAP = {
    0: "FALSE",            # contradiction
    1: "PARTIALLY_TRUE",   # neutral
    2: "TRUE"             # entailment
}

# ------------------------------------
# Claim Verdict
# ------------------------------------
def predict_claim_verdict(text: str):
    if not text or not text.strip():
        return {
            "ai_verdict": "UNCERTAIN",
            "confidence": 0.0,
            "model": "MiniLM"
        }

    inputs = tokenizer(
        text,
        return_tensors="pt",
        truncation=True,
        padding=True,
        max_length=128
    )

    inputs = {k: v.to(DEVICE) for k, v in inputs.items()}

    with torch.no_grad():
        logits = model(**inputs).logits

    probs = torch.softmax(logits, dim=1)[0].cpu().numpy()
    idx = int(np.argmax(probs))

    return {
        "ai_verdict": LABEL_MAP[idx],
        "confidence": round(float(probs[idx]), 4),
        "model": "MiniLM",
        "probabilities": {
            "FALSE": round(float(probs[0]), 4),
            "PARTIALLY_TRUE": round(float(probs[1]), 4),
            "TRUE": round(float(probs[2]), 4)
        }
    }
