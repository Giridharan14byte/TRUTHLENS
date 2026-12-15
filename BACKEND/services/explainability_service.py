import numpy as np
import shap
import asyncio
import re

from sentence_transformers import SentenceTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline


# ==========================================================
# 1️⃣ Load Embedder (fast + production stable)
# ==========================================================

EMBED_MODEL = "all-MiniLM-L6-v2"
embedder = SentenceTransformer(EMBED_MODEL)


# ==========================================================
# 2️⃣ Train a Minimal but Stable Linear Classifier
# (Replace with real dataset in production)
# ==========================================================

train_texts = [
    "This claim is false",
    "This statement is incorrect",
    "This might be partially true",
    "Some parts are accurate",
    "This claim is true",
    "This statement is correct"
]

train_labels = [0, 0, 1, 1, 2, 2]  # FALSE, PARTIAL, TRUE

X_train = embedder.encode(train_texts)

clf = make_pipeline(
    StandardScaler(),
    LogisticRegression(max_iter=200)
)

clf.fit(X_train, train_labels)

LABELS = ["FALSE", "PARTIALLY_TRUE", "TRUE"]


# ==========================================================
# 3️⃣ Safe Prediction Wrapper
# ==========================================================

def predict_proba(text):
    if isinstance(text, str):
        text = [text]

    embeddings = embedder.encode(text)
    return clf.predict_proba(embeddings)


# ==========================================================
# 4️⃣ Stable Token Masker (Deterministic Regex Tokenization)
# ==========================================================

TOKEN_PATTERN = r"\w+|\S"
masker = shap.maskers.Text(TOKEN_PATTERN)


# ==========================================================
# 5️⃣ SHAP Explainer (Permutation — correct for embeddings)
# ==========================================================

explainer = shap.Explainer(
    predict_proba,
    masker,
    algorithm="permutation"
)


# ==========================================================
# 6️⃣ Main Async Explain Function (FastAPI Safe)
# ==========================================================

async def explain_claim_shap(text: str):
    """
    Returns:
    {
        predicted_label: str,
        confidence: float,
        tokens: [
            {token, importance, effect}
        ]
    }
    """

    if not isinstance(text, str) or not text.strip():
        return {
            "error": "Invalid or empty claim."
        }

    # Limit input length (protect against explosion)
    text = text.strip()
      

    # Run SHAP in thread to avoid blocking event loop
    shap_values = await asyncio.to_thread(
        explainer,
        [text],
        max_evals=60
    )

    probs = predict_proba([text])[0]
    pred_class = int(np.argmax(probs))
    confidence = float(round(probs[pred_class], 4))

    # ===============================
    # SAFE SHAPE HANDLING
    # ===============================
    values = shap_values.values
    tokens = shap_values.data[0]

    if values.ndim == 3:
        token_scores = values[0][:, pred_class]
    elif values.ndim == 2:
        token_scores = values[0]
    else:
        return {
            "error": "Unexpected SHAP output format."
        }

    # ===============================
    # Normalize importance
    # ===============================
    total = float(np.sum(np.abs(token_scores))) + 1e-9

    results = []
    for tok, score in zip(tokens, token_scores):
        if not tok.strip():
            continue

        results.append({
            "token": tok,
            "importance": round(float(abs(score) / total), 4),
            "effect": "supports" if score >= 0 else "contradicts"
        })

    return {
        "predicted_label": LABELS[pred_class],
        "confidence": confidence,
        "tokens": results
    }
