"""Text helpers for style profiling and rewrite prompting."""

from __future__ import annotations

import re
from statistics import mean, median


WORD_RE = re.compile(r"\b[\w'-]+\b", flags=re.UNICODE)
SENTENCE_RE = re.compile(r"(?<=[.!?])\s+")


def words(text: str) -> list[str]:
    return WORD_RE.findall(text or "")


def split_paragraphs(text: str) -> list[str]:
    paragraphs = re.split(r"\n\s*\n+", text.strip())
    if len(paragraphs) == 1:
        paragraphs = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9])", text.strip())
    return [p.strip() for p in paragraphs if p.strip()]


def split_sentences(text: str) -> list[str]:
    pieces = SENTENCE_RE.split((text or "").strip())
    return [piece.strip() for piece in pieces if piece.strip()]


def compact_space(text: str) -> str:
    return re.sub(r"\s+", " ", text or "").strip()


def percentile(values: list[float], pct: float) -> float:
    if not values:
        return 0.0
    ordered = sorted(values)
    idx = min(len(ordered) - 1, max(0, round((pct / 100) * (len(ordered) - 1))))
    return float(ordered[idx])


def summary_stats(values: list[float]) -> dict[str, float]:
    if not values:
        return {"mean": 0.0, "median": 0.0, "p25": 0.0, "p75": 0.0}
    return {
        "mean": round(float(mean(values)), 2),
        "median": round(float(median(values)), 2),
        "p25": round(percentile(values, 25), 2),
        "p75": round(percentile(values, 75), 2),
    }
