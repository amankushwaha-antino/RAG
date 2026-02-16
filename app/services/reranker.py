from sentence_transformers import CrossEncoder

# Load once (important for performance)
cross_encoder = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")

def rerank(query: str, docs_with_scores, top_k: int = 4):
    """
    docs_with_scores: List of (Document, faiss_score)
    """

    pairs = [(query, doc.page_content) for doc, _ in docs_with_scores]

    ce_scores = cross_encoder.predict(pairs)

    reranked = list(
        zip(
            [doc for doc, _ in docs_with_scores],
            docs_with_scores,
            ce_scores
        )
    )

    # Sort by cross-encoder score (higher is better)
    reranked = sorted(reranked, key=lambda x: x[2], reverse=True)

    return reranked[:top_k]
