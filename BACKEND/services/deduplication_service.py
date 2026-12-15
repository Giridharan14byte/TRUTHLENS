from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")


def deduplicate_evidence(evidence, threshold=0.92):
    if not evidence:
        return []

    texts = [e.get("text", "") for e in evidence]
    embeddings = model.encode(texts, convert_to_tensor=True)

    keep = []
    used = set()

    for i in range(len(texts)):
        if i in used:
            continue

        cluster = [i]
        for j in range(i + 1, len(texts)):
            sim = util.cos_sim(embeddings[i], embeddings[j]).item()
            if sim >= threshold:
                used.add(j)
                cluster.append(j)

        best = max(cluster, key=lambda idx: evidence[idx].get("similarity", 0))
        keep.append(evidence[best])

    return keep
