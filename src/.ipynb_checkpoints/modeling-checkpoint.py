"""Model training, evaluation and interpretability helpers."""

from __future__ import annotations

from dataclasses import dataclass

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.base import clone
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
    RocCurveDisplay,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

from .plots import PRIMARY, SECONDARY, set_plot_style
from .preprocessing import build_preprocessor, infer_feature_types, split_features_target
from .utils import RANDOM_STATE, TARGET_COLUMN


@dataclass
class ModelResult:
    """Container with fitted model and evaluation metrics."""

    name: str
    pipeline: Pipeline
    metrics: dict[str, float]
    classification_report: dict


def make_train_test_split(
    df: pd.DataFrame,
    test_size: float = 0.2,
    random_state: int = RANDOM_STATE,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series]:
    """Create a stratified train/test split for churn modeling."""

    X, y = split_features_target(df)
    return train_test_split(
        X,
        y,
        test_size=test_size,
        random_state=random_state,
        stratify=y,
    )


def get_candidate_models(random_state: int = RANDOM_STATE) -> dict[str, object]:
    """Return baseline and candidate churn classifiers."""

    models: dict[str, object] = {
        "Baseline - Majority Class": DummyClassifier(strategy="most_frequent"),
        "Logistic Regression": LogisticRegression(
            max_iter=2000,
            class_weight="balanced",
            random_state=random_state,
        ),
        "Random Forest": RandomForestClassifier(
            n_estimators=400,
            max_depth=8,
            min_samples_leaf=15,
            class_weight="balanced_subsample",
            random_state=random_state,
            n_jobs=-1,
        ),
    }

    try:
        from xgboost import XGBClassifier

        models["XGBoost"] = XGBClassifier(
            n_estimators=300,
            max_depth=3,
            learning_rate=0.05,
            subsample=0.9,
            colsample_bytree=0.9,
            eval_metric="logloss",
            random_state=random_state,
        )
    except Exception:
        # XGBoost is optional. The project remains fully functional without it.
        pass

    return models


def build_model_pipeline(
    df: pd.DataFrame,
    estimator: object,
    scale_numeric: bool = True,
) -> Pipeline:
    """Create a complete preprocessing + model pipeline."""

    numeric_features, categorical_features = infer_feature_types(df)
    preprocessor = build_preprocessor(
        numeric_features=numeric_features,
        categorical_features=categorical_features,
        scale_numeric=scale_numeric,
    )
    return Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("model", estimator),
        ]
    )


def _predict_scores(pipeline: Pipeline, X_test: pd.DataFrame) -> np.ndarray:
    """Return probability-like scores for ROC AUC."""

    if hasattr(pipeline.named_steps["model"], "predict_proba"):
        return pipeline.predict_proba(X_test)[:, 1]
    if hasattr(pipeline.named_steps["model"], "decision_function"):
        return pipeline.decision_function(X_test)
    return pipeline.predict(X_test)


def evaluate_model(
    name: str,
    pipeline: Pipeline,
    X_train: pd.DataFrame,
    X_test: pd.DataFrame,
    y_train: pd.Series,
    y_test: pd.Series,
) -> ModelResult:
    """Fit and evaluate one model."""

    fitted = clone(pipeline)
    fitted.fit(X_train, y_train)
    y_pred = fitted.predict(X_test)
    y_score = _predict_scores(fitted, X_test)

    metrics = {
        "accuracy": accuracy_score(y_test, y_pred),
        "precision": precision_score(y_test, y_pred, zero_division=0),
        "recall": recall_score(y_test, y_pred, zero_division=0),
        "f1": f1_score(y_test, y_pred, zero_division=0),
        "roc_auc": roc_auc_score(y_test, y_score),
    }

    return ModelResult(
        name=name,
        pipeline=fitted,
        metrics=metrics,
        classification_report=classification_report(
            y_test,
            y_pred,
            target_names=["No Churn", "Churn"],
            output_dict=True,
            zero_division=0,
        ),
    )


