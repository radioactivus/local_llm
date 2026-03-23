import faiss
import numpy as np
import json
from pathlib import Path
from typing import Any


class VectorStore:
    def __init__(self, dimension: int):
        self.index = faiss.IndexFlatL2(dimension)
        self.metadata: list[dict[str, Any]] = []

    def add(self, vectors: np.ndarray, metadata_list: list[dict[str, Any]]) -> None:
        self.index.add(np.array(vectors).astype("float32"))
        self.metadata.extend(metadata_list)

    def search(self, query_vector: np.ndarray, k: int = 5) -> list[dict[str, Any]]:
        distances, indices = self.index.search(
            np.array([query_vector]).astype("float32"), k
        )

        results: list[dict[str, Any]] = []
        for idx in indices[0]:
            if idx == -1:
                continue
            if 0 <= idx < len(self.metadata):
                results.append(self.metadata[idx])

        return results

    def save(self, path: str) -> None:
        path = Path(path)
        path.mkdir(parents=True, exist_ok=True)

        faiss.write_index(self.index, str(path / "index.faiss"))

        with open(path / "metadata.json", "w", encoding="utf-8") as f:
            json.dump(self.metadata, f, ensure_ascii=False, indent=2)

    def load(self, path: str) -> None:
        path = Path(path)

        self.index = faiss.read_index(str(path / "index.faiss"))

        with open(path / "metadata.json", "r", encoding="utf-8") as f:
            self.metadata = json.load(f)
