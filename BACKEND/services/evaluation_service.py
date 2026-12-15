def evaluate_result(result: dict):
    evidence_count = result.get("evidence_count", 0)

    return {
        "verdict": result.get("truth_verdict"),
        "confidence": result.get("confidence_score"),
        "temporal_match": result.get("temporal_validation", {}).get("match"),
        "evidence_count": evidence_count,
        "passed_threshold": result.get("confidence_score", 0) >= 0.6 and evidence_count > 2
    }
