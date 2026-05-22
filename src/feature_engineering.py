"""Business-oriented feature engineering for churn analysis."""

from __future__ import annotations

import numpy as np
import pandas as pd


SERVICE_COLUMNS = [
    "PhoneService",
    "MultipleLines",
    "OnlineSecurity",
    "OnlineBackup",
    "DeviceProtection",
    "TechSupport",
    "StreamingTV",
    "StreamingMovies",
]

SECURITY_SERVICE_COLUMNS = ["OnlineSecurity", "TechSupport", "OnlineBackup"]
STREAMING_SERVICE_COLUMNS = ["StreamingTV", "StreamingMovies"]

FEATURE_RATIONALE = {
    "tenure_group": "Customer lifecycle stage. Early-tenure customers usually have weaker switching costs and lower product habit.",
    "services_count": "Depth of relationship. More subscribed services can indicate higher embeddedness and retention potential.",
    "monthly_charge_level": "Commercial pressure. Higher monthly bills can raise price sensitivity and churn risk.",
    "is_long_term_customer": "Relationship maturity. Long-tenure customers tend to be more stable and may require different retention actions.",
    "has_security_services": "Value-added protection. Security and support services can increase perceived value and reduce cancellation.",
}


def add_tenure_group(df: pd.DataFrame) -> pd.Series:
    """Bucket tenure into business-friendly lifecycle groups."""

    bins = [-0.01, 6, 12, 24, 48, np.inf]
    labels = ["0-6 months", "7-12 months", "13-24 months", "25-48 months", "49+ months"]
    return pd.cut(df["tenure"], bins=bins, labels=labels)


def add_monthly_charge_level(df: pd.DataFrame) -> pd.Series:
    """Create monthly charge tiers using robust quartile-based bins."""

    try:
        return pd.qcut(
            df["MonthlyCharges"],
            q=4,
            labels=["Low", "Medium", "High", "Premium"],
            duplicates="drop",
        )
    except ValueError:
        return pd.cut(
            df["MonthlyCharges"],
            bins=4,
            labels=["Low", "Medium", "High", "Premium"],
        )


def add_business_features(df: pd.DataFrame) -> pd.DataFrame:
    """Create churn features with clear commercial interpretation."""

    featured = df.copy()

    available_services = [column for column in SERVICE_COLUMNS if column in featured.columns]
    featured["services_count"] = featured[available_services].eq("Yes").sum(axis=1)
    featured["tenure_group"] = add_tenure_group(featured).astype("object")
    featured["monthly_charge_level"] = add_monthly_charge_level(featured).astype("object")
    featured["is_long_term_customer"] = np.where(featured["tenure"] >= 24, "Yes", "No")

    security_columns = [
        column for column in SECURITY_SERVICE_COLUMNS if column in featured.columns
    ]
    featured["has_security_services"] = np.where(
        featured[security_columns].eq("Yes").any(axis=1), "Yes", "No"
    )

    streaming_columns = [
        column for column in STREAMING_SERVICE_COLUMNS if column in featured.columns
    ]
    featured["has_streaming_services"] = np.where(
        featured[streaming_columns].eq("Yes").any(axis=1), "Yes", "No"
    )

    featured["avg_revenue_per_tenure_month"] = (
        featured["TotalCharges"] / featured["tenure"].replace(0, np.nan)
    ).fillna(featured["MonthlyCharges"])

    featured["charge_to_tenure_ratio"] = (
        featured["MonthlyCharges"] / (featured["tenure"] + 1)
    )

    return featured


def build_segment_table(
    df: pd.DataFrame,
    segment_columns: list[str],
    target_column: str = "Churn",
    positive_class: str = "Yes",
    min_customers: int = 30,
) -> pd.DataFrame:
    """Aggregate churn rate, volume and revenue by business segments."""

    segment = (
        df.groupby(segment_columns, dropna=False)
        .agg(
            customers=(target_column, "size"),
            churners=(target_column, lambda values: values.eq(positive_class).sum()),
            churn_rate=(target_column, lambda values: values.eq(positive_class).mean()),
            avg_monthly_charge=("MonthlyCharges", "mean"),
            avg_tenure=("tenure", "mean"),
        )
        .reset_index()
    )
    segment = segment[segment["customers"] >= min_customers].copy()
    segment["churn_rate"] = (segment["churn_rate"] * 100).round(2)
    segment["avg_monthly_charge"] = segment["avg_monthly_charge"].round(2)
    segment["avg_tenure"] = segment["avg_tenure"].round(1)
    return segment.sort_values(["churn_rate", "customers"], ascending=[False, False])

