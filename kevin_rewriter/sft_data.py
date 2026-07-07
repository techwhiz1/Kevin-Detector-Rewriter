"""Build supervised fine-tuning examples for Kevin-style rewriting."""

from __future__ import annotations

import json
import random
import re
from pathlib import Path

from kevin_detector.data import load_dataset
from kevin_rewriter.text_utils import compact_space, split_sentences, words


SYSTEM_PROMPT = (
    "You rewrite factual local and business news articles using Kevin's editorial "
    "characteristics while preserving facts, names, dates, numbers, locations, "
    "organizations, and quotations. Do not invent facts or claim Kevin wrote it."
)


def _headline_and_body(text: str) -> tuple[str, str]:
    compact = compact_space(text)
    sentences = split_sentences(compact)
    if not sentences:
        return "", compact
    first = sentences[0]
    if len(words(first)) <= 16:
        return first.rstrip(".!?"), compact[len(first) :].strip()
    return " ".join(words(first)[:12]).rstrip(",.;:"), compact


def _important_sentences(text: str, limit: int = 12) -> list[str]:
    sentences = split_sentences(compact_space(text))
    if len(sentences) <= limit:
        return sentences

    selected = []
    for sentence in sentences:
        has_number = bool(re.search(r"\d|\$|%", sentence))
        has_quote = any(mark in sentence for mark in ['"', "'", "“", "”"])
        has_entity = len(re.findall(r"\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\b", sentence)) >= 2
        if has_number or has_quote or has_entity:
            selected.append(sentence)
        if len(selected) >= limit:
            break

    if len(selected) < limit:
        for sentence in sentences:
            if sentence not in selected:
                selected.append(sentence)
            if len(selected) >= limit:
                break
    return selected[:limit]


def article_to_brief(text: str) -> str:
    headline, body = _headline_and_body(text)
    facts = _important_sentences(body)
    bullets = "\n".join(f"- {fact}" for fact in facts)
    return (
        "Rewrite the following factual brief as a polished local/business news article "
        "in the target editorial style.\n\n"
        f"Working headline: {headline}\n\n"
        f"Facts to preserve:\n{bullets}"
    )


def make_messages(input_text: str, output_text: str) -> list[dict[str, str]]:
    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": input_text},
        {"role": "assistant", "content": output_text},
    ]


def build_sft_examples(data_path: str | Path, seed: int = 42) -> dict[str, list[dict]]:
    dataset = load_dataset(data_path, strip_leakage=True)
    rows = [
        {
            "article_id": article_id or str(index),
            "text": text,
        }
        for index, (article_id, text, label) in enumerate(
            zip(dataset.article_ids, dataset.texts, dataset.labels),
            start=1,
        )
        if label == 1
    ]
    if len(rows) < 10:
        raise ValueError("Need at least 10 Kevin articles to build useful SFT splits")

    rng = random.Random(seed)
    rng.shuffle(rows)

    train_end = max(1, round(len(rows) * 0.70))
    valid_end = max(train_end + 1, round(len(rows) * 0.85))
    split_rows = {
        "train": rows[:train_end],
        "validation": rows[train_end:valid_end],
        "test": rows[valid_end:],
    }

    examples = {}
    for split, split_items in split_rows.items():
        examples[split] = []
        for row in split_items:
            brief = article_to_brief(row["text"])
            examples[split].append(
                {
                    "article_id": row["article_id"],
                    "split": split,
                    "input": brief,
                    "output": row["text"],
                    "messages": make_messages(brief, row["text"]),
                }
            )
    return examples


def write_jsonl(rows: list[dict], path: str | Path) -> None:
    output_path = Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")
