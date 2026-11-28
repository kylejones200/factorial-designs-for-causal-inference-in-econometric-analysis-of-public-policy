"""Two-by-two factorial ANOVA of US rail employment: Season x Period."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import statsmodels.api as sm
from statsmodels.formula.api import ols

ROOT = Path(__file__).parent
URL = "https://raw.githubusercontent.com/kylejones200/time_series/main/rail_factorial_data.csv"


def load(local: bool = True) -> pd.DataFrame:
    src = ROOT / "data" / "rail_factorial_data.csv" if local else URL
    return pd.read_csv(src, index_col=0, parse_dates=["Date"])


def fit(data: pd.DataFrame):
    model = ols("Employment ~ C(Season) * C(Period)", data=data).fit()
    return model, sm.stats.anova_lm(model, typ=2)


def plot(data: pd.DataFrame, path: Path) -> None:
    cell = data.pivot_table(index="Season", columns="Period", values="Employment")
    cell = cell.loc[["Winter", "Summer"], ["Pre-Recession", "Post-Recession"]]
    fig, ax = plt.subplots(figsize=(6, 4))
    for period, color in [("Pre-Recession", "black"), ("Post-Recession", "gray")]:
        ax.plot(cell.index, cell[period], marker="o", color=color)
        ax.annotate(period, xy=("Summer", cell.loc["Summer", period]), xytext=(10, 0),
                    textcoords="offset points", ha="left", va="center", fontsize=10, color=color)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.set_title("Rail Employment by Season and Economic Period", fontsize=11)
    ax.set_ylabel("Employment")
    fig.tight_layout()
    fig.savefig(path, dpi=300)


if __name__ == "__main__":
    df = load()
    _, table = fit(df)
    print(df.groupby(["Period", "Season"])["Employment"].agg(["count", "mean"]).round(0))
    print(table)
    plot(df, ROOT / "figures" / "rail_interaction_plot.png")
