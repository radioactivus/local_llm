from pathlib import Path
from typing import Any, Union

from bs4 import BeautifulSoup
from app.ingestion.cleaner import clean_text


class HTMLLoadError(Exception):
    pass


def load_html(html_path: Union[str, Path]) -> dict[str, Any]:
    html_path = Path(html_path)

    if not html_path.exists():
        raise FileNotFoundError(f"HTML file not found: {html_path}")

    if not html_path.is_file():
        raise HTMLLoadError(f"Path is not a file: {html_path}")

    if html_path.suffix.lower() not in [".html", ".htm"]:
        raise HTMLLoadError(f"Expected .html or .htm file: {html_path.name}")

    try:
        with open(html_path, "r", encoding="utf-8") as f:
            content = f.read()
    except Exception as exc:
        raise HTMLLoadError(f"Failed to read HTML file: {html_path}") from exc

    soup = BeautifulSoup(content, "lxml")

    # Remove junk
    for tag in soup(["script", "style", "noscript"]):
        tag.extract()

    text = soup.get_text(separator="\n")

    cleaned_text = clean_text(text)

    page_title = soup.title.string.strip() if soup.title and soup.title.string else html_path.name

    return {
        "source": str(html_path),
        "type": "html",
        "title": page_title,
        "text": cleaned_text,
        "metadata": {
           "file_name": html_path.name
        }
    }
