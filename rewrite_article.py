#!/usr/bin/env python3
"""Create a Kevin-style rewrite prompt and optional conservative local draft."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import joblib

from kevin_detector.preprocessing import sanitize_text
from kevin_rewriter.generation import generate_with_finetuned_adapter
from kevin_rewriter.profile import load_profile, retrieve_examples
from kevin_rewriter.prompting import build_rewrite_prompt, conservative_local_draft


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--file", help="Input article text file.")
    source.add_argument("--text", help="Input article text.")
    parser.add_argument("--profile", default="models/kevin_rewriter_profile.joblib")
    parser.add_argument("--detector", default="models/kevin_detector.joblib")
    parser.add_argument("--examples", type=int, default=3)
    parser.add_argument(
        "--mode",
        choices=["prompt", "draft", "both", "finetuned"],
        default="both",
        help="Output an LLM prompt, conservative local draft, both, or a fine-tuned model rewrite.",
    )
    parser.add_argument("--base-model", help="Base Hugging Face model used for fine-tuned generation.")
    parser.add_argument("--adapter", default="models/kevin_rewriter_adapter")
    parser.add_argument("--max-new-tokens", type=int, default=1400)
    parser.add_argument("--temperature", type=float, default=0.7)
    parser.add_argument("--top-p", type=float, default=0.9)
    parser.add_argument("--output", help="Optional output path.")
    return parser.parse_args()


def _load_article(args: argparse.Namespace) -> str:
    if args.file:
        return Path(args.file).read_text(encoding="utf-8", errors="replace")
    return args.text


def _score_with_detector(text: str, detector_path: str) -> float | None:
    path = Path(detector_path)
    if not path.exists():
        return None
    bundle = joblib.load(path)
    model = bundle["model"]
    clean_text = sanitize_text(text, strip_leakage=True)
    return round(float(model.predict_proba([clean_text])[0][1]) * 100, 2)


def main() -> None:
    args = parse_args()
    article = _load_article(args)
    profile = load_profile(args.profile)
    examples = retrieve_examples(profile, article, limit=args.examples)

    sections = []
    scores = {"input_kevin_score": _score_with_detector(article, args.detector)}

    if args.mode in {"prompt", "both"}:
        sections.append("# Rewrite Prompt\n\n" + build_rewrite_prompt(article, profile, examples))

    if args.mode in {"draft", "both"}:
        draft = conservative_local_draft(article, profile)
        scores["draft_kevin_score"] = _score_with_detector(draft, args.detector)
        sections.append("# Conservative Local Draft\n\n" + draft)

    if args.mode == "finetuned":
        if not args.base_model:
            raise SystemExit("--base-model is required when --mode finetuned")
        prompt = build_rewrite_prompt(article, profile, examples)
        rewrite = generate_with_finetuned_adapter(
            prompt=prompt,
            base_model=args.base_model,
            adapter_path=args.adapter,
            max_new_tokens=args.max_new_tokens,
            temperature=args.temperature,
            top_p=args.top_p,
        )
        scores["finetuned_kevin_score"] = _score_with_detector(rewrite, args.detector)
        sections.append("# Fine-Tuned Rewrite\n\n" + rewrite)

    sections.append("# Scores\n\n```json\n" + json.dumps(scores, indent=2) + "\n```")
    result = "\n\n".join(sections).strip() + "\n"

    if args.output:
        Path(args.output).write_text(result, encoding="utf-8")
        print(f"Saved rewrite output: {args.output}")
    else:
        print(result)


if __name__ == "__main__":
    main()
