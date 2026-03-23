from __future__ import annotations

import requests
from requests import RequestException

from app.rag.embeddings import EmbeddingModel
from app.rag.retriever import Retriever
from app.rag.vectorstore import VectorStore


OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "phi3:mini"


class RAGChain:
    def __init__(self):
        self.embedding_model = EmbeddingModel()

        self.store = VectorStore(dimension=384)
        self.store.load("data/processed/faiss_index")
        self.retriever = Retriever(self.store, self.embedding_model)

    def ask(self, question: str, k: int = 3) -> str:
        # 1. embed query
        # 2. retrieve context
        results = self.retriever.retrieve(question, k=k)

        context = "\n\n".join([r["text"] for r in results])

        # 3. build prompt
        prompt = f"""
You are a helpful assistant. Use the context below to answer the question.

Context:
{context}

Question:
{question}

Answer:
"""

        # 4. call Ollama
        try:
            response = requests.post(
                OLLAMA_URL,
                json={
                    "model": MODEL_NAME,
                    "prompt": prompt,
                    "stream": False,
                },
                timeout=60,
            )
            response.raise_for_status()
        except RequestException as exc:
            raise RuntimeError(f"Failed to call Ollama at {OLLAMA_URL}") from exc

        payload = response.json()
        answer = payload.get("response")
        if not isinstance(answer, str):
            raise RuntimeError("Ollama response is missing a 'response' string field")

        return answer
