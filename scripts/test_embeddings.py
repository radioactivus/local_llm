from app.rag.embeddings import EmbeddingModel


def main():
    model = EmbeddingModel()

    texts = [
        "The battery management system controls charging.",
        "ISO 21434 is about automotive cybersecurity.",
        "A cat sits on the sofa."
    ]

    vectors = model.embed_texts(texts)

    print("Number of vectors:", len(vectors))
    print("Vector shape:", vectors[0].shape)


if __name__ == "__main__":
    main()