# services/multilingual_factcheck.py

from services.language_service import detect_language
from services.translation_service import translate_to_english
from services.evidence_service import fetch_evidence
from services.evaluation_service import evaluate_result
from services.summarization_service import summarize_news


# -----------------------------
# SAFETY HELPERS
# -----------------------------
def as_dict(value, default=None):
    if isinstance(value, dict):
        return value
    return default or {}


def as_list(value):
    if isinstance(value, list):
        return value
    if isinstance(value, dict):
        return [value]
    return []


async def multilingual_fact_check(text: str):
    """
    Standalone multilingual fact-checking unit.
    Safe against malformed or list-based returns.
    """

    # --------------------------------------------------
    # 1. Language detection
    # --------------------------------------------------
    detected_language = detect_language(text) or "unknown"

    # --------------------------------------------------
    # 2. Translation
    # --------------------------------------------------
    translated_text = translate_to_english(text, detected_language)
    if not translated_text:
        translated_text = text

    # --------------------------------------------------
    # 3. Fetch evidence
    # --------------------------------------------------
    raw_evidence = fetch_evidence(translated_text)
    evidence = as_list(raw_evidence)

    # --------------------------------------------------
    # 4. Evaluation (safe)
    # --------------------------------------------------
    raw_evaluation = evaluate_result(evidence)
    evaluation = as_dict(raw_evaluation)

    truth_verdict = evaluation.get("truth_verdict", "UNCERTAIN")
    confidence_score = evaluation.get("confidence_score", 0.5)
    reason = evaluation.get("reason", "Insufficient evidence.")
    evaluation_meta = evaluation.get("evaluation", {})

    # --------------------------------------------------
    # 5. Summary generation (safe)
    # --------------------------------------------------
    try:
        summary = summarize_news(
            evidence_list=evidence,
            topic=translated_text
        )
    except Exception:
        summary = "Unable to generate summary from available evidence."

    # --------------------------------------------------
    # 6. Final structured output
    # --------------------------------------------------
    return {
        "detected_language": detected_language,
        "translated_text": translated_text,

        "evidence_count": len(evidence),
        "evidence": evidence,

        "truth_verdict": truth_verdict,
        "confidence_score": confidence_score,
        "reason": reason,
        "evaluation": evaluation_meta,

        "summary": summary
    }
