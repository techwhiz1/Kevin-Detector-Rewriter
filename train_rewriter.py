#!/usr/bin/env python3
"""Train a Kevin style profile and retrieval index for rewriting."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from kevin_rewriter.profile import save_profile, train_style_profile


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", default="data.csv")
    parser.add_argument("--output", default="models/kevin_rewriter_profile.joblib")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    profile = train_style_profile(args.data, label=1)
    save_profile(profile, args.output)

    summary = {
        "source_data": profile["source_data"],
        "article_count": profile["article_count"],
        "style": profile["style"],
    }
    summary_path = Path(args.output).with_suffix(".summary.json")
    summary_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    print(f"Saved rewriter profile: {args.output}")
    print(f"Saved profile summary: {summary_path}")
    print(f"Kevin articles used: {profile['article_count']}")


if __name__ == "__main__":
    main()
