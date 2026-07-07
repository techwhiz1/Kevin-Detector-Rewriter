#!/usr/bin/env python3
"""Score articles with the trained Kevin authorship detector."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import joblib

from kevin_detector.preprocessing import sanitize_text


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", default="models/kevin_detector.joblib")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--text", help="Article text to score.")
    source.add_argument("--file", help="Path to an article text file to score.")
    parser.add_argument(
        "--keep-leakage",
        action="store_true",
        help="Do not strip direct Kevin-name leakage before scoring.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    bundle = joblib.load(args.model)
    model = bundle["model"]

    if args.file:
        text = Path(args.file).read_text(encoding="utf-8", errors="replace")
    else:
        text = args.text

    clean_text = sanitize_text(text, strip_leakage=not args.keep_leakage)
    probability = float(model.predict_proba([clean_text])[0][1])
    label = "kevin" if probability >= 0.5 else "not_kevin"
    result = {
        "kevin_score": round(probability * 100, 2),
        "predicted_label": label,
        "threshold": 50,
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
