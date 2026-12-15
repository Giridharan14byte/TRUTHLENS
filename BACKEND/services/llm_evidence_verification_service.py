import json
import re
import aiohttp
from typing import List, Dict

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "mistral:7b-instruct-q4_k_m"
TIMEOUT = 750


# ---------------------------------------------------------
# Correct Year Extraction
# ---------------------------------------------------------
def extract_years_from_text(text: str):
    return re.findall(r"\b(?:19|20)\d{2}\b", text)


# ---------------------------------------------------------
# Safe Evidence Reader
# ---------------------------------------------------------
def get_evidence_text(e: Dict):
    return (
        e.get("text")
        or e.get("summary")
        or e.get("snippet")
        or e.get("description")
        or ""
    )


# ---------------------------------------------------------
# Safer JSON extractor
# ---------------------------------------------------------
def extract_json(text):
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if not match:
        raise ValueError("No JSON found")
    return json.loads(match.group())


# ---------------------------------------------------------
# Evidence Cleaner
# ---------------------------------------------------------
def filter_relevant_evidence(text: str, evidence: List[Dict]):
    clean = []

    for e in evidence:
        txt = (e.get("title", "") + " " + get_evidence_text(e)).lower()

        # Remove only clear satire/parody
        if "satire site" in txt or "parody account" in txt:
            continue

        clean.append(e)

    clean.sort(
        key=lambda x: float(x.get("similarity", 0)),
        reverse=True
    )

    return clean[:6]


# ---------------------------------------------------------
# Advanced Prompt Builder (IMPROVED)
# ---------------------------------------------------------
def build_prompt(text: str, evidence: List[Dict], claim_year=None):

    if evidence:
        ev = "\n".join(
            f"- {e.get('title','')}: {get_evidence_text(e)[:350]}"
            for e in evidence[:4]
        )
    else:
        ev = "No articles retrieved. Use only well-established historical knowledge."

    year_instruction = ""
    if claim_year:
        year_instruction = (
            f"\nIMPORTANT: The claim specifically refers to the year {claim_year}. "
            f"Base your reasoning strictly on facts from that year."
        )

    return f"""
You are a professional fact-checking system.

CLAIM:
{text}

EVIDENCE:
{ev}

TASK:
1. Determine whether the claim is TRUE, PARTIALLY_TRUE, or FALSE.
2. Base your decision strictly on the provided evidence.
3. If evidence contradicts itself, analyze both sides and determine which is stronger.
4. Do NOT assume facts not supported by evidence.
5. If evidence is insufficient, reduce confidence accordingly.
{year_instruction}

REASONING RULES:
- Identify whether evidence SUPPORTS or CONTRADICTS the claim.
- Mention key factual points.
- Consider temporal consistency (year relevance).
- Avoid speculation.

OUTPUT FORMAT (STRICT JSON ONLY):
{{
  "evidence_verdict": "TRUE | PARTIALLY_TRUE | FALSE",
  "confidence": 0.0,
  "explanation": "Clear logical reasoning explaining why the claim is supported or contradicted.",
  "evidence_grounded_summary": "Professional 3-4 sentence summary referencing evidence findings and explaining final decision clearly."
}}

Do NOT output anything outside the JSON.
"""


# ---------------------------------------------------------
# Ollama Caller
# ---------------------------------------------------------
async def call_ollama(prompt):

    timeout = aiohttp.ClientTimeout(total=TIMEOUT)

    async with aiohttp.ClientSession(timeout=timeout) as session:
        async with session.post(
            OLLAMA_URL,
            json={
                "model": MODEL,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.2,
                    "num_predict": 220
                }
            },
        ) as resp:

            data = await resp.json()
            return data.get("response", "")


# ---------------------------------------------------------
# Weighted Evidence Fallback
# ---------------------------------------------------------
def auto_score(evidence):

    if not evidence:
        return ("UNKNOWN", 0.5)

    score = 0
    for e in evidence:
        score += float(e.get("similarity", 0)) * float(e.get("credibility", 0.7))

    avg = score / len(evidence)

    if avg >= 0.75:
        return ("TRUE", avg)
    elif avg >= 0.55:
        return ("PARTIALLY_TRUE", avg)
    else:
        return ("FALSE", avg)


# ---------------------------------------------------------
# CORE — Evidence Brain (Upgraded)
# ---------------------------------------------------------
async def verify_with_evidence(text: str, evidence: list, claim_year=None):

    evidence = filter_relevant_evidence(text, evidence)

    year_matched = False
    if claim_year:
        for e in evidence:
            blob = e.get("title","") + " " + get_evidence_text(e)
            if str(claim_year) in blob:
                year_matched = True
                break

    prompt = build_prompt(text, evidence, claim_year)

    raw = await call_ollama(prompt)

    # Try twice before fallback
    for _ in range(2):
        try:
            data = extract_json(raw)

            conf = float(data.get("confidence", 0.5))
            conf = max(0.0, min(1.0, conf))  # clamp confidence

            return {
                "evidence_verdict": data["evidence_verdict"].upper(),
                "confidence": round(conf, 3),
                "explanation": data["explanation"],
                "evidence_grounded_summary": data["evidence_grounded_summary"]
            }

        except:
            raw = await call_ollama(prompt)

    # If no reliable structured response
    if not evidence or (claim_year and not year_matched):
        return {
            "evidence_verdict": "UNKNOWN",
            "confidence": 0.6,
            "explanation":
                "Available evidence does not provide sufficient reliable support or contradiction for the claim.",
            "evidence_grounded_summary":
                f"The claim '{text}' lacks strong, verifiable evidence"
                + (f" specifically for the year {claim_year}." if claim_year else ".")
                + " While some contextual information may exist, no conclusive documentation directly confirms or disproves the statement."
        }

    # Final fallback → heuristic scoring
    verdict, conf = auto_score(evidence)

    return {
        "evidence_verdict": verdict,
        "confidence": round(conf, 3),
        "explanation":
            "The verdict was determined using credibility-weighted aggregation of the available evidence.",
        "evidence_grounded_summary":
            f"After evaluating multiple sources weighted by relevance and credibility, "
            f"the overall evidence suggests that the claim is {verdict}. "
            f"This conclusion reflects the balance of supporting and contradicting information."
    }
