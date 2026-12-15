import re
from langdetect import detect, DetectorFactory
from langdetect.lang_detect_exception import LangDetectException

DetectorFactory.seed = 0

# -------------------------------
# Optional: fastText (primary)
# -------------------------------
try:
    from fasttext import load_model
    FASTTEXT_MODEL = load_model("lid.176.ftz")  # download once
except Exception:
    FASTTEXT_MODEL = None


# -------------------------------
# Unicode Script Detection
# -------------------------------
SCRIPT_PATTERNS = {
    "ta": r"[\u0B80-\u0BFF]",  # Tamil
    "hi": r"[\u0900-\u097F]",  # Hindi
    "te": r"[\u0C00-\u0C7F]",  # Telugu
    "ml": r"[\u0D00-\u0D7F]",  # Malayalam
    "kn": r"[\u0C80-\u0CFF]",  # Kannada
    "bn": r"[\u0980-\u09FF]",  # Bengali
    "ur": r"[\u0600-\u06FF]",  # Urdu / Arabic
}


def _detect_by_script(text: str):
    for lang, pattern in SCRIPT_PATTERNS.items():
        if re.search(pattern, text):
            return lang
    return None


# -------------------------------
# English Heuristic (CRITICAL FIX)
# -------------------------------
def _looks_like_english(text: str) -> bool:
    """
    Strong heuristic to catch short English claims
    """
    # ASCII only + common symbols
    if not re.fullmatch(r"[a-zA-Z0-9\s.,'\"?!():\-]+", text):
        return False

    english_keywords = {
        "is", "are", "was", "were", "causes", "cause",
        "fake", "true", "false", "news", "government",
        "health", "cancer", "covid", "vaccine"
    }

    words = set(w.lower() for w in text.split())
    return len(words & english_keywords) > 0


# -------------------------------
# MAIN DETECTION FUNCTION
# -------------------------------
def detect_language(text: str) -> str:
    if not text or not text.strip():
        return "en"

    text = text.strip()

    # 1️⃣ Script-based detection (highest confidence)
    script_lang = _detect_by_script(text)
    if script_lang:
        return script_lang

    # 2️⃣ Strong English heuristic (short-text fix)
    if len(text.split()) <= 6 and _looks_like_english(text):
        return "en"

    # 3️⃣ fastText detection
    if FASTTEXT_MODEL:
        try:
            pred = FASTTEXT_MODEL.predict(text.replace("\n", " "), k=1)
            lang = pred[0][0].replace("__label__", "")
            prob = pred[1][0]

            # Accept only confident predictions
            if prob >= 0.70:
                return lang
        except Exception:
            pass

    # 4️⃣ langdetect fallback (LAST option)
    try:
        lang = detect(text)

        # Force English for common false positives
        if lang in {"fr", "de", "nl", "da", "sv"} and _looks_like_english(text):
            return "en"

        return lang

    except LangDetectException:
        return "en"


# -------------------------------
# TRANSLATION
# -------------------------------
def translate_to_english(text: str, lang: str) -> str:
    if not text or lang == "en":
        return text

    try:
        from deep_translator import GoogleTranslator
        return GoogleTranslator(source=lang, target="en").translate(text)
    except Exception:
        return text
