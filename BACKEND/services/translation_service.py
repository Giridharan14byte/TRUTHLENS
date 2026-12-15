from langdetect import detect
from deep_translator import GoogleTranslator


def detect_language(text: str) -> str:
    """
    Detect the language of input text.
    Returns ISO language code (ex: 'en', 'ta', 'hi')
    """
    try:
        return detect(text)
    except Exception:
        return "unknown"


def translate_to_english(text: str, source_lang: str):
    """
    Translate text into English if needed
    """
    if not text or source_lang in ["en", "unknown"]:
        return text

    try:
        translator = GoogleTranslator(source=source_lang, target="en")
        return translator.translate(text)
    except Exception:
        # fallback → return original text
        return text
