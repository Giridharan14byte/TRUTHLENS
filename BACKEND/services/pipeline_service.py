import asyncio, time, uuid, re
from datetime import datetime

from services.language_service import detect_language, translate_to_english
from services.claim_verdict_service import predict_claim_verdict
from services.explainability_service import explain_claim_shap
from services.evidence_service import fetch_evidence
from services.deduplication_service import deduplicate_evidence
from services.llm_evidence_verification_service import verify_with_evidence
from services.verdict_fusion_service import fuse_verdicts
from services.summarization_service import generate_conclusion_summary
from fastapi import HTTPException
from services.async_utils import run_async
from services.database import news_collection, evidence_collection
from utils.hash import get_claim_hash


# --------------------------------------------
# Extract year
# --------------------------------------------
def extract_year(text):
    m = re.search(r"(19|20)\d{2}", text)
    return int(m.group()) if m else None


# --------------------------------------------
# MAIN PIPELINE
# --------------------------------------------
async def full_pipeline(text: str):

    start = time.time()
    claim_hash = get_claim_hash(text.strip().lower())

    # 1️⃣ Cache check
    cached = await run_async(news_collection.find_one, {
        "claim_hash": claim_hash,
        "status": "COMPLETED"
    })

    if cached:
        return {"source": "DATABASE", "response": cached["response"]}

    request_id = str(uuid.uuid4())

    await run_async(news_collection.insert_one, {
        "_id": request_id,
        "claim": text,
        "claim_hash": claim_hash,
        "timestamp": datetime.utcnow(),
        "status": "RECEIVED"
    })

    try:
        # 2️⃣ Language + translation
        detected_language = detect_language(text)
        translated_text = translate_to_english(text, detected_language)
        claim_year = extract_year(translated_text)

        await run_async(news_collection.update_one,
            {"_id": request_id},
            {"$set": {
                "detected_language": detected_language,
                "translated_text": translated_text
            }}
        )

        # 3️⃣ Search query
        evidence_query = translated_text
        if claim_year:
            evidence_query = f"{translated_text} {claim_year}"
        # ----------------------------------
# 4️⃣ Run EVERYTHING in parallel
# ----------------------------------

        ai_task = asyncio.to_thread(predict_claim_verdict, translated_text)

        shap_task = ( asyncio.create_task(explain_claim_shap(translated_text))
                      if len(translated_text) < 120
                      else asyncio.sleep(0, result=[])
                      )
        evidence_task = asyncio.create_task( fetch_evidence(evidence_query, claim_year))
        ai_verdict, explainability, evidence_raw = await asyncio.gather(ai_task,shap_task,evidence_task )
        explainability = await explain_claim_shap(translated_text)

    
    

        evidence = deduplicate_evidence(evidence_raw or [])

        # Store evidence
        await run_async(evidence_collection.insert_one, {
            "request_id": request_id,
            "claim": translated_text,
            "evidence": evidence,
            "timestamp": datetime.utcnow()
        })

        # ----------------------------------
        # 5️⃣ Evidence-first reasoning
        # ----------------------------------
        evidence_verdict = await verify_with_evidence(
            translated_text, evidence, claim_year
        )

        # ----------------------------------
        # 6️⃣ Fuse
        # ----------------------------------
        fusion = fuse_verdicts(
            ai_verdict["ai_verdict"],
            evidence_verdict["evidence_verdict"],
            evidence_verdict["explanation"]
        )

        final_verdict = fusion["final_verdict"]

        confidence = max(
            float(ai_verdict.get("confidence", 0)),
            float(evidence_verdict.get("confidence", 0))
        )
        confidence_pct = round(confidence * 100, 2)

        # ----------------------------------
        # 7️⃣ Summary
        # ----------------------------------
        summary = generate_conclusion_summary(
            text=translated_text,
            final_verdict=final_verdict,
            evidence_verdict=evidence_verdict,
            fusion_reason=fusion["reason"],
            claim_year=claim_year
        )

        # ----------------------------------
        # 8️⃣ Final response
        # ----------------------------------
        response = {
            "input_text": text,
            "detected_language": detected_language,
            "translated_text": translated_text,
            "ai_verdict": ai_verdict,
            "evidence_verdict": evidence_verdict,
            "final_verdict": final_verdict,
            "confidence_score": confidence_pct,
            "explainability": explainability,
            "summary": summary,
            "evidence": evidence,
            "runtime_sec": round(time.time() - start, 2)
        }

        await run_async(news_collection.update_one,
            {"_id": request_id},
            {"$set": {"response": response, "status": "COMPLETED"}}
        )

        return {"source": "LIVE", "response": response}

    except Exception as e:
        import traceback
        traceback.print_exc()  # 👈 PRINT FULL ERROR IN TERMINAL
        await run_async(news_collection.update_one,
                        {"_id": request_id},
                        {"$set": {
                            "status": "FAILED",
                            "error": repr(e)
                            }}
                        )
        raise HTTPException(status_code=500, detail=repr(e))
