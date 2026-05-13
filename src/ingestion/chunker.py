"""
Telecom-aware document chunker that respects 3GPP document structure.
Keeps tables, parameter definitions, and spec sections intact.
"""


class TelecomAwareChunker:
    """Chunks telecom documents while preserving structural integrity."""

    def __init__(self, chunk_size=512, chunk_overlap=64):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.table_markers = ["|", "\t", "+-"]
        self.param_keywords = [
            "IE:", "Parameter:", "Value range:", "Default:",
            "Mandatory", "Optional", "Conditional",
            "Field:", "Type:", "Description:"
        ]

    def chunk_documents(self, documents):
        """Chunk a list of document dicts with text and metadata."""
        all_chunks = []
        for doc in documents:
            text = doc.get("text", "")
            metadata = doc.get("metadata", {})
            chunks = self._chunk_text(text)
            for i, chunk_text in enumerate(chunks):
                all_chunks.append({
                    "text": chunk_text.strip(),
                    "metadata": {
                        **metadata,
                        "chunk_id": i,
                        "chunk_total": len(chunks),
                    }
                })
        return [c for c in all_chunks if len(c["text"]) > 20]

    def _chunk_text(self, text):
        """Split text into chunks respecting telecom structures."""
        if self._is_table(text):
            return [text] if len(text) <= self.chunk_size * 2 else self._split_table(text)
        if self._is_param_definition(text):
            return [text] if len(text) <= self.chunk_size * 2 else self._recursive_split(text)
        return self._recursive_split(text)

    def _is_table(self, text):
        pipe_count = text.count("|")
        tab_count = text.count("\t")
        return pipe_count > 4 or tab_count > 3

    def _is_param_definition(self, text):
        return any(kw in text for kw in self.param_keywords)

    def _split_table(self, text):
        """Split tables by rows, grouping into chunk-sized pieces."""
        rows = text.split("\n")
        header = []
        chunks = []
        current = []
        current_len = 0

        for i, row in enumerate(rows):
            if i < 2 and ("|" in row or "+" in row):
                header.append(row)
                continue
            current.append(row)
            current_len += len(row)
            if current_len >= self.chunk_size:
                chunk = "\n".join(header + current)
                chunks.append(chunk)
                current = []
                current_len = 0

        if current:
            chunks.append("\n".join(header + current))
        return chunks if chunks else [text]

    def _recursive_split(self, text):
        """Recursively split text at natural boundaries."""
        if len(text) <= self.chunk_size:
            return [text]

        separators = ["\n\n", "\n", ". ", "; ", ", ", " "]
        for sep in separators:
            parts = text.split(sep)
            if len(parts) > 1:
                chunks = []
                current = ""
                for part in parts:
                    candidate = current + sep + part if current else part
                    if len(candidate) > self.chunk_size and current:
                        chunks.append(current)
                        current = part
                    else:
                        current = candidate
                if current:
                    chunks.append(current)
                if len(chunks) > 1:
                    # Apply overlap
                    return self._apply_overlap(chunks)
        # Fallback: hard split
        return [text[i:i + self.chunk_size] for i in range(0, len(text), self.chunk_size - self.chunk_overlap)]

    def _apply_overlap(self, chunks):
        """Add overlap between consecutive chunks."""
        if self.chunk_overlap == 0 or len(chunks) <= 1:
            return chunks
        result = [chunks[0]]
        for i in range(1, len(chunks)):
            prev_tail = chunks[i - 1][-self.chunk_overlap:]
            result.append(prev_tail + " " + chunks[i])
        return result
