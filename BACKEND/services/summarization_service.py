import requests

# --------------------------------------------------
# OLLAMA CONFIG
# --------------------------------------------------
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "mistral:7b-instruct-q4_k_m"
TIMEOUT = 300


# --------------------------------------------------
# SUMMARY GENERATOR (Upgraded)
# --------------------------------------------------
def generate_conclusion_summary(
    text: str,
    final_verdict: str,
    evidence_verdict: dict,
    fusion_reason: str,
    claim_year=None
):
    """
    Generates a natural, professional, human-style
    fact-checking conclusion summary.
    """

    ev_summary = evidence_verdict.get("evidence_grounded_summary", "")
    ev_explanation = evidence_verdict.get("explanation", "")

    year_instruction = ""
    if claim_year:
        year_instruction = (
            f"The claim specifically refers to the year {claim_year}. "
            f"You MUST explicitly mention {claim_year} in your explanation "
            f"and must not reference events from other years."
        )

    prompt = f"""
You are a professional fact-checking assistant.

User claim:
"{text}"

Final verdict:
{final_verdict}

Evidence explanation:
{ev_explanation}

Evidence-based reasoning:
{ev_summary}

Fusion reasoning:
{fusion_reason}

{year_instruction}

TASK:
Write a clear, well-structured, human-style explanation explaining why
the claim is {final_verdict}.

Requirements:
- 3 to 5 sentences
- Must mention the claim explicitly
- Must explain reasoning clearly
- Must reference the key evidence findings
- Must align with the final verdict
- Must sound natural and professional
- Do NOT mention AI, systems, or models
- Do NOT add new facts beyond provided reasoning
"""

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.15,
            "num_predict": 160,
            "top_p": 0.9
        }
    }

    try:
        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=TIMEOUT
        )
        response.raise_for_status()

        generated_summary = response.json().get("response", "").strip()

        if not generated_summary:
            raise ValueError("Empty summary")

        return generated_summary

    except Exception:
        # Safe fallback (never break frontend)
        verdict_lower = final_verdict.lower()

        if claim_year:
            return (
                f"The claim \"{text}\" referring to the year {claim_year} is {verdict_lower}. "
                f"After reviewing reliable evidence and factual records from {claim_year}, "
                f"the available information does not support the statement. "
                f"Therefore, the final verdict is {final_verdict}."
            )

        return (
            f"The claim \"{text}\" is {verdict_lower}. "
            f"Based on a review of credible information and established facts, "
            f"the evidence does not sufficiently support the statement. "
            f"Therefore, the final verdict is {final_verdict}."
        )
