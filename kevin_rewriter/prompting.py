"""Prompt and conservative draft generation."""

from __future__ import annotations

import textwrap

from kevin_detector.preprocessing import sanitize_text
from kevin_rewriter.profile import RetrievedExample
from kevin_rewriter.text_utils import compact_space, split_paragraphs, split_sentences, words


def build_rewrite_prompt(article: str, profile: dict, examples: list[RetrievedExample]) -> str:
    style = profile["style"]
    common_phrases = ", ".join(style["common_phrases"][:12])
    sentence_starts = ", ".join(style["common_sentence_starts"][:10])

    example_blocks = []
    for number, example in enumerate(examples, start=1):
        example_blocks.append(
            textwrap.dedent(
                f"""
                Example {number}
                Similarity: {example.similarity}
                Article ID: {example.article_id}
                Excerpt:
                {example.excerpt}
                """
            ).strip()
        )

    clean_article = sanitize_text(article, strip_leakage=True)
    examples_text = "\n\n".join(example_blocks)
    return f"""You are rewriting an article into Kevin's editorial style.

Task:
Rewrite the input article while preserving facts, people, organizations, dates, numbers, locations, and quotations.

Hard rules:
- Do not add facts that are not present in the input.
- Do not invent quotes.
- Keep named entities and numbers accurate.
- Do not include a byline or claim that Kevin wrote it.
- Keep the result readable as a factual local/business news article.
- If a detail is uncertain, keep the original wording instead of guessing.

Kevin style profile:
- Articles in profile: {profile["article_count"]}
- Typical words per sentence: {style["words_per_sentence"]}
- Typical words per paragraph: {style["words_per_paragraph"]}
- Typical paragraphs per article: {style["paragraphs_per_article"]}
- Common topic/style phrases from the corpus: {common_phrases}
- Common sentence openings from the corpus: {sentence_starts}

Relevant Kevin examples:
{examples_text}

Input article:
{clean_article}

Output:"""


def conservative_local_draft(article: str, profile: dict) -> str:
    """Create a fact-preserving local draft without requiring a generative LLM."""
    clean_article = sanitize_text(article, strip_leakage=True)
    paragraphs = split_paragraphs(clean_article)
    if not paragraphs:
        return ""

    first = compact_space(paragraphs[0])
    first_words = words(first)
    has_headline = len(first_words) <= 16 and not first.endswith((".", "!", "?"))
    headline = first if has_headline else " ".join(first_words[:10]).rstrip(",.;:")

    body_text = "\n\n".join(paragraphs[1:] if has_headline else paragraphs)
    sentences = split_sentences(body_text)
    if not sentences:
        return headline

    target_words = int(profile["style"]["words_per_paragraph"]["median"] or 85)
    target_words = max(55, min(110, target_words))

    output_paragraphs = []
    current = []
    current_words = 0
    for sentence in sentences:
        sentence = compact_space(sentence)
        count = len(words(sentence))
        if current and current_words + count > target_words:
            output_paragraphs.append(" ".join(current))
            current = []
            current_words = 0
        current.append(sentence)
        current_words += count
    if current:
        output_paragraphs.append(" ".join(current))

    if output_paragraphs:
        lead = output_paragraphs[0]
        if not lead.lower().startswith(("the ", "a ", "an ", "with ", "after ", "as ")):
            output_paragraphs[0] = lead

    return headline + "\n\n" + "\n\n".join(output_paragraphs)
