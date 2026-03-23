import json
from pathlib import Path

from app.ingestion.loader import load_all_documents
from app.ingestion.chunker import chunk_documents


def main():
    docs = load_all_documents("data/raw")
    chunks = chunk_documents(docs)

    parsed_dir = Path("data/processed/parsed_docs")
    chunks_dir = Path("data/processed/chunks")

    parsed_dir.mkdir(parents=True, exist_ok=True)
    chunks_dir.mkdir(parents=True, exist_ok=True)

    print("\n=== DOCUMENT SUMMARY ===")
    print(f"Loaded documents: {len(docs)}")

    for i, doc in enumerate(docs, start=1):
        print(f"\n--- {doc['title']} ---")
        print(f"Type: {doc['type']}")
        print(f"Text length: {len(doc['text'])}")

        out_file = parsed_dir / f"doc_{i}.json"
        with open(out_file, "w", encoding="utf-8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=2)

    print("\n=== CHUNK SUMMARY ===")
    print(f"Total chunks: {len(chunks)}")

    with open(chunks_dir / "chunks.json", "w", encoding="utf-8") as f:
        json.dump(chunks, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()