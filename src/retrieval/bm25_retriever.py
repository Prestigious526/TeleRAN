"""
BM25-based sparse retrieval for exact telecom term matching.
"""
import numpy as np
from rank_bm25 import BM25Okapi


class BM25Retriever:
    """BM25 sparse retrieval optimized for telecom terminology."""

    # Common telecom terms to keep intact during tokenization
    PRESERVE_TERMS = {
        "3gpp", "5g", "nr", "lte", "o-ran", "oran",
        "pdcp", "rlc", "mac", "rrc", "pdsch", "pusch",
        "harq", "rach", "prach", "sinr", "rsrp", "rsrq",
        "cqi", "mcs", "prb", "bler", "mimo", "ofdm",
        "gnb", "enb", "o-du", "o-cu", "o-ru", "ric",
        "ts38", "ts36", "qos", "drb", "srb", "bwp"
    }

    def __init__(self, corpus, metadata=None):
        self.corpus = corpus
        self.metadata = metadata or [{}] * len(corpus)
        tokenized = [self._tokenize(doc) for doc in corpus]
        self.bm25 = BM25Okapi(tokenized)

    def _tokenize(self, text):
        """Tokenize preserving telecom abbreviations."""
        text = text.lower()
        # Replace hyphens in known terms
        for term in self.PRESERVE_TERMS:
            text = text.replace(term.replace("-", " "), term)
        tokens = text.split()
        # Remove very short tokens except known abbreviations
        return [t for t in tokens if len(t) > 1 or t in self.PRESERVE_TERMS]

    def search(self, query, k=10):
        """BM25 search returning ranked results."""
        tokenized_q = self._tokenize(query)
        scores = self.bm25.get_scores(tokenized_q)
        top_idx = np.argsort(scores)[::-1][:k]
        results = []
        for idx in top_idx:
            if scores[idx] > 0:
                results.append({
                    "text": self.corpus[idx],
                    "metadata": self.metadata[idx] if idx < len(self.metadata) else {},
                    "score": float(scores[idx]),
                    "source": "bm25"
                })
        return results
