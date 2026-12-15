# services/explain_claim.py

import torch
import shap
import numpy as np
from transformers import AutoTokenizer, AutoModelForSequenceClassification

# -------------------------
# MODEL CONFIG
# -------------------------
MODEL_NAME = "roberta-base-openai-detector"
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForSequenceClassification.from_pretrained(MODEL_NAME)
model.to(DEVICE)
model.eval()

LABEL_MAP = {
    0: "FALSE",
    1: "PARTIALLY_TRUE",
    2: "TRUE"
}

# -------------------------
# SHAP-compatible prediction
# -------------------------
def predict_proba(texts):
    # Ensure texts is a list of strings
    if isinstance(texts, str):
        texts = [texts]
    texts = [t if t is not None else "" for t in texts]

    inputs = tokenizer(
        texts,
        padding=True,
        truncation=True,
        max_length=128,  # shorter for speed
        return_tensors="pt"
    ).to(DEVICE)

    with torch.no_grad():
        outputs = model(**inputs)

    probs = torch.softmax(outputs.logits, dim=1)
    return probs.cpu().numpy()


# -------------------------
# MAIN EXPLAINABILITY FUNCTION
# -------------------------
def explain_claim(text: str):
    if not text or not text.strip():
        return []

    # -------------------------------
    # Tokenize (preserve alignment)
    # -------------------------------
    tokens = tokenizer.tokenize(text)
    if not tokens:
        return []

    # -------------------------------
    # SHAP Explainer (Gradient-based, fast)
    # -------------------------------
    explainer = shap.GradientExplainer(model, masker=shap.maskers.Text(tokenizer, max_samples=20))

    # Catch any None / invalid input
    safe_text = text if isinstance(text, str) else ""

    shap_values = explainer.shap_values([safe_text])

    # -------------------------------
    # Model prediction
    # -------------------------------
    probs = predict_proba(safe_text)[0]
    pred_class = int(np.argmax(probs))
    pred_label = LABEL_MAP[pred_class]

    # GradientExplainer returns list of arrays per class
    token_importance = shap_values[pred_class][0]  # shape: (num_tokens,)

    # -------------------------------
    # Build explainability output
    # -------------------------------
    explanations = []
    for token, importance in zip(tokens, token_importance):
        effect = "supports" if importance >= 0 else "contradicts"
        explanations.append({
            "token": token.replace("Ġ", ""),  # RoBERTa spacing fix
            "importance": round(abs(float(importance)), 4),
            "effect": effect
        })

    # -------------------------------
    # Normalize importance
    # -------------------------------
    total = sum(x["importance"] for x in explanations)
    if total > 0:
        for x in explanations:
            x["importance"] = round(x["importance"] / total, 4)

    return explanations
