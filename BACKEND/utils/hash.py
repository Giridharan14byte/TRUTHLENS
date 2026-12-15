import hashlib

def get_claim_hash(text: str):
    return hashlib.sha256(text.lower().strip().encode()).hexdigest()
