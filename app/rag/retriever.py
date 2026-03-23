from __future__ import annotations

from typing import Any

from app.rag.embeddings import EmbeddingModel
from app.rag.vectorstore import VectorStore


class Retriever:
    def __init__(self, store: VectorStore, embedding_model: EmbeddingModel):
        self.store = store
        self.embedding_model = embedding_model

    def retrieve(self, query: str, k: int = 3) -> list[dict[str, Any]]:
        query_vector = self.embedding_model.embed_query(query)
        return self.store.search(query_vector, k=k)
