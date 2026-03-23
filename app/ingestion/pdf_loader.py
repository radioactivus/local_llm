from __future__ import annotations

from pathlib import Path
from typing import Any, Union

from app.ingestion.cleaner import clean_text


class PDFLoadError(Exception):
    """Raised when a PDF cannot be loaded or parsed."""


def load_pdf(pdf_path: Union[str, Path]) -> dict[str, Any]:
    """
    Load a PDF file and extract its text and basic metadata.

    Returns a normalized document dict like:
    {
        "source": "data/raw/pdf/example.pdf",
        "type": "pdf",
        "title": "example.pdf",
        "text": "...full extracted text...",
        "metadata": {
            "page_count": 3,
            "pdf_metadata": {...}
        }
    }
    """
    try:
        from pypdf import PdfReader
    except ImportError as exc:
        raise ImportError(
            "pypdf is not installed. Run: pip install pypdf"
        ) from exc

    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF file not found: {pdf_path}")

    if not pdf_path.is_file():
        raise PDFLoadError(f"Path is not a file: {pdf_path}")

    if pdf_path.suffix.lower() != ".pdf":
        raise PDFLoadError(f"Expected a .pdf file, got: {pdf_path.name}")

    try:
        reader = PdfReader(str(pdf_path))
    except Exception as exc:
        raise PDFLoadError(f"Failed to open PDF: {pdf_path}") from exc

    pages_text: list[str] = []

    for page_index, page in enumerate(reader.pages):
        try:
            text = page.extract_text() or ""
        except Exception as exc:
            raise PDFLoadError(
                f"Failed to extract text from page {page_index + 1} in {pdf_path}"
            ) from exc

        cleaned_text = _normalize_page_text(text)
        if cleaned_text:
            pages_text.append(cleaned_text)

    full_text = clean_text("\n\n".join(pages_text).strip())

    return {
        "source": str(pdf_path),
        "type": "pdf",
        "title": pdf_path.name,
        "text": full_text,
        "metadata": {
            "page_count": len(reader.pages),
            "pdf_metadata": _serialize_pdf_metadata(reader.metadata),
        },
    }


def _normalize_page_text(text: str) -> str:
    """
    Basic cleanup for extracted PDF text.
    Keeps it simple for now; you can improve this later.
    """
    lines = [line.strip() for line in text.splitlines()]
    non_empty_lines = [line for line in lines if line]
    return "\n".join(non_empty_lines)


def _serialize_pdf_metadata(metadata: Any) -> dict[str, str]:
    """
    Convert pypdf metadata into a plain JSON-serializable dict.
    """
    if not metadata:
        return {}

    serialized: dict[str, str] = {}

    try:
        items = metadata.items()
    except AttributeError:
        return {}

    for key, value in items:
        serialized[str(key)] = "" if value is None else str(value)

    return serialized
