import os
import sys

sys.path.insert(0, ".")

from helpers import count_distinct, fmt
from part_a import build_tier2_pool


def run_part_c():
    tier2, _, _ = build_tier2_pool()
    df = tier2.copy()

    # C.1 Standardise across the Tier-2 pool using pandas mean() and std()
    df["z_growth"] = (df["growth_pct"] - df["growth_pct"].mean()) / df["growth_pct"].std()
    df["z_literacy"] = (df["literacy_pct"] - df["literacy_pct"].mean()) / df["literacy_pct"].std()
    df["z_internet"] = (df["internet_users_pct"] - df["internet_users_pct"].mean()) / df["internet_users_pct"].std()

    df["score"] = (
        0.40 * df["z_growth"]
        + 0.30 * df["z_literacy"]
        + 0.30 * df["z_internet"]
    )

    ranked_base = df.sort_values(by="score", ascending=False).reset_index(drop=True)
    top10 = ranked_base.head(10).copy()
    top10_out = top10[
        ["district_id", "state", "district", "z_growth", "z_literacy", "z_internet", "score"]
    ]
    base_ids = set(top10["district_id"].tolist())

    # C.2 Sensitivity analysis across alternative weight sets
    alt_weights = {
        "growth": (0.60, 0.20, 0.20),
        "literacy": (0.20, 0.50, 0.30),
        "digital": (0.25, 0.25, 0.50),
    }

    alt_top10_sets = {}
    overlaps = {}
    for name, (wg, wl, wi) in alt_weights.items():
        alt_score = wg * df["z_growth"] + wl * df["z_literacy"] + wi * df["z_internet"]
        alt_ranked = df.assign(alt_score=alt_score).sort_values(by="alt_score", ascending=False)
        alt_ids = set(alt_ranked.head(10)["district_id"].tolist())
        alt_top10_sets[name] = alt_ids
        overlaps[name] = int(len(base_ids & alt_ids))

    stable_ids = sorted(
        base_ids
        & alt_top10_sets["growth"]
        & alt_top10_sets["literacy"]
        & alt_top10_sets["digital"]
    )
    stable_ids_str = "; ".join(str(int(d)) for d in stable_ids) if stable_ids else "none"

    results = {
        "rank_1_district_id": int(ranked_base.iloc[0]["district_id"]),
        "rank_1_score": float(ranked_base.iloc[0]["score"]),
        "rank_2_district_id": int(ranked_base.iloc[1]["district_id"]),
        "rank_2_score": float(ranked_base.iloc[1]["score"]),
        "rank_3_district_id": int(ranked_base.iloc[2]["district_id"]),
        "rank_3_score": float(ranked_base.iloc[2]["score"]),
        "rank_10_district_id": int(ranked_base.iloc[9]["district_id"]),
        "rank_10_score": float(ranked_base.iloc[9]["score"]),
        "rank_11_score": float(ranked_base.iloc[10]["score"]),
        "overlap_with_base_growth": overlaps["growth"],
        "overlap_with_base_literacy": overlaps["literacy"],
        "overlap_with_base_digital": overlaps["digital"],
        "stable_in_all_four_count": int(len(stable_ids)),
        "stable_in_all_four_ids": stable_ids_str,
        "top10_states_distinct": count_distinct(top10["state"]),
    }

    return top10_out, results


if __name__ == "__main__":
    top10_df, results = run_part_c()
    os.makedirs("outputs", exist_ok=True)

    top10_df.to_csv(
        "outputs/part_c_top10.csv",
        index=False,
        float_format="%.4f",
    )

    with open("outputs/part_c_results.txt", "w", encoding="utf-8") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")

    print("Part C completed. Wrote outputs/part_c_top10.csv and outputs/part_c_results.txt")
    