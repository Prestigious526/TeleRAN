"""
Cross-encoder re-ranker for improving retrieval precision.
"""


class TelecomReranker:
    """Re-ranks retrieved documents using a cross-encoder model."""

    def __init__(self, model_name="cross-encoder/ms-marco-MiniLM-L-6-v2"):
        self.model_name = model_name
        self.model = None

    def _load_model(self):
        if self.model is None:
            from sentence_transformers import CrossEncoder
            self.model = CrossEncoder(self.model_name)
        return self.model

    def rerank(self, query, candidates, top_k=5):
        """
        Re-rank candidates using cross-encoder.
        candidates: list of dicts with 'text' key.
        Returns top_k re-ranked results.
        """
        if not candidates:
            return []

        model = self._load_model()
        pairs = [(query, c["text"]) for c in candidates]
        scores = model.predict(pairs)

        for i, c in enumerate(candidates):
            c["rerank_score"] = float(scores[i])

        ranked = sorted(candidates, key=lambda x: x["rerank_score"], reverse=True)
        return ranked[:top_k]
