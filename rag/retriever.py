# rag/retriever.py

from typing import Any, Dict, List
from rag.vector_store import VectorStore

class Retriever:
    """
    Retriever abstracts semantic search queries to the VectorStore
    and formats the outputs for downstream consumption by STEM agents.
    """

    def __init__(self, collection_name: str = "stem_standards"):
        self.vector_store = VectorStore(collection_name=collection_name)

    def retrieve(self, query_text: str, top_k: int = 3) -> List[Dict[str, Any]]:
        """
        Retrieves top-k documents relevant to query_text.

        Returns:
            List[Dict[str, Any]]: List of dicts, each with keys: 'id', 'document', 'metadata', 'distance'.
        """
        # Return empty list if vector store is not populated
        if self.vector_store.count() == 0:
            return []

        # Execute query
        raw_results = self.vector_store.query(query_text, n_results=top_k)

        # Parse ChromaDB result lists
        formatted_results = []
        ids = raw_results.get("ids", [[]])[0]
        documents = raw_results.get("documents", [[]])[0]
        metadatas = raw_results.get("metadatas", [[]])[0]
        distances = raw_results.get("distances", [[]])[0]

        for i in range(len(ids)):
            formatted_results.append({
                "id": ids[i],
                "document": documents[i],
                "metadata": metadatas[i] if metadatas else {},
                "distance": distances[i] if i < len(distances) else 0.0
            })

        return formatted_results
