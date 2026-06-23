# rag/vector_store.py

import os
from typing import Any, Dict, List
import chromadb
from rag.embeddings import LocalEmbeddingFunction

# Define DB persistence directory in the datasets folder
DB_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "datasets",
    "chroma_db"
)

class VectorStore:
    """
    Manages the connection, creation, persistence, and indexing inside
    the local ChromaDB vector store.
    """

    def __init__(self, collection_name: str = "stem_standards"):
        self.collection_name = collection_name
        self.embedding_function = LocalEmbeddingFunction()
        
        # Ensure database directory exists
        os.makedirs(DB_DIR, exist_ok=True)
        
        # Initialize persistent client
        self.client = chromadb.PersistentClient(path=DB_DIR)
        
        # Get or create the standard collection
        self.collection = self.client.get_or_create_collection(
            name=self.collection_name,
            embedding_function=self.embedding_function
        )

    def add_documents(self, documents: List[str], metadatas: List[Dict[str, Any]], ids: List[str]):
        """
        Inserts STEM content standards or document chunks with metadata and IDs.
        """
        self.collection.add(
            documents=documents,
            metadatas=metadatas,
            ids=ids
        )

    def query(self, query_text: str, n_results: int = 3) -> Dict[str, Any]:
        """
        Performs semantic vector lookup for similar curriculum/STEM entries.
        """
        return self.collection.query(
            query_texts=[query_text],
            n_results=n_results
        )

    def count(self) -> int:
        """
        Returns total number of items stored in the collection.
        """
        return self.collection.count()

    def clear_collection(self):
        """
        Resets and recreates the current collection.
        """
        try:
            self.client.delete_collection(name=self.collection_name)
        except Exception:
            pass
        self.collection = self.client.get_or_create_collection(
            name=self.collection_name,
            embedding_function=self.embedding_function
        )
