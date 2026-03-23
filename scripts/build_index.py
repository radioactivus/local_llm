import json

from app.rag.embeddings import EmbeddingModel
from app.rag.vectorstore import VectorStore


def main():
    # load chunks
    with open("data/processed/chunks/chunks.json", "r", encoding="utf-8") as f:
        chunks = json.load(f)

    texts = [chunk["text"] for chunk in chunks]

    print("Embedding chunks...")
    model = EmbeddingModel()
    vectors = model.embed_texts(texts)

    print("Building FAISS index...")
    store = VectorStore(dimension=len(vectors[0]))

    store.add(vectors, chunks)

    store.save("data/processed/faiss_index")

    print("Done. Index saved.")

    print(f"Loaded {len(chunks)} chunks")


if __name__ == "__main__":
    main()