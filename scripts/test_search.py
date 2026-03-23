from app.rag.embeddings import EmbeddingModel
from app.rag.vectorstore import VectorStore


def main():
    model = EmbeddingModel()

    store = VectorStore(dimension=384)
    store.load("data/processed/faiss_index")

    query = "za sta su napomne vezane?"

    query_vector = model.embed_query(query)

    results = store.search(query_vector, k=3)

    print("\n=== RESULTS ===")
    for r in results:
        print("\n---")
        print(r["text"][:300])


if __name__ == "__main__":
    main()