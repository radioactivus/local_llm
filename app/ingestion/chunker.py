from __future__ import annotations

import logging
from typing import Any

from langchain_text_splitters import RecursiveCharacterTextSplitter

logger = logging.getLogger(__name__)

def chunk_documents(
    documents: list[dict[str, Any]],
    chunk_size: int = 800,
    chunk_overlap: int = 120,
) -> list[dict[str, Any]]:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )

    chunks: list[dict[str, Any]] = []

    for doc_index, doc in enumerate(documents):
        if not isinstance(doc, dict):
            logger.warning("Skipping non-dict document at index %s: %s", doc_index, type(doc))
            continue

        text = doc.get("text", "")
        if not text:
            logger.warning("Skipping empty document at index %s", doc_index)
            continue

        source = doc.get("source")
        title = doc.get("title")
        doc_type = doc.get("type")
        if not source or not title or not doc_type:
            logger.warning("Skipping malformed document at index %s", doc_index)
            continue

        text_chunks = splitter.split_text(text)

        for chunk_index, chunk_text in enumerate(text_chunks):
            chunks.append(
                {
                    "chunk_id": f"doc_{doc_index}_chunk_{chunk_index}",
                    "text": chunk_text,
                    "source": source,
                    "title": title,
                    "type": doc_type,
                    "metadata": {
                        **doc.get("metadata", {}),
                        "chunk_index": chunk_index,
                    },
                }
            )

    return chunks
