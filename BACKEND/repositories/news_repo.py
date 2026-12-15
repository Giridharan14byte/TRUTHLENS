from datetime import datetime
from db.mongo import news_collection


def save_news_result(data):
    doc = {
        "input_text": data["input_text"],
        "detected_language": data["detected_language"],
        "translated_text": data["translated_text"],

        "sentiment": data["sentiment"],
        "shap_explanation": data.get("shap_explanation", []),

        "truth_verdict": {
            "label": data["truth_verdict"],
            "confidence": data["confidence_score"],
            "reason": data["reason"]
        },

        "evidence_ids": data.get("evidence_ids", []),
        "evidence_count": data.get("evidence_count", 0),

        "summary": data.get("summary", ""),

        "created_at": datetime.utcnow(),
        "model_version": "v1.2",
        "api_version": "v1"
    }

    return news_collection.insert_one(doc).inserted_id
