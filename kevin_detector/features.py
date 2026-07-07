"""Custom stylometric features for the classifier."""

from __future__ import annotations

import re
from collections import Counter

import numpy as np
from sklearn.base import BaseEstimator, TransformerMixin


WORD_RE = re.compile(r"\b[\w'-]+\b", flags=re.UNICODE)
SENTENCE_RE = re.compile(r"[.!?]+")


class StyleFeatureExtractor(BaseEstimator, TransformerMixin):
    """Extract compact numeric features that are useful for writing style."""

    def fit(self, X, y=None):
        return self

    def transform(self, X):
        return np.asarray([self._features(text) for text in X], dtype=np.float64)

    @staticmethod
    def _safe_ratio(numerator: float, denominator: float) -> float:
        return numerator / denominator if denominator else 0.0

    def _features(self, text: str) -> list[float]:
        text = str(text or "")
        chars = len(text)
        words = WORD_RE.findall(text)
        word_count = len(words)
        sentences = [s for s in SENTENCE_RE.split(text) if s.strip()]
        sentence_count = len(sentences)
        paragraphs = [p for p in text.split("\n\n") if p.strip()]
        paragraph_count = len(paragraphs)

        word_lengths = [len(w) for w in words]
        avg_word_len = float(np.mean(word_lengths)) if word_lengths else 0.0
        std_word_len = float(np.std(word_lengths)) if word_lengths else 0.0
        sentence_lengths = [len(WORD_RE.findall(s)) for s in sentences]
        avg_sentence_len = float(np.mean(sentence_lengths)) if sentence_lengths else 0.0
        std_sentence_len = float(np.std(sentence_lengths)) if sentence_lengths else 0.0

        lower_words = [w.lower() for w in words]
        unique_ratio = self._safe_ratio(len(set(lower_words)), word_count)
        counts = Counter(lower_words)
        hapax_ratio = self._safe_ratio(sum(1 for count in counts.values() if count == 1), word_count)

        uppercase = sum(1 for c in text if c.isupper())
        alphabetic = sum(1 for c in text if c.isalpha())
        digits = sum(1 for c in text if c.isdigit())

        punctuation_marks = {
            "comma": ",",
            "semicolon": ";",
            "colon": ":",
            "dash": "-",
            "paren": "()",
            "quote": "\"'“”‘’",
        }

        return [
            np.log1p(chars),
            np.log1p(word_count),
            np.log1p(sentence_count),
            np.log1p(paragraph_count),
            avg_word_len,
            std_word_len,
            avg_sentence_len,
            std_sentence_len,
            unique_ratio,
            hapax_ratio,
            self._safe_ratio(uppercase, alphabetic),
            self._safe_ratio(digits, chars),
            self._safe_ratio(text.count(punctuation_marks["comma"]), word_count),
            self._safe_ratio(text.count(punctuation_marks["semicolon"]), word_count),
            self._safe_ratio(text.count(punctuation_marks["colon"]), word_count),
            self._safe_ratio(text.count(punctuation_marks["dash"]), word_count),
            self._safe_ratio(sum(text.count(c) for c in punctuation_marks["paren"]), word_count),
            self._safe_ratio(sum(text.count(c) for c in punctuation_marks["quote"]), word_count),
        ]
