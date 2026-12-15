from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")


def embed_text(text: str):
    return model.encode(text, convert_to_tensor=True)


def compute_similarity(query, evidence_items):
    if not evidence_items:
        return []

    query_emb = embed_text(query)
    scored = []

    for item in evidence_items:
        content = (item.get("title", "") + " " + item.get("text", "")).strip()
        if not content:
            continue

        emb = embed_text(content)
        score = util.cos_sim(query_emb, emb).item()

        scored.append({
            "title": item.get("title"),
            "text": item.get("text"),
            "source": item.get("source"),
            "url": item.get("url"),
            "similarity": round(score, 3)
        })

    scored.sort(key=lambda x: x["similarity"], reverse=True)
    return scored
