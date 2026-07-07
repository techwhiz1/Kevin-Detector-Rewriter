#!/usr/bin/env python3
"""Prepare JSONL supervised fine-tuning data for the Kevin rewriter."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from kevin_rewriter.sft_data import build_sft_examples, write_jsonl


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", default="data.csv")
    parser.add_argument("--output-dir", default="data/rewriter_sft")
    parser.add_argument("--seed", type=int, default=42)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    splits = build_sft_examples(args.data, seed=args.seed)
    output_dir = Path(args.output_dir)
    summary = {}

    for split, rows in splits.items():
        path = output_dir / f"{split}.jsonl"
        write_jsonl(rows, path)
        summary[split] = {"rows": len(rows), "path": str(path)}
        print(f"Saved {split}: {path} ({len(rows)} rows)")

    summary_path = output_dir / "summary.json"
    summary_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"Saved summary: {summary_path}")


if __name__ == "__main__":
    main()
