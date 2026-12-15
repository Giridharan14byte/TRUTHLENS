from datetime import datetime
from database import news_collection, evidence_collection, analytics_collection
from utils.hash import get_claim_hash
import uuid

def check_cache(claim):
    claim_hash = get_claim_hash(claim)

    record = news_collection.find_one({
        "claim_hash": claim_hash,
        "status": "COMPLETED"
    })

    return record


def create_request(claim):
    request_id = str(uuid.uuid4())
    claim_hash = get_claim_hash(claim)

    news_collection.insert_one({
        "_id": request_id,
        "claim": claim,
        "claim_hash": claim_hash,
        "timestamp": datetime.utcnow(),
        "status": "RECEIVED"
    })

    return request_id, claim_hash


def save_ai_result(request_id, ai_verdict, confidence, explainability):
    news_collection.update_one(
        {"_id": request_id},
        {"$set": {
            "ai_verdict": ai_verdict,
            "ai_confidence": confidence,
            "explainability": explainability,
            "status": "AI_DONE"
        }}
    )


def save_final_result(request_id, final_output):
    news_collection.update_one(
        {"_id": request_id},
        {"$set": {
            **final_output,
            "status": "COMPLETED"
        }}
    )


def save_evidence(request_id, claim, evidence_list):
    evidence_collection.insert_one({
        "request_id": request_id,
        "claim": claim,
        "evidence": evidence_list,   # even if empty
        "timestamp": datetime.utcnow()
    })


def save_analytics(request_id, latency, success):
    analytics_collection.insert_one({
        "request_id": request_id,
        "latency_seconds": latency,
        "success": success,
        "timestamp": datetime.utcnow()
    })
