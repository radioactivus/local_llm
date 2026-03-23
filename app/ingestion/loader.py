from pathlib import Path
from typing import Any, Callable
import logging

from app.ingestion.pdf_loader import load_pdf
from app.ingestion.html_loader import load_html
from app.ingestion.csv_loader import load_csv

logger = logging.getLogger(__name__)

SUPPORTED_EXTENSIONS = {
    ".pdf": load_pdf,
    ".html": load_html,
    ".htm": load_html,
    ".csv": load_csv,
}


def load_all_documents(base_path: str | Path) -> list[dict[str, Any]]:
    base_path = Path(base_path).expanduser()

    if not base_path.exists():
        raise FileNotFoundError(f"Data path not found: {base_path}")

    documents: list[dict[str, Any]] = []

    for file_path in base_path.rglob("*"):
        if not file_path.is_file():
            continue

        loader: Callable[..., Any] | None = SUPPORTED_EXTENSIONS.get(file_path.suffix.lower())

        if loader is None:
            continue

        logger.info("Loading: %s", file_path)

        try:
            loaded = loader(file_path)

            if isinstance(loaded, list):
                documents.extend(loaded)
            else:
                documents.append(loaded)

        except Exception:
            logger.exception("Failed to load %s", file_path)

    return documents
