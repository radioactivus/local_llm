# Local LLM RAG App

A lightweight Retrieval-Augmented Generation (RAG) app that:
- Ingests local documents (`.pdf`, `.html/.htm`, `.csv`)
- Cleans and chunks text
- Builds embeddings and a FAISS index
- Retrieves relevant chunks and asks a local LLM via Ollama

This project is intentionally simple and script-driven so you can iterate quickly.

## Features

- Multi-format ingestion pipeline
- Text normalization and chunking
- SentenceTransformer embeddings
- FAISS vector search
- Local generation through Ollama (`phi3:mini` by default)

## Project Structure

```text
app/
  ingestion/
    cleaner.py
    chunker.py
    csv_loader.py
    html_loader.py
    loader.py
    pdf_loader.py
  rag/
    embeddings.py
    vectorstore.py
    retriever.py
    chain.py
scripts/
  ingest.py
  build_index.py
  test_rag.py
  test_search.py
  test_embeddings.py
  test_pdf_loader.py
  test_quality.py
data/
  raw/
  processed/
```

## Requirements

- Python 3.10+
- Ollama running locally (`http://localhost:11434`)
- Recommended model: `phi3:mini`

Install Python packages:

```bash
pip install pypdf beautifulsoup4 lxml langchain-text-splitters sentence-transformers faiss-cpu numpy requests
```

If `faiss-cpu` has platform issues, install FAISS using a platform-specific method.

## Quick Start

1. Put source files in `data/raw/` (subfolders are fine, e.g. `pdf/`, `html/`, `csv/`).
2. Run ingestion and chunking:

```bash
python scripts/ingest.py
```

3. Build embeddings + FAISS index:

```bash
python scripts/build_index.py
```

4. Ask a question using RAG:

```bash
python scripts/test_rag.py
```

## Data Flow

1. `scripts/ingest.py`
   - Loads supported files from `data/raw`
   - Cleans and chunks documents
   - Writes parsed docs to `data/processed/parsed_docs/`
   - Writes chunks to `data/processed/chunks/chunks.json`
2. `scripts/build_index.py`
   - Reads `chunks.json`
   - Generates embeddings
   - Saves FAISS index + metadata to `data/processed/faiss_index/`
3. `scripts/test_rag.py`
   - Loads index
   - Retrieves top-k relevant chunks
   - Sends context + question to Ollama

## Supported Inputs

- PDF: `.pdf`
- HTML: `.html`, `.htm`
- CSV: `.csv` (each row becomes a separate document entry)

## Configuration Notes

- Ollama endpoint and model are in `app/rag/chain.py`:
  - `OLLAMA_URL = "http://localhost:11434/api/generate"`
  - `MODEL_NAME = "phi3:mini"`
- To use another model, update `MODEL_NAME`.

## Useful Scripts

- `python scripts/test_pdf_loader.py` -> quick PDF loader check
- `python scripts/test_embeddings.py` -> embedding shape sanity check
- `python scripts/test_search.py` -> vector search sanity check
- `python scripts/test_quality.py` -> small regression tests for ingestion + chain behavior

## Troubleshooting

- `No installed Python found`:
  - Install Python 3.10+ and ensure `python` is on PATH.
- Ollama connection errors:
  - Start Ollama and confirm the API is reachable at `http://localhost:11434`.
- Model not found:
  - Pull model first, e.g. `ollama pull phi3:mini`.
- Empty retrieval results:
  - Re-run `ingest.py` and `build_index.py`, then retry query.

## Current Limitations

- No dependency lockfile yet (`requirements.txt`/`pyproject.toml`)
- Minimal automated test coverage
- Script-based workflow (not packaged as CLI)

## Next Cleanup Ideas (No New Features)

- Add `requirements.txt` and pinned versions
- Add structured logging config for scripts
- Expand tests for loaders and edge cases
- Add type checking/linting (`mypy`, `ruff`)

