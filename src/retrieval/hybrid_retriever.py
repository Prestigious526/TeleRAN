"""
Hybrid retrieval combining dense (FAISS) + sparse (BM25) with RRF fusion.
"""


class HybridRetriever:
    """Fuses dense and sparse retrieval using Reciprocal Rank Fusion."""

    def __init__(self, vector_store, bm25_retriever):
        self.vector_store = vector_store
        self.bm25 = bm25_retriever

    def retrieve(self, query, k=20, alpha=0.6):
        """
        Hybrid retrieve with RRF fusion.
        alpha: weight for dense retrieval (1-alpha for BM25).
        """
        dense_results = self.vector_store.search(query, k=k)
        sparse_results = self.bm25.search(query, k=k)
        return self._rrf_fusion(dense_results, sparse_results, alpha, k)

    def _rrf_fusion(self, dense, sparse, alpha, rrf_k=60):
        """Reciprocal Rank Fusion combining two ranked lists."""
        # Build rank maps
        dense_texts = [r["text"] for r in dense]
        sparse_texts = [r["text"] for r in sparse]
        all_texts = list(dict.fromkeys(dense_texts + sparse_texts))  # unique, ordered

        # Map text -> result for metadata
        result_map = {}
        for r in dense + sparse:
            if r["text"] not in result_map:
                result_map[r["text"]] = r

        fused = []
        for text in all_texts:
            dr = dense_texts.index(text) + 1 if text in dense_texts else rrf_k
            sr = sparse_texts.index(text) + 1 if text in sparse_texts else rrf_k
            score = alpha * (1.0 / (rrf_k + dr)) + (1 - alpha) * (1.0 / (rrf_k + sr))
            entry = result_map[text].copy()
            entry["score"] = score
            entry["source"] = "hybrid"
            entry["dense_rank"] = dr if text in dense_texts else None
            entry["sparse_rank"] = sr if text in sparse_texts else None
            fused.append(entry)

        fused.sort(key=lambda x: x["score"], reverse=True)
        return fused
