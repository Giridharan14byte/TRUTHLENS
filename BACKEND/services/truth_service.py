def compute_truth_verdict(similarity_results, sentiment_label):
    if not similarity_results:
        return {
            "verdict": "UNVERIFIED",
            "confidence": 0.25,
            "reason": "No matching evidence found."
        }

    avg_similarity = sum(e["similarity"] for e in similarity_results) / len(similarity_results)
    avg_credibility = sum(e.get("credibility", 0.6) for e in similarity_results) / len(similarity_results)

    confidence = round((avg_similarity * 0.65 + avg_credibility * 0.35), 3)

    if confidence >= 0.75:
        verdict = "TRUE"
        reason = "Multiple reliable sources strongly support the claim."
    elif confidence >= 0.55:
        verdict = "PARTIALLY TRUE"
        reason = "Some evidence supports the claim, but coverage is limited."
    elif confidence >= 0.4:
        verdict = "UNCERTAIN"
        reason = "Evidence is weak or inconsistent."
    else:
        verdict = "LIKELY FALSE"
        reason = "Very limited or low-quality supporting evidence."

    return {
        "verdict": verdict,
        "confidence": confidence,
        "reason": reason
    }
