"""Data loading and cleaning routines for the Telco churn dataset."""

from __future__ import annotations

import shutil
from pathlib import Path
from typing import Iterable

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from .utils import POSITIVE_CLASS, RAW_DATA_DIR, TARGET_COLUMN


EXPECTED_COLUMNS = [
    "gender",
    "SeniorCitizen",
    "Partner",
    "Dependents",
    "tenure",
    "PhoneService",
    "MultipleLines",
    "InternetService",
    "OnlineSecurity",
    "OnlineBackup",
    "DeviceProtection",
    "TechSupport",
    "StreamingTV",
    "StreamingMovies",
    "Contract",
    "PaperlessBilling",
    "PaymentMethod",
    "MonthlyCharges",
    "TotalCharges",
    "Churn",
]

RAW_FILE_CANDIDATES = [
    "WA_Fn-UseC_-Telco-Customer-Churn.csv",
    "Telco-Customer-Churn.csv",
    "telco_customer_churn.csv",
    "telco_churn.csv",
]


def find_raw_dataset(raw_dir: str | Path = RAW_DATA_DIR) -> Path | None:
    """Find a likely Telco churn CSV in data/raw."""

    raw_path = Path(raw_dir)
    for filename in RAW_FILE_CANDIDATES:
        candidate = raw_path / filename
        if candidate.exists():
            return candidate

    csv_files = sorted(raw_path.glob("*.csv"))
    for candidate in csv_files:
        if "churn" in candidate.name.lower() or "telco" in candidate.name.lower():
            return candidate
    return None


def download_dataset_with_kagglehub(raw_dir: str | Path = RAW_DATA_DIR) -> Path:
    """Download the public Kaggle dataset through kagglehub when available."""

    try:
        import kagglehub
    except ImportError as exc:
        raise RuntimeError(
            "kagglehub is not installed. Run `pip install -r requirements.txt` "
            "or place the Telco CSV manually in data/raw."
        ) from exc

    raw_path = Path(raw_dir)
    raw_path.mkdir(parents=True, exist_ok=True)
    downloaded_path = Path(kagglehub.dataset_download("blastchar/telco-customer-churn"))

    csv_files = list(downloaded_path.glob("*.csv"))
    if not csv_files:
        raise FileNotFoundError(
            "KaggleHub finished, but no CSV was found in the downloaded dataset."
        )

    source = csv_files[0]
    destination = raw_path / "WA_Fn-UseC_-Telco-Customer-Churn.csv"
    shutil.copy2(source, destination)
    return destination


def load_telco_data(
    raw_dir: str | Path = RAW_DATA_DIR,
    auto_download: bool = True,
) -> pd.DataFrame:
    """Load the Telco Customer Churn dataset from data/raw.

    If no local CSV exists, the function optionally tries to download the
    public Kaggle dataset via kagglehub.
    """

    dataset_path = find_raw_dataset(raw_dir)
    if dataset_path is None and auto_download:
        dataset_path = download_dataset_with_kagglehub(raw_dir)

    if dataset_path is None:
        raise FileNotFoundError(
            "Dataset not found. Place `WA_Fn-UseC_-Telco-Customer-Churn.csv` "
            "inside data/raw or run `python scripts/download_data.py`."
        )

    return pd.read_csv(dataset_path)


def _strip_string_values(df: pd.DataFrame) -> pd.DataFrame:
    """Trim spaces in all object columns and convert empty strings to NaN."""

    cleaned = df.copy()
    object_columns = cleaned.select_dtypes(include="object").columns
    for column in object_columns:
        cleaned[column] = cleaned[column].astype(str).str.strip()
        cleaned[column] = cleaned[column].replace({"": np.nan, "nan": np.nan})
    return cleaned


