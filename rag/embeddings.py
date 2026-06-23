# rag/embeddings.py

import hashlib
from typing import List
import numpy as np
from chromadb.api.types import EmbeddingFunction, Documents, Embeddings

class LocalEmbeddingFunction(EmbeddingFunction):
    """
    A lightweight, zero-dependency, local embedding function using deterministic hashing 
    and word-frequency vectorization (similar to a Bag-of-Words feature hashing projection)
    mapped to a fixed dimension.
    
    This ensures that semantic-like retrieval works robustly locally, has zero network dependencies,
    and requires no heavy downloads.
    """
    
    def __init__(self, dimension: int = 128):
        self.dimension = dimension

    def _embed_text(self, text: str) -> List[float]:
        # Tokenize simply
        words = text.lower().replace(".", " ").replace(",", " ").replace("-", " ").split()
        if not words:
            return [0.0] * self.dimension

        vector = np.zeros(self.dimension, dtype=float)
        for word in words:
            # Deterministic hash index
            h_idx = int(hashlib.sha256(word.encode('utf-8')).hexdigest(), 16) % self.dimension
            # Project with variable weights: +1 or -1 based on sign hashing to avoid collisions
            h_sign = int(hashlib.sha256((word + "_sign").encode('utf-8')).hexdigest(), 16) % 2
            weight = 1.0 if h_sign == 1 else -1.0
            vector[h_idx] += weight

        # Normalize to unit length
        norm = np.linalg.norm(vector)
        if norm > 0:
            vector = vector / norm
        return vector.tolist()

    def __call__(self, input: Documents) -> Embeddings:
        """
        Processes a list of documents and returns their embeddings.
        """
        return [self._embed_text(doc) for doc in input]
