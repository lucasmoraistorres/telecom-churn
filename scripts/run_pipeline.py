"""Run the end-to-end Telco churn analytics pipeline."""

from __future__ import annotations

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(PROJECT_ROOT))

import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

from src.feature_engineering import add_business_features, build_segment_table  # noqa: E402
from src.modeling import (  # noqa: E402
    evaluate_candidate_models,
    extract_feature_importance,
    plot_confusion_matrix_percent,
    plot_model_comparison,
    plot_roc_curves,
)
from src.plots import (  # noqa: E402
    plot_churn_distribution,
    plot_churn_rate_by_category,
    save_figure,
)
from src.preprocessing import clean_telco_data, load_telco_data  # noqa: E402
from src.utils import (  # noqa: E402
    FIGURES_DIR,
    PROCESSED_DATA_DIR,
    REPORTS_DIR,
    ensure_directories,
    print_section,
    save_dataframe,
)


def main() -> None:
    """Execute data processing, modeling and report artifact generation."""

    ensure_directories()

    print_section("1. Loading and cleaning data")
    raw = load_telco_data(auto_download=True)
    clean = clean_telco_data(raw)
    clean_path = save_dataframe(clean, PROCESSED_DATA_DIR / "01_clean_telco.csv")
    print(f"Clean data saved to: {clean_path}")

    print_section("2. Feature engineering")
    featured = add_business_features(clean)
    featured_path = save_dataframe(
        featured,
        PROCESSED_DATA_DIR / "02_feature_engineered_telco.csv",
    )
    print(f"Feature engineered data saved to: {featured_path}")

    print_section("3. Business segmentation")
    high_risk_segments = build_segment_table(
        featured,
        ["Contract", "tenure_group", "monthly_charge_level"],
        min_customers=25,
    )
    segment_path = save_dataframe(
        high_risk_segments,
        REPORTS_DIR / "high_risk_segments.csv",
    )
    print(f"Segment table saved to: {segment_path}")

    print_section("4. Exploratory figures")
    plot_churn_distribution(featured)
    save_figure("01_churn_distribution.png")
    plt.close()

    plot_churn_rate_by_category(
        featured,
        "Contract",
        title="Contratos mensais concentram maior risco de cancelamento",
    )
    save_figure("02_churn_by_contract.png")
    plt.close()

    plot_churn_rate_by_category(
        featured,
        "tenure_group",
        title="Clientes recentes apresentam maior vulnerabilidade ao churn",
    )
    save_figure("03_churn_by_tenure_group.png")
    plt.close()

    plot_churn_rate_by_category(
        featured,
        "monthly_charge_level",
        title="Faixas de cobrança ajudam a detectar pressão de preço",
    )
    save_figure("04_churn_by_monthly_charge_level.png")
    plt.close()

    print_section("5. Modeling")
    metrics_df, results, split_data = evaluate_candidate_models(featured)
    X_train, X_test, y_train, y_test = split_data
    metrics_path = save_dataframe(metrics_df, REPORTS_DIR / "model_metrics.csv")
    print(metrics_df.to_string(index=False))
    print(f"Model metrics saved to: {metrics_path}")

    plot_model_comparison(metrics_df)
    save_figure("05_model_comparison.png")
    plt.close()

    plot_roc_curves(results, X_test, y_test)
    save_figure("06_roc_curves.png")
    plt.close()

    best_name = metrics_df.loc[~metrics_df["model"].str.startswith("Baseline"), "model"].iloc[0]
    best_result = results[best_name]
    print(f"Best model by ROC AUC: {best_name}")

    plot_confusion_matrix_percent(best_result, X_test, y_test)
    save_figure("07_confusion_matrix_best_model.png")
    plt.close()

    importance = extract_feature_importance(best_result, top_n=30)
    if not importance.empty:
        importance_path = save_dataframe(
            importance,
            REPORTS_DIR / "feature_importance.csv",
        )
        print(f"Feature importance saved to: {importance_path}")

    print_section("Pipeline completed")
    print(f"Figures available at: {FIGURES_DIR}")
    print(f"Reports available at: {REPORTS_DIR}")


if __name__ == "__main__":
    main()

