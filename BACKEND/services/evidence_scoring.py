def compute_evidence_score(evidence_list):
    if not evidence_list:
        return None, 0

    score = 0
    for e in evidence_list:
        score += e["similarity"] * e["credibility"]

    avg = score / len(evidence_list)

    if avg > 0.78:
        verdict = "TRUE"
    elif avg > 0.58:
        verdict = "PARTIALLY_TRUE"
    elif avg > 0.40:
        verdict = "FALSE"
    else:
        verdict = "UNCERTAIN"

    return verdict, round(avg, 3)
