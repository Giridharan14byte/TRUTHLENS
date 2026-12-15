import services.hf_silence

# MUST be first (prevents HF auto-download)

from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel
from fastapi.responses import JSONResponse

from services.pipeline_service import full_pipeline
from services.database import news_collection

from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
import traceback

from fastapi.middleware.cors import CORSMiddleware


# -------------------------
# Rate limiter
# -------------------------
limiter = Limiter(key_func=get_remote_address)

app = FastAPI(title="TruthLens Backend API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.state.limiter = limiter


@app.on_event("startup")
async def startup_event():
    print("TruthLens backend started (HF offline mode enabled)")


@app.exception_handler(RateLimitExceeded)
async def rate_limit_handler(request: Request, exc: RateLimitExceeded):
    return JSONResponse(
        status_code=429,
        content={"detail": "Too many requests. Please slow down."}
    )


# -------------------------
# Input schema
# -------------------------
class InputText(BaseModel):
    text: str
    user_id: str | None = None


# -------------------------
# ANALYZE ENDPOINT
# -------------------------
@app.post("/analyze")
@limiter.limit("10/minute")
async def analyze(request: Request, data: InputText):
    try:
        result = await full_pipeline(data.text)

        # claim_type is optional, pipeline currently does not compute it
        claim_type = result.get("claim_type", None)

        document = {
            "user_id": data.user_id,
            "input_text": data.text,

            "detected_language": result.get("detected_language"),
            "translated_text": result.get("translated_text"),

            "claim_type": claim_type,

            # Verdicts
            "ai_verdict": result.get("ai_verdict"),
            "evidence_verdict": result.get("evidence_verdict"),
            "final_verdict": result.get("final_verdict"),

            "confidence_score": result.get("confidence_score"),

            # SHAP token-level explainability
            "explainability": result.get("explainability"),

            # Evidence & summary
            "evidence_count": len(result.get("evidence", [])),
            "evidence": result.get("evidence"),
            "summary": result.get("summary"),
        }

        # Save to MongoDB
        news_collection.insert_one(document)

        return result

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# -------------------------
# HISTORY ENDPOINTS
# -------------------------
@app.get("/history")
async def get_history():
    docs = list(news_collection.find().sort("_id", -1))
    for d in docs:
        d["_id"] = str(d["_id"])
    return docs


@app.get("/history/{user_id}")
async def get_user_history(user_id: str):
    docs = list(news_collection.find({"user_id": user_id}).sort("_id", -1))
    for d in docs:
        d["_id"] = str(d["_id"])
    return docs


# -------------------------
# HEALTH CHECK
# -------------------------
@app.get("/health")
def health():
    return {"status": "ok"}
