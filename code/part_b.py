import os
import sys

sys.path.insert(0, ".")

import pandas as pd
from helpers import fmt
from part_a import build_tier2_pool


def run_part_b():
    tier2, _, _ = build_tier2_pool()

    # B.1 State-level view
    grouped = tier2.groupby("state")
    state_table = pd.DataFrame(
        {
            "districts": grouped["district_id"].count().astype(int),
            "mean_growth_pct": grouped["growth_pct"].mean(),
            "mean_literacy_pct": grouped["literacy_pct"].mean(),
            "mean_internet_pct": grouped["internet_users_pct"].mean(),
        }
    )

    by_growth = state_table.sort_values(by="mean_growth_pct", ascending=False)
    by_literacy = state_table.sort_values(by="mean_literacy_pct", ascending=False)
    by_internet = state_table.sort_values(by="mean_internet_pct", ascending=False)

    # B.2 Correlation matrix
    indicators = [
        "growth_pct",
        "literacy_pct",
        "internet_users_pct",
        "per_capita_income_inr",
    ]
    corr_matrix = tier2[indicators].corr()

    pairs_above = []
    for i in range(len(indicators)):
        for j in range(i + 1, len(indicators)):
            a, b = indicators[i], indicators[j]
            if abs(corr_matrix.loc[a, b]) > 0.70:
                pairs_above.append(f"{a} & {b}")

    pairs_above_str = "; ".join(pairs_above) if pairs_above else "none"

    results = {
        "state_count_tier2": int(len(by_growth)),
        "top_state_by_growth": str(by_growth.index[0]),
        "top_state_growth_pct": float(by_growth.iloc[0]["mean_growth_pct"]),
        "top_state_by_literacy": str(by_literacy.index[0]),
        "top_state_literacy_pct": float(by_literacy.iloc[0]["mean_literacy_pct"]),
        "top_state_by_internet": str(by_internet.index[0]),
        "top_state_internet_pct": float(by_internet.iloc[0]["mean_internet_pct"]),
        "corr_growth_literacy": float(corr_matrix.loc["growth_pct", "literacy_pct"]),
        "corr_growth_internet": float(corr_matrix.loc["growth_pct", "internet_users_pct"]),
        "corr_literacy_internet": float(corr_matrix.loc["literacy_pct", "internet_users_pct"]),
        "corr_internet_income": float(corr_matrix.loc["internet_users_pct", "per_capita_income_inr"]),
        "corr_literacy_income": float(corr_matrix.loc["literacy_pct", "per_capita_income_inr"]),
        "pairs_above_0_70": pairs_above_str,
        "pairs_above_0_70_count": int(len(pairs_above)),
    }

    return by_growth, corr_matrix, results


if __name__ == "__main__":
    state_table, corr_matrix, results = run_part_b()
    os.makedirs("outputs", exist_ok=True)

    state_table.to_csv(
        "outputs/part_b_state_table.csv",
        index_label="state",
        float_format="%.4f",
    )
    corr_matrix.to_csv(
        "outputs/part_b_correlation.csv",
        index_label="indicator",
        float_format="%.4f",
    )

    with open("outputs/part_b_results.txt", "w", encoding="utf-8") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")

    print("Part B completed. Wrote part_b_state_table.csv, part_b_correlation.csv, and part_b_results.txt")