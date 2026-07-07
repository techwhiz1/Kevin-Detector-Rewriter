"""CSV loading helpers."""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path

from kevin_detector.preprocessing import sanitize_text


REQUIRED_COLUMNS = {"text", "label"}


@dataclass(frozen=True)
class Dataset:
    texts: list[str]
    labels: list[int]
    article_ids: list[str]
    authors: list[str]


def load_dataset(path: str | Path, strip_leakage: bool = True) -> Dataset:
    rows = []
    with Path(path).open(newline="", encoding="utf-8", errors="replace") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            raise ValueError(f"{path} has no CSV header")

        missing = REQUIRED_COLUMNS.difference(reader.fieldnames)
        if missing:
            missing_cols = ", ".join(sorted(missing))
            raise ValueError(f"{path} is missing required column(s): {missing_cols}")

        for row in reader:
            text = sanitize_text(row.get("text", ""), strip_leakage=strip_leakage)
            if not text:
                continue

            try:
                label = int(row.get("label", ""))
            except ValueError as exc:
                raise ValueError(f"Invalid label {row.get('label')!r}") from exc

            if label not in {0, 1}:
                raise ValueError(f"Invalid label {label}; expected 0 or 1")

            rows.append(
                {
                    "text": text,
                    "label": label,
                    "article_id": row.get("article_id", ""),
                    "author": row.get("author", ""),
                }
            )

    if not rows:
        raise ValueError(f"{path} did not contain any usable rows")

    return Dataset(
        texts=[row["text"] for row in rows],
        labels=[row["label"] for row in rows],
        article_ids=[row["article_id"] for row in rows],
        authors=[row["author"] for row in rows],
    )
