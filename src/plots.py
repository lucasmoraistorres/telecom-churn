"""Plotting helpers with a consistent executive visual style."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import pandas as pd
import seaborn as sns

from .utils import FIGURES_DIR


PRIMARY = "#1F4E79"
SECONDARY = "#D1495B"
ACCENT = "#2A9D8F"
NEUTRAL = "#F3F4F6"
DARK = "#1F2937"


def set_plot_style() -> None:
    """Apply a clean visual theme across notebooks and scripts."""

    sns.set_theme(
        context="notebook",
        style="whitegrid",
        palette=[PRIMARY, SECONDARY, ACCENT, "#F4A261", "#6A4C93"],
    )
    plt.rcParams.update(
        {
            "figure.facecolor": "white",
            "axes.facecolor": "white",
            "axes.edgecolor": "#D1D5DB",
            "axes.labelcolor": DARK,
            "axes.titleweight": "bold",
            "axes.titlesize": 14,
            "axes.labelsize": 11,
            "xtick.color": DARK,
            "ytick.color": DARK,
            "font.size": 10,
            "legend.frameon": False,
        }
    )


def save_figure(name: str, fig: plt.Figure | None = None, dpi: int = 160) -> Path:
    """Save the current matplotlib figure under reports/figures."""

    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    output_path = FIGURES_DIR / name
    active_fig = fig or plt.gcf()
    active_fig.savefig(output_path, dpi=dpi, bbox_inches="tight")
    return output_path


def plot_churn_distribution(df: pd.DataFrame, target: str = "Churn") -> plt.Axes:
    """Plot customer churn distribution."""

    set_plot_style()
    fig, ax = plt.subplots(figsize=(7, 4))
    order = ["No", "Yes"]
    counts = df[target].value_counts(normalize=True).reindex(order) * 100
    sns.barplot(x=counts.index, y=counts.values, ax=ax, palette=[PRIMARY, SECONDARY])
    ax.set_title("Quase 1 em cada 4 clientes cancelou o serviço")
    ax.set_xlabel("Churn")
    ax.set_ylabel("% da base")
    ax.set_ylim(0, max(100, counts.max() + 10))
    for index, value in enumerate(counts.values):
        ax.text(index, value + 1, f"{value:.1f}%", ha="center", weight="bold")
    return ax


def plot_churn_rate_by_category(
    df: pd.DataFrame,
    category: str,
    target: str = "Churn",
    title: str | None = None,
    min_count: int = 1,
    figsize: tuple[int, int] = (8, 4),
) -> plt.Axes:
    """Plot churn rate by a categorical feature."""

    set_plot_style()
    summary = (
        df.groupby(category)[target]
        .agg(customers="size", churn_rate=lambda values: values.eq("Yes").mean() * 100)
        .query("customers >= @min_count")
        .sort_values("churn_rate", ascending=False)
        .reset_index()
    )

    fig, ax = plt.subplots(figsize=figsize)
    sns.barplot(data=summary, x="churn_rate", y=category, ax=ax, color=PRIMARY)
    ax.set_title(title or f"Churn por {category}")
    ax.set_xlabel("Taxa de churn (%)")
    ax.set_ylabel("")
    ax.set_xlim(0, min(100, max(10, summary["churn_rate"].max() + 8)))
    for container in ax.containers:
        ax.bar_label(container, fmt="%.1f%%", padding=3, fontsize=9)
    return ax


def plot_numeric_distribution_by_churn(
    df: pd.DataFrame,
    numeric_column: str,
    target: str = "Churn",
    title: str | None = None,
    figsize: tuple[int, int] = (8, 4),
) -> plt.Axes:
    """Plot numeric feature distribution segmented by churn."""

    set_plot_style()
    fig, ax = plt.subplots(figsize=figsize)
    sns.kdeplot(
        data=df,
        x=numeric_column,
        hue=target,
        common_norm=False,
        fill=True,
        alpha=0.35,
        ax=ax,
    )
    ax.set_title(title or f"Distribuicao de {numeric_column} por churn")
    ax.set_xlabel(numeric_column)
    ax.set_ylabel("Densidade")
    return ax


def plot_correlation_heatmap(
    df: pd.DataFrame,
    numeric_columns: list[str] | None = None,
    title: str = "Correlacao entre variaveis numericas",
    figsize: tuple[int, int] = (7, 5),
) -> plt.Axes:
    """Plot a correlation heatmap for numeric columns."""

    set_plot_style()
    selected = numeric_columns or df.select_dtypes(include="number").columns.tolist()
    corr = df[selected].corr()
    fig, ax = plt.subplots(figsize=figsize)
    sns.heatmap(
        corr,
        annot=True,
        fmt=".2f",
        cmap="RdBu_r",
        center=0,
        linewidths=0.5,
        cbar_kws={"shrink": 0.8},
        ax=ax,
    )
    ax.set_title(title)
    return ax


def plot_segment_heatmap(
    df: pd.DataFrame,
    index: str,
    columns: str,
    values: str = "churn_rate",
    title: str = "Mapa de calor de churn por segmento",
    figsize: tuple[int, int] = (8, 5),
) -> plt.Axes:
    """Plot a pivot-table heatmap for segment churn analysis."""

    set_plot_style()
    pivot = df.pivot_table(index=index, columns=columns, values=values, aggfunc="mean")
    fig, ax = plt.subplots(figsize=figsize)
    sns.heatmap(
        pivot,
        annot=True,
        fmt=".1f",
        cmap="YlOrRd",
        linewidths=0.5,
        cbar_kws={"label": "Churn (%)"},
        ax=ax,
    )
    ax.set_title(title)
    ax.set_xlabel(columns)
    ax.set_ylabel(index)
    return ax


def plot_churn_rate_by_service(
    df: pd.DataFrame,
    feature: str,
    target: str = "Churn",
    title: str | None = None,
    figsize: tuple[int, int] = (10, 5),
) -> plt.Axes:

    # =========================
    # ESTILO
    # =========================
    sns.set_theme(
        style="white",
        context="talk",
    )

    # =========================
    # AGREGAÇÃO
    # =========================
    summary = (
        df.groupby(feature)[target]
        .apply(lambda x: x.eq("Yes").mean() * 100)
        .reset_index(name="churn_rate")
        .sort_values(feature)
    )

    # =========================
    # FIGURA
    # =========================
    fig, ax = plt.subplots(figsize=figsize)

    # =========================
    # LINHA
    # =========================
    sns.lineplot(
        data=summary,
        x=feature,
        y="churn_rate",
        marker="o",
        linewidth=3,
        markersize=8,
        color="#2563eb",
        ax=ax,
    )

    # =========================
    # ÁREA SUAVE
    # =========================
    ax.fill_between(
        summary[feature],
        summary["churn_rate"],
        alpha=0.12,
        color="#2563eb",
    )

    # =========================
    # TÍTULO
    # =========================
    ax.set_title(
        title or "Maior profundidade de serviços reduz churn",
        fontsize=18,
        fontweight="bold",
        pad=20,
    )

    # =========================
    # EIXOS
    # =========================
    ax.set_xlabel("Quantidade de serviços")
    ax.set_ylabel("Taxa de churn")

    ax.yaxis.set_major_formatter(mtick.PercentFormatter())

    # =========================
    # GRID
    # =========================
    ax.grid(
        axis="y",
        linestyle="--",
        alpha=0.25,
    )

    ax.grid(axis="x", visible=False)

    # =========================
    # LABELS
    # =========================
    for x, y in zip(summary[feature], summary["churn_rate"]):

        ax.text(
            x,
            y + 1,
            f"{y:.1f}%",
            ha="center",
            fontsize=10,
            fontweight="semibold",
            color="#1e293b",
        )

    # =========================
    # LIMPEZA VISUAL
    # =========================
    sns.despine()

    plt.tight_layout()

    return ax
