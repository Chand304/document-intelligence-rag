import numpy as np


stored_embeddings = []


def save_embeddings(embedded_chunks):
    global stored_embeddings

    stored_embeddings = embedded_chunks

    return stored_embeddings


def load_embeddings():
    return stored_embeddings


def cosine_similarity(vector_a, vector_b):
    dot_product = np.dot(vector_a, vector_b)

    magnitude_a = np.linalg.norm(vector_a)
    magnitude_b = np.linalg.norm(vector_b)

    if magnitude_a == 0 or magnitude_b == 0:
        return 0.0

    similarity = dot_product / (magnitude_a * magnitude_b)

    return similarity


def search_similar_chunks(
    query_embedding,
    top_k=3,
    min_similarity=0.20
):

    if not stored_embeddings:
        return []

    results = []

    for chunk in stored_embeddings:

        similarity = cosine_similarity(
            query_embedding,
            chunk["embedding"]
        )

        if similarity >= min_similarity:

            results.append({
                "chunk_id": chunk["chunk_id"],
                "chunk_index": chunk["chunk_index"],
                "page_number": chunk["page_number"],
                "source": chunk["source"],
                "text": chunk["text"],
                "similarity": similarity
            })

    results.sort(
        key=lambda item: item["similarity"],
        reverse=True
    )

    return results[:top_k]