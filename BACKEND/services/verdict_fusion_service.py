def fuse_verdicts(ai_verdict, evidence_verdict, evidence_reasoning=""):

    ai = ai_verdict.upper()
    ev = evidence_verdict.upper()

    if ev in {"TRUE", "FALSE"}:
        return {
        "final_verdict": ev,
        "reason": "Evidence-based or world-knowledge verification",
        "authority": "TRUTHLENS_ENGINE"
    }

    return {
        "final_verdict": ai,
        "reason": "Evidence inconclusive, fallback to AI model",
        "authority": "AI_BACKUP"
    }
