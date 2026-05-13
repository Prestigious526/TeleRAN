"""
Embedding pipeline using sentence-transformers + FAISS index building.
"""
import os
import json
import numpy as np

EMBED_MODEL = "all-MiniLM-L6-v2"
EMBED_DIM = 384


class EmbeddingPipeline:
    """Builds and manages FAISS indices from document chunks."""

    def __init__(self, model_name=EMBED_MODEL, index_dir="indices"):
        self.model_name = model_name
        self.index_dir = index_dir
        self.model = None
        self._chunks = []
        self._metadata = []
        os.makedirs(index_dir, exist_ok=True)

    def _load_model(self):
        if self.model is None:
            from sentence_transformers import SentenceTransformer
            self.model = SentenceTransformer(self.model_name)
        return self.model

    def encode(self, texts, batch_size=64, show_progress=True):
        """Encode texts to normalized embeddings."""
        model = self._load_model()
        embeddings = model.encode(
            texts,
            batch_size=batch_size,
            show_progress_bar=show_progress,
            normalize_embeddings=True,
            convert_to_numpy=True
        )
        return embeddings.astype("float32")

    def build_index(self, chunks):
        """Build FAISS index from list of chunk dicts with 'text' and 'metadata'."""
        import faiss

        texts = [c["text"] for c in chunks]
        self._chunks = texts
        self._metadata = [c.get("metadata", {}) for c in chunks]

        print(f"Encoding {len(texts)} chunks with {self.model_name}...")
        embeddings = self.encode(texts)

        # Inner product index (cosine sim since vectors are normalized)
        index = faiss.IndexFlatIP(embeddings.shape[1])
        index.add(embeddings)

        # Save
        faiss.write_index(index, os.path.join(self.index_dir, "telecom.faiss"))
        with open(os.path.join(self.index_dir, "chunks.json"), "w", encoding="utf-8") as f:
            json.dump({"chunks": self._chunks, "metadata": self._metadata}, f, ensure_ascii=False)

        print(f"Index built: {index.ntotal} vectors, dim={embeddings.shape[1]}")
        return index

    def load_index(self):
        """Load existing FAISS index and chunk data."""
        import faiss

        idx_path = os.path.join(self.index_dir, "telecom.faiss")
        chunks_path = os.path.join(self.index_dir, "chunks.json")

        if not os.path.exists(idx_path):
            return None

        index = faiss.read_index(idx_path)
        with open(chunks_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        self._chunks = data["chunks"]
        self._metadata = data["metadata"]
        print(f"Loaded index: {index.ntotal} vectors")
        return index

    def search(self, index, query, k=10):
        """Search the FAISS index."""
        q_emb = self.encode([query], show_progress=False)
        distances, indices = index.search(q_emb, k)
        results = []
        for i, idx in enumerate(indices[0]):
            if idx != -1 and idx < len(self._chunks):
                results.append({
                    "text": self._chunks[idx],
                    "metadata": self._metadata[idx],
                    "score": float(distances[0][i]),
                    "rank": i + 1
                })
        return results

    @property
    def chunks(self):
        return self._chunks

    @property
    def metadata(self):
        return self._metadata