def standardize_categoricals(df: pd.DataFrame) -> pd.DataFrame:
    """Apply light categorical standardization without changing business meaning."""

    cleaned = df.copy()

    yes_no_columns = [
        "Partner",
        "Dependents",
        "PhoneService",
        "PaperlessBilling",
        "Churn",
    ]
    service_columns = [
        "MultipleLines",
        "OnlineSecurity",
        "OnlineBackup",
        "DeviceProtection",
        "TechSupport",
        "StreamingTV",
        "StreamingMovies",
    ]

    yes_no_map = {
        "yes": "Yes",
        "no": "No",
        "y": "Yes",
        "n": "No",
        "true": "Yes",
        "false": "No",
        "1": "Yes",
        "0": "No",
    }

    for column in yes_no_columns:
        if column in cleaned.columns:
            cleaned[column] = cleaned[column].astype(str).str.strip().str.lower().map(yes_no_map).fillna(cleaned[column])

    for column in service_columns:
        if column in cleaned.columns:
            cleaned[column] = cleaned[column].replace(
                {
                    "No internet service": "No internet service",
                    "No phone service": "No phone service",
                    "yes": "Yes",
                    "no": "No",
                    "Yes": "Yes",
                    "No": "No",
                }
            )

    if "SeniorCitizen" in cleaned.columns:
        cleaned["SeniorCitizen"] = cleaned["SeniorCitizen"].map(
            {1: "Yes", 0: "No", "1": "Yes", "0": "No", "Yes": "Yes", "No": "No"}
        )

    return cleaned


def validate_schema(df: pd.DataFrame, expected_columns: Iterable[str] = EXPECTED_COLUMNS) -> None:
    """Validate whether the expected Telco columns are present."""

    missing = [column for column in expected_columns if column not in df.columns]
    if missing:
        raise ValueError(f"Missing expected columns: {missing}")


def clean_telco_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean the raw Telco churn dataframe and return an analysis-ready table."""

    validate_schema(df)
    cleaned = df.copy()
    cleaned.columns = cleaned.columns.str.strip()
    cleaned = _strip_string_values(cleaned)

    if "customerID" in cleaned.columns:
        cleaned = cleaned.drop(columns="customerID")

    cleaned["TotalCharges"] = pd.to_numeric(cleaned["TotalCharges"], errors="coerce")
    cleaned["MonthlyCharges"] = pd.to_numeric(cleaned["MonthlyCharges"], errors="coerce")
    cleaned["tenure"] = pd.to_numeric(cleaned["tenure"], errors="coerce")
    cleaned["totalcharges_was_missing"] = cleaned["TotalCharges"].isna().astype(int)

    zero_tenure_mask = cleaned["TotalCharges"].isna() & cleaned["tenure"].eq(0)
    cleaned.loc[zero_tenure_mask, "TotalCharges"] = 0

    # Remaining TotalCharges gaps are likely data-quality issues, so use a
    # conservative median imputation within contract type when possible.
    if cleaned["TotalCharges"].isna().any():
        grouped_median = cleaned.groupby("Contract")["TotalCharges"].transform("median")
        cleaned["TotalCharges"] = cleaned["TotalCharges"].fillna(grouped_median)
        cleaned["TotalCharges"] = cleaned["TotalCharges"].fillna(cleaned["TotalCharges"].median())

    cleaned = standardize_categoricals(cleaned)
    cleaned = cleaned.drop_duplicates().reset_index(drop=True)

    return cleaned


def split_features_target(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    """Split a modeling dataframe into X and y."""

    X = df.drop(columns=[TARGET_COLUMN])
    y = df[TARGET_COLUMN].map({POSITIVE_CLASS: 1, "No": 0})
    return X, y


def infer_feature_types(
    df: pd.DataFrame,
    target_column: str = TARGET_COLUMN,
) -> tuple[list[str], list[str]]:
    """Infer numeric and categorical feature names for sklearn pipelines."""

    feature_df = df.drop(columns=[target_column], errors="ignore")
    numeric_features = feature_df.select_dtypes(include=["number", "bool"]).columns.tolist()
    categorical_features = [
        column for column in feature_df.columns if column not in numeric_features
    ]
    return numeric_features, categorical_features


def build_preprocessor(
    numeric_features: list[str],
    categorical_features: list[str],
    scale_numeric: bool = True,
) -> ColumnTransformer:
    """Build a reusable sklearn preprocessing transformer."""

    numeric_steps = [("imputer", SimpleImputer(strategy="median"))]
    if scale_numeric:
        numeric_steps.append(("scaler", StandardScaler()))

    numeric_pipeline = Pipeline(steps=numeric_steps)
    categorical_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
        ]
    )

    return ColumnTransformer(
        transformers=[
            ("num", numeric_pipeline, numeric_features),
            ("cat", categorical_pipeline, categorical_features),
        ],
        remainder="drop",
    )

