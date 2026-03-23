from pathlib import Path
from typing import Any, Union
import csv


class CSVLoadError(Exception):
    pass


def load_csv(csv_path: Union[str, Path]) -> list[dict[str, Any]]:
    csv_path = Path(csv_path)

    if not csv_path.exists():
        raise FileNotFoundError(f"CSV file not found: {csv_path}")

    if not csv_path.is_file():
        raise CSVLoadError(f"Path is not a file: {csv_path}")

    if csv_path.suffix.lower() != ".csv":
        raise CSVLoadError(f"Expected .csv file: {csv_path.name}")

    documents = []

    try:
        with open(csv_path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)

            for i, row in enumerate(reader):
                # Convert row into readable text
                text = ", ".join(f"{key}: {value}" for key, value in row.items())

                documents.append({
                    "source": str(csv_path),
                    "type": "csv",
                    "title": csv_path.name,
                    "text": text,
                    "metadata": {
                        "row_index": i
                    }
                })

    except Exception as exc:
        raise CSVLoadError(f"Failed to read CSV: {csv_path}") from exc

    return documents