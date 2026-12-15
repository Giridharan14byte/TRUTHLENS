import hashlib

def make_cache_key(text: str) -> str:
    return "truthlens:" + hashlib.sha256(text.encode("utf-8")).hexdigest()
