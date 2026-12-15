# Verification Log — Baseline vs. Guided Assistant Runs

## 1. Claim-by-Claim Audit of Guided Reply (`agent/run_1.md`)

| # | Claim from Guided Reply | Committed File & Verified Value | Verdict |
|---|---|---|---|
| 1 | "The top 10 of the 107 Tier-2 districts, scored with the base weights (40% population growth, 30% literacy, 30% internet adoption)" | `outputs/part_a_results.txt` (`districts_Tier_2 = 107`) and `code/part_c.py` (`0.40 * z_growth + 0.30 * z_literacy + 0.30 * z_internet`) | `supported` |
| 2 | Rank 1 is `1225` Jainagar, West Bengal (`1.9207`), and Rank 10 is `1167` Ramwada, Punjab (`0.8868`) | `outputs/part_c_top10.csv` & `outputs/part_c_results.txt` (`rank_1_district_id = 1225`, `rank_1_score = 1.9207`, `rank_10_district_id = 1167`, `rank_10_score = 0.8868`) | `supported` |
| 3 | "Wave-1 core (6 districts): 1225, 1130, 1150, 1146, 1123 and 1148 stayed in the top 10 under all four weightings tested." | `outputs/part_c_results.txt` (`stable_in_all_four_count = 6`, `stable_in_all_four_ids = 1123; 1130; 1146; 1148; 1150; 1225`) | `supported` |
| 4 | "The digital-heavy weighting changed the list the most, with 7 of the 10 districts overlapping the base list. The growth and literacy weightings each kept 9." | `outputs/part_c_results.txt` (`overlap_with_base_digital = 7`, `overlap_with_base_growth = 9`, `overlap_with_base_literacy = 9`) | `supported` |
| 5 | "Rank 10 scores 0.8868 and rank 11 scores 0.7915, a gap of only 0.0953." | `outputs/part_c_results.txt` (`rank_10_score = 0.8868`, `rank_11_score = 0.7915`; `0.8868 - 0.7915 = 0.0953`) | `supported` |
| 6 | "Internet adoption and per-capita income are strongly correlated (0.8077)... The Tier-2 average is INR 85,338.17." | `outputs/part_b_results.txt` (`corr_internet_income = 0.8077`) and `outputs/part_a_results.txt` (`tier2_mean_income_inr = 85338.1682`, rounded to 2 decimals) | `supported` |
| 7 | "14 blank internet values were filled with the average (27.953%), and 3 impossible literacy values (above 100) were replaced with the median (75.4%)." | `outputs/part_a_results.txt` (`blank_internet = 14`, `mean_internet_observed = 27.9530`, `impossible_literacy = 3`, `median_valid_literacy = 75.4000`) | `supported` |

## 2. Defects Found Across the Two Replies

1. **Defect 1 (Baseline Run — Unapplicable Criteria and Ranking Method):** In `agent/baseline_run.md`, the ungrounded assistant proposed columns that do not exist in our dataset (`competition`, `retail or distribution access`, `logistics cost`), suggested unapproved weighting schemes (`margin-heavy`, `low-competition-heavy`, `logistics-heavy`, `thousands of random weight combinations`), and recommended picking `"the ten with the best average rank"` rather than our pinned base-weight shortlist with the all-four stability rule.
2. **Defect 2 (Guided Run — Minor Precision Rounding):** In `agent/run_1.md`, the guided assistant rounded three Part A figures instead of keeping the exact 4-decimal precision from `outputs/part_a_results.txt` (`INR 85,338.17` vs. `INR 85338.1682`, `27.953%` vs. `27.9530%`, and `75.4%` vs. `75.4000%`). We also verified all 10 district IDs, names, states, scores, and the `"cause unknown"` phrasing against `outputs/part_c_top10.csv` and `agent/grounding_pack.md` and confirmed no fabricated districts or causal overclaims appeared.

## 3. Baseline-vs.-Guided Comparison (Three Sentences)
Adding the agent specification and grounding pack transformed the assistant from refusing to answer and proposing ungrounded external criteria into delivering the exact 10 shortlisted districts, their scores, and the 6-stable versus 4-borderline split. The grounding pack also anchored the assistant to our exact multicollinearity rule (`0.8077`), cut-off gap (`0.0953`), 5-state spread, and `"cause unknown"` constraint instead of generic business advice. What the grounding pack did not change is the need for human oversight—both replies still emphasise that final launch decisions require local commercial validation, and human verification is still needed to catch minor rounding differences (`INR 85,338.17` vs. `INR 85338.1682`).
