"""
FAISS-based vector store wrapper for telecom document retrieval.
"""
import os
import json
import numpy as np


class TelecomVectorStore:
    """Wraps FAISS index with chunk storage and search."""

    def __init__(self, index=None, chunks=None, metadata=None):
        self.index = index
        self.chunks = chunks or []
        self.metadata = metadata or []
        self._embedder = None

    def _get_embedder(self):
        if self._embedder is None:
            from src.ingestion.embedder import EmbeddingPipeline
            self._embedder = EmbeddingPipeline()
        return self._embedder

    def search(self, query, k=10):
        """Dense search using FAISS."""
        if self.index is None:
            return []
        embedder = self._get_embedder()
        q_emb = embedder.encode([query], show_progress=False)
        distances, indices = self.index.search(q_emb, k)
        results = []
        for i, idx in enumerate(indices[0]):
            if idx != -1 and idx < len(self.chunks):
                results.append({
                    "text": self.chunks[idx],
                    "metadata": self.metadata[idx] if idx < len(self.metadata) else {},
                    "score": float(distances[0][i]),
                    "source": "dense"
                })
        return results

    @classmethod
    def from_disk(cls, index_dir="indices"):
        """Load vector store from saved files."""
        import faiss
        idx_path = os.path.join(index_dir, "telecom.faiss")
        chunks_path = os.path.join(index_dir, "chunks.json")

        if not os.path.exists(idx_path):
            return cls()

        index = faiss.read_index(idx_path)
        with open(chunks_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return cls(
            index=index,
            chunks=data["chunks"],
            metadata=data["metadata"]
        )
