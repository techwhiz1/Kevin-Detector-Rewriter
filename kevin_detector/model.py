"""Model factory for the Kevin authorship detector."""

from __future__ import annotations

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import FeatureUnion, Pipeline
from sklearn.preprocessing import StandardScaler

from kevin_detector.features import StyleFeatureExtractor


def build_pipeline() -> Pipeline:
    """Build a conservative authorship classifier for small datasets."""
    features = FeatureUnion(
        transformer_list=[
            (
                "char_ngrams",
                TfidfVectorizer(
                    analyzer="char_wb",
                    ngram_range=(3, 5),
                    min_df=2,
                    max_features=120_000,
                    sublinear_tf=True,
                    lowercase=True,
                ),
            ),
            (
                "style",
                Pipeline(
                    [
                        ("extract", StyleFeatureExtractor()),
                        ("scale", StandardScaler()),
                    ]
                ),
            ),
        ]
    )

    return Pipeline(
        [
            ("features", features),
            (
                "classifier",
                LogisticRegression(
                    C=2.0,
                    class_weight="balanced",
                    max_iter=3000,
                    random_state=42,
                    solver="liblinear",
                ),
            ),
        ]
    )