def evaluate_candidate_models(
    df: pd.DataFrame,
    random_state: int = RANDOM_STATE,
) -> tuple[pd.DataFrame, dict[str, ModelResult], tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series]]:
    """Train and evaluate all candidate models using the same split."""

    X_train, X_test, y_train, y_test = make_train_test_split(
        df,
        random_state=random_state,
    )
    results: dict[str, ModelResult] = {}

    for name, estimator in get_candidate_models(random_state).items():
        scale_numeric = name in {"Logistic Regression", "Baseline - Majority Class"}
        pipeline = build_model_pipeline(df, estimator, scale_numeric=scale_numeric)
        results[name] = evaluate_model(name, pipeline, X_train, X_test, y_train, y_test)

    metrics_df = (
        pd.DataFrame({name: result.metrics for name, result in results.items()})
        .T.reset_index()
        .rename(columns={"index": "model"})
        .sort_values("roc_auc", ascending=False)
    )
    return metrics_df, results, (X_train, X_test, y_train, y_test)


def get_feature_names_from_pipeline(pipeline: Pipeline) -> list[str]:
    """Return transformed feature names from the fitted preprocessing step."""

    preprocessor = pipeline.named_steps["preprocessor"]
    return preprocessor.get_feature_names_out().tolist()


def extract_feature_importance(
    model_result: ModelResult,
    top_n: int = 20,
) -> pd.DataFrame:
    """Extract coefficients or feature importances from a fitted pipeline."""

    pipeline = model_result.pipeline
    model = pipeline.named_steps["model"]
    feature_names = get_feature_names_from_pipeline(pipeline)

    if hasattr(model, "feature_importances_"):
        values = model.feature_importances_
        importance_type = "importance"
    elif hasattr(model, "coef_"):
        values = np.ravel(model.coef_)
        importance_type = "coefficient"
    else:
        return pd.DataFrame(columns=["feature", "importance", "abs_importance", "type"])

    importance = pd.DataFrame(
        {
            "feature": feature_names,
            "importance": values,
            "abs_importance": np.abs(values),
            "type": importance_type,
        }
    )
    return importance.sort_values("abs_importance", ascending=False).head(top_n)


def plot_model_comparison(metrics_df: pd.DataFrame) -> plt.Axes:
    """Plot model metrics side by side."""

    set_plot_style()
    long_metrics = metrics_df.melt(
        id_vars="model",
        value_vars=["accuracy", "precision", "recall", "f1", "roc_auc"],
        var_name="metric",
        value_name="score",
    )
    fig, ax = plt.subplots(figsize=(10, 5))
    sns.barplot(data=long_metrics, x="score", y="model", hue="metric", ax=ax)
    ax.set_title("Comparacao de modelos de churn")
    ax.set_xlabel("Score")
    ax.set_ylabel("")
    ax.set_xlim(0, 1)
    return ax


def plot_roc_curves(
    results: dict[str, ModelResult],
    X_test: pd.DataFrame,
    y_test: pd.Series,
) -> plt.Axes:
    """Plot ROC curves for all fitted candidate models."""

    set_plot_style()
    fig, ax = plt.subplots(figsize=(7, 5))
    for name, result in results.items():
        if name.startswith("Baseline"):
            continue
        RocCurveDisplay.from_estimator(
            result.pipeline,
            X_test,
            y_test,
            name=name,
            ax=ax,
        )
    ax.plot([0, 1], [0, 1], linestyle="--", color="#9CA3AF")
    ax.set_title("Curvas ROC indicam poder de discriminacao")
    return ax


def plot_confusion_matrix_percent(
    model_result: ModelResult,
    X_test: pd.DataFrame,
    y_test: pd.Series,
) -> plt.Axes:
    """Plot confusion matrix normalized by actual class."""

    set_plot_style()
    y_pred = model_result.pipeline.predict(X_test)
    matrix = confusion_matrix(y_test, y_pred, normalize="true")
    fig, ax = plt.subplots(figsize=(5, 4))
    sns.heatmap(
        matrix,
        annot=True,
        fmt=".1%",
        cmap="Blues",
        xticklabels=["No Churn", "Churn"],
        yticklabels=["No Churn", "Churn"],
        cbar=False,
        ax=ax,
    )
    ax.set_title(f"Matriz de confusao - {model_result.name}")
    ax.set_xlabel("Predito")
    ax.set_ylabel("Real")
    return ax

