#!/usr/bin/env python3
"""Train and evaluate the Kevin authorship detector."""

from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path

import joblib
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split

from kevin_detector import __version__
from kevin_detector.data import load_dataset
from kevin_detector.model import build_pipeline


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", default="data.csv", help="Training CSV path.")
    parser.add_argument(
        "--output",
        default="models/kevin_detector.joblib",
        help="Where to save the trained model bundle.",
    )
    parser.add_argument("--test-size", type=float, default=0.2)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument(
        "--keep-leakage",
        action="store_true",
        help="Do not strip direct Kevin-name leakage from text. Not recommended.",
    )
    return parser.parse_args()


def evaluate(model, texts: list[str], labels: list[int]) -> dict:
    predicted = model.predict(texts)
    probabilities = model.predict_proba(texts)[:, 1]

    metrics = {
        "accuracy": accuracy_score(labels, predicted),
        "precision": precision_score(labels, predicted, zero_division=0),
        "recall": recall_score(labels, predicted, zero_division=0),
        "f1": f1_score(labels, predicted, zero_division=0),
        "roc_auc": roc_auc_score(labels, probabilities),
        "confusion_matrix": confusion_matrix(labels, predicted).tolist(),
    }
    return metrics


def main() -> None:
    args = parse_args()
    strip_leakage = not args.keep_leakage
    dataset = load_dataset(args.data, strip_leakage=strip_leakage)
    label_counts = Counter(dataset.labels)

    train_texts, test_texts, train_labels, test_labels = train_test_split(
        dataset.texts,
        dataset.labels,
        test_size=args.test_size,
        random_state=args.seed,
        stratify=dataset.labels,
    )

    evaluation_model = build_pipeline()
    evaluation_model.fit(train_texts, train_labels)
    metrics = evaluate(evaluation_model, test_texts, test_labels)

    print("Dataset")
    print(f"  rows: {len(dataset.labels)}")
    print(f"  Kevin articles: {label_counts[1]}")
    print(f"  Other articles: {label_counts[0]}")
    print()
    print("Holdout metrics")
    for key, value in metrics.items():
        if key == "confusion_matrix":
            print(f"  {key}: {value}  # [[true_not_kevin, false_kevin], [false_not_kevin, true_kevin]]")
        else:
            print(f"  {key}: {value:.4f}")
    print()
    print("Classification report")
    print(classification_report(test_labels, evaluation_model.predict(test_texts), target_names=["not_kevin", "kevin"]))

    final_model = build_pipeline()
    final_model.fit(dataset.texts, dataset.labels)

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    metadata = {
        "version": __version__,
        "data_path": str(Path(args.data).resolve()),
        "rows": len(dataset.labels),
        "label_counts": {"not_kevin": label_counts[0], "kevin": label_counts[1]},
        "strip_leakage": strip_leakage,
        "test_size": args.test_size,
        "seed": args.seed,
        "metrics": metrics,
    }
    joblib.dump({"model": final_model, "metadata": metadata}, output_path)

    metadata_path = output_path.with_suffix(".metadata.json")
    metadata_path.write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    print(f"Saved model: {output_path}")
    print(f"Saved metadata: {metadata_path}")


if __name__ == "__main__":
    main()
