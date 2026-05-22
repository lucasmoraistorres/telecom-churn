"""Shared utilities for paths, exports and project-level constants."""

from __future__ import annotations

from pathlib import Path
from typing import Iterable

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
REPORTS_DIR = PROJECT_ROOT / "reports"
FIGURES_DIR = REPORTS_DIR / "figures"

TARGET_COLUMN = "Churn"
RANDOM_STATE = 42
POSITIVE_CLASS = "Yes"


def ensure_directories(paths: Iterable[Path] | None = None) -> None:
    """Create the default project directories when they do not exist."""

    default_paths = [
        RAW_DATA_DIR,
        PROCESSED_DATA_DIR,
        REPORTS_DIR,
        FIGURES_DIR,
    ]
    for path in paths or default_paths:
        path.mkdir(parents=True, exist_ok=True)


def save_dataframe(df: pd.DataFrame, path: str | Path, index: bool = False) -> Path:
    """Save a dataframe as CSV and return the normalized output path."""

    output_path = Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=index)
    return output_path


def churn_rate(series: pd.Series) -> float:
    """Return the percentage of customers with churn equal to Yes."""

    return (series.eq(POSITIVE_CLASS).mean() * 100).round(2)


def print_section(title: str) -> None:
    """Small helper for readable script logs."""

    line = "=" * len(title)
    print(f"\n{title}\n{line}")

