"""Train and use a Kevin style profile."""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from pathlib import Path

import joblib
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from kevin_detector.data import load_dataset
from kevin_detector.preprocessing import sanitize_text
from kevin_rewriter.text_utils import compact_space, split_paragraphs, split_sentences, summary_stats, words


@dataclass(frozen=True)
class RetrievedExample:
    article_id: str
    author: str
    similarity: float
    excerpt: str


def _sentence_start(sentence: str, max_words: int = 5) -> str:
    return " ".join(words(sentence)[:max_words]).lower()


def _top_phrases(texts: list[str], limit: int = 30) -> list[str]:
    vectorizer = CountVectorizer(
        lowercase=True,
        stop_words="english",
        ngram_range=(2, 4),
        min_df=2,
        max_features=5000,
    )
    matrix = vectorizer.fit_transform(texts)
    counts = matrix.sum(axis=0).A1
    names = vectorizer.get_feature_names_out()
    ranked = sorted(zip(names, counts), key=lambda item: item[1], reverse=True)
    return [phrase for phrase, _ in ranked[:limit]]


def train_style_profile(data_path: str | Path, label: int = 1) -> dict:
    dataset = load_dataset(data_path, strip_leakage=True)
    rows = [
        {
            "article_id": article_id,
            "author": author,
            "text": text,
        }
        for article_id, author, text, row_label in zip(
            dataset.article_ids,
            dataset.authors,
            dataset.texts,
            dataset.labels,
        )
        if row_label == label
    ]
    if not rows:
        raise ValueError(f"No rows found for label {label}")

    texts = [row["text"] for row in rows]
    paragraph_counts = []
    paragraph_word_counts = []
    sentence_word_counts = []
    quote_rates = []
    sentence_starts = Counter()

    for text in texts:
        paragraphs = split_paragraphs(text)
        sentences = split_sentences(text)
        paragraph_counts.append(len(paragraphs))
        paragraph_word_counts.extend(len(words(paragraph)) for paragraph in paragraphs)
        sentence_word_counts.extend(len(words(sentence)) for sentence in sentences)
        word_count = max(1, len(words(text)))
        quote_marks = sum(text.count(mark) for mark in ['"', "'", "“", "”", "‘", "’"])
        quote_rates.append(quote_marks / word_count)
        for sentence in sentences:
            start = _sentence_start(sentence)
            if len(start.split()) >= 3:
                sentence_starts[start] += 1

    retrieval_vectorizer = TfidfVectorizer(
        analyzer="word",
        ngram_range=(1, 2),
        min_df=2,
        max_features=60_000,
        stop_words="english",
        sublinear_tf=True,
    )
    retrieval_matrix = retrieval_vectorizer.fit_transform(texts)

    profile = {
        "source_data": str(Path(data_path).resolve()),
        "label": label,
        "article_count": len(texts),
        "style": {
            "paragraphs_per_article": summary_stats(paragraph_counts),
            "words_per_paragraph": summary_stats(paragraph_word_counts),
            "words_per_sentence": summary_stats(sentence_word_counts),
            "quote_marks_per_word": summary_stats(quote_rates),
            "common_phrases": _top_phrases(texts),
            "common_sentence_starts": [start for start, _ in sentence_starts.most_common(20)],
        },
        "rows": rows,
        "retrieval_vectorizer": retrieval_vectorizer,
        "retrieval_matrix": retrieval_matrix,
    }
    return profile


def save_profile(profile: dict, path: str | Path) -> None:
    output_path = Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(profile, output_path)


def load_profile(path: str | Path) -> dict:
    return joblib.load(path)


def retrieve_examples(profile: dict, article: str, limit: int = 3) -> list[RetrievedExample]:
    vectorizer = profile["retrieval_vectorizer"]
    matrix = profile["retrieval_matrix"]
    clean_article = sanitize_text(article, strip_leakage=True)
    query = vectorizer.transform([clean_article])
    similarities = cosine_similarity(query, matrix)[0]
    ranked_indexes = similarities.argsort()[::-1][:limit]

    examples = []
    for index in ranked_indexes:
        row = profile["rows"][int(index)]
        excerpt = compact_space(row["text"])[:1200]
        examples.append(
            RetrievedExample(
                article_id=row["article_id"],
                author=row["author"],
                similarity=round(float(similarities[index]), 4),
                excerpt=excerpt,
            )
        )
    return examples
