"""Text preprocessing for authorship detection."""

from __future__ import annotations

import html
import re


URL_RE = re.compile(r"https?://\S+|www\.\S+", flags=re.IGNORECASE)
EMAIL_RE = re.compile(r"\b[\w.+-]+@[\w.-]+\.[a-z]{2,}\b", flags=re.IGNORECASE)

LEAKAGE_PATTERNS = [
    re.compile(r"\bby\s+kevin\s+vincent\b", flags=re.IGNORECASE),
    re.compile(r"\bkevin\s+vincent\b", flags=re.IGNORECASE),
    re.compile(r"\bkevin(?:'s)?\b", flags=re.IGNORECASE),
]


def sanitize_text(text: str, strip_leakage: bool = True) -> str:
    """Remove direct author leakage while preserving most style signals."""
    text = html.unescape(str(text or ""))
    text = text.replace("\ufffd", "'")
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = URL_RE.sub(" ", text)
    text = EMAIL_RE.sub(" ", text)

    if strip_leakage:
        for pattern in LEAKAGE_PATTERNS:
            text = pattern.sub(" ", text)

    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()
